#!/usr/bin/env python3
"""Opt-in single-container CellGemma generation on Modal; scoring remains local."""

from __future__ import annotations

import hashlib
import json
import os
import platform
import re
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
MODEL_ID = "google/cellgemma-e4b"
MODEL_REVISION = "6212145e0131d3744171739ea5232afc6aaa7c76"
PROMPT_CASES = {
    "RNAtagTest4/d13": "36764402695366a228ba9d2136ec821603366cee8c89d7f84fdce81234bce759",
    "RNAtagTest5/d37": "f58d13e1765123d12a69a4488dae67687ff9b3826e38c1b79b120c1743e19125",
    "RNAtagTest6/pair_10": "9f04e6fc2c1b0d2c2ea5cae88cac4c340ebd6102df5199568c9c7f7e7e6bf9fc",
}
CAPS = (80, 8192)
MAX_CONTEXT_TOKENS = 16_384
BATCH_BUDGET_SECONDS = 3600
VOLUME_NAME = "eds-cellgemma-model-cache-v2"
VOLUME_MOUNT = "/model-cache"
FROZEN_OUTPUT_ROOT = ROOT / "research/gse167128-results"
LOCAL_OUTPUT_ROOT = FROZEN_OUTPUT_ROOT / "modal-cellgemma-runs"


def sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def deadline_expired(deadline_epoch: float, now: float | None = None) -> bool:
    return (time.time() if now is None else now) >= deadline_epoch


def case_filename(case_id: str) -> str:
    return case_id.replace("/", "_") + ".json"


def validate_run_id(run_id: str) -> str:
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,80}", run_id):
        raise ValueError("run_id may contain only letters, numbers, underscores, and hyphens")
    return run_id


def require_remote_approval(confirmed: bool) -> None:
    if not confirmed:
        raise SystemExit("No remote work started. Reinvoke with --confirm-cloud-run after approval.")


def require_local_preflight() -> None:
    if os.environ.get("EDS_CELLGEMMA_MODAL_APPROVED") != "1":
        raise SystemExit("Use scripts/launch_gse167128_cellgemma_modal.py for local preflight.")


def validate_prompts(prompts: list[dict[str, str]]) -> list[dict[str, str]]:
    expected_ids = list(PROMPT_CASES)
    if [row.get("case_id") for row in prompts] != expected_ids:
        raise ValueError(f"Exactly the three approved prompts are required, in order: {expected_ids}")
    validated = []
    for row in prompts:
        if set(row) != {"case_id", "prompt", "prompt_sha256"}:
            raise ValueError("Remote inputs may contain only case_id, prompt, and prompt_sha256")
        case_id = row["case_id"]
        prompt = row["prompt"]
        digest = sha256_text(prompt)
        if not prompt or digest != row["prompt_sha256"] or digest != PROMPT_CASES[case_id]:
            raise ValueError(f"Frozen prompt hash mismatch for {case_id}")
        validated.append({"case_id": case_id, "prompt": prompt, "prompt_sha256": digest})
    return validated


def load_frozen_prompts(repo_root: Path = ROOT) -> list[dict[str, str]]:
    prompts = []
    for case_id, expected_hash in PROMPT_CASES.items():
        case_file = case_filename(case_id)
        arms = (
            repo_root / "research/gse167128-results/cellgemma-pilot-50token-m5-isolated" / case_file,
            repo_root / "research/gse167128-results/cellgemma-pilot-80token-m5-isolated" / case_file,
        )
        records = [json.loads(path.read_text(encoding="utf-8")) for path in arms]
        if any(f"{record.get('run')}/{record.get('condition')}" != case_id for record in records):
            raise ValueError(f"Frozen output identity mismatch for {case_id}")
        prompt_values = {record.get("prompt") for record in records}
        hashes = {record.get("input_hashes", {}).get("prompt_sha256") for record in records}
        if len(prompt_values) != 1 or hashes != {expected_hash}:
            raise ValueError(f"The frozen arms disagree about prompt {case_id}")
        prompt = prompt_values.pop()
        if not isinstance(prompt, str) or sha256_text(prompt) != expected_hash:
            raise ValueError(f"Frozen prompt verification failed for {case_id}")
        prompts.append({"case_id": case_id, "prompt": prompt, "prompt_sha256": expected_hash})
    return validate_prompts(prompts)


def _write_json_atomic(path: Path, value: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".partial")
    temporary.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def write_local_outputs(result: dict[str, Any], output_root: Path = LOCAL_OUTPUT_ROOT) -> Path:
    if (result.get("status") != "generation_complete"
            or result.get("model_id") != MODEL_ID
            or result.get("model_revision") != MODEL_REVISION):
        raise ValueError("Remote result is incomplete or uses an unpinned CellGemma model")
    validate_run_id(result.get("run_id", ""))
    if set(result.get("caps", {})) != {str(cap) for cap in CAPS}:
        raise ValueError("Remote result must contain separate manifests for both token caps")
    run_root = output_root / result["run_id"]
    if run_root.exists():
        raise FileExistsError(f"Refusing to overwrite existing local run outputs: {run_root}")
    for cap in CAPS:
        cap_key = str(cap)
        cap_result = result["caps"][cap_key]
        if cap_result.get("status") != "complete":
            raise ValueError(f"Remote generation for cap {cap} did not complete")
        if cap_result.get("max_new_tokens") != cap:
            raise ValueError(f"Remote generation manifest has an unexpected token cap: {cap}")
        outputs = cap_result.get("outputs", [])
        if [row.get("case_id") for row in outputs] != list(PROMPT_CASES):
            raise ValueError(f"Remote cap {cap} does not contain all approved cases")
        cap_dir = run_root / f"cap_{cap}"
        for row in outputs:
            prompt_hash = PROMPT_CASES.get(row.get("case_id"))
            if (row.get("prompt_sha256") != prompt_hash
                    or sha256_text(row.get("response", "")) != row.get("response_sha256")
                    or row.get("max_new_tokens") != cap):
                raise ValueError(f"Remote output prompt hash mismatch for {row.get('case_id')}")
            _write_json_atomic(cap_dir / case_filename(row["case_id"]), row)
        _write_json_atomic(cap_dir / "generation_manifest.json", cap_result)
    summary = {key: value for key, value in result.items() if key != "caps"}
    summary["caps"] = {
        str(cap): str((run_root / f"cap_{cap}" / "generation_manifest.json").relative_to(output_root))
        for cap in CAPS
    }
    _write_json_atomic(run_root / "run_manifest.json", summary)
    return run_root


if (os.environ.get("EDS_CELLGEMMA_MODAL_APPROVED") == "1"
        or os.environ.get("MODAL_IS_REMOTE") == "1"):
    try:
        import modal
    except ImportError:
        modal = None
else:
    # Local analysis imports use the protocol helpers without initializing Modal.
    modal = None


if modal is not None:
    runtime_image = (
        modal.Image.debian_slim(python_version="3.12")
        .pip_install_from_requirements(
            str(ROOT / "requirements-modal-cellgemma-runtime.lock.txt"),
            index_url="https://download.pytorch.org/whl/cu132",
            extra_index_url="https://pypi.org/simple",
        )
    )
    model_cache = modal.Volume.from_name(VOLUME_NAME, create_if_missing=False, version=2)
    app = modal.App("eds-cellgemma-one-off")

    @app.function(
        image=runtime_image,
        gpu="A100-80GB",
        volumes={VOLUME_MOUNT: model_cache},
        max_containers=1,
        retries=0,
        timeout=BATCH_BUDGET_SECONDS,
        startup_timeout=600,
    )
    def generate_batch(
        prompts: list[dict[str, str]], run_id: str, deadline_epoch: float
    ) -> dict[str, Any]:
        import torch
        import transformers
        from huggingface_hub import snapshot_download
        from transformers import AutoModelForCausalLM, AutoTokenizer, StoppingCriteria, StoppingCriteriaList

        prompts = validate_prompts(prompts)
        validate_run_id(run_id)
        started = time.monotonic()
        deadline = min(deadline_epoch, time.time() + BATCH_BUDGET_SECONDS)
        if deadline <= time.time():
            raise TimeoutError("The one-hour batch budget expired before remote execution")

        run_root = Path(VOLUME_MOUNT) / "runs" / run_id
        run_root.mkdir(parents=True, exist_ok=False)
        model_cache.commit()
        cap_manifests = {
            str(cap): {
                "status": "running",
                "run_id": run_id,
                "model_id": MODEL_ID,
                "model_revision": MODEL_REVISION,
                "max_new_tokens": cap,
                "prompt_hashes": {row["case_id"]: row["prompt_sha256"] for row in prompts},
                "generation_settings": {"seed": 0, "do_sample": True, "temperature": 0.7},
                "outputs": [],
            }
            for cap in CAPS
        }
        for cap in CAPS:
            cap_dir = run_root / f"cap_{cap}"
            cap_dir.mkdir(parents=True)
            _write_json_atomic(cap_dir / "generation_manifest.json", cap_manifests[str(cap)])
        run_manifest = {
            "status": "running",
            "run_id": run_id,
            "model_id": MODEL_ID,
            "model_revision": MODEL_REVISION,
            "prompt_hashes": {row["case_id"]: row["prompt_sha256"] for row in prompts},
            "caps": {str(cap): f"cap_{cap}/generation_manifest.json" for cap in CAPS},
        }
        _write_json_atomic(run_root / "run_manifest.json", run_manifest)
        model_cache.commit()

        try:
            model_path = snapshot_download(
                MODEL_ID,
                revision=MODEL_REVISION,
                cache_dir=f"{VOLUME_MOUNT}/huggingface",
            )
            model_cache.commit()
            tokenizer = AutoTokenizer.from_pretrained(model_path, local_files_only=True)
            model = AutoModelForCausalLM.from_pretrained(
                model_path,
                dtype=torch.bfloat16,
                device_map={"": "cuda:0"},
                local_files_only=True,
            ).eval()

            if not torch.cuda.is_available() or torch.cuda.device_count() != 1:
                raise RuntimeError("The runner requires exactly one visible CUDA device")
            properties = torch.cuda.get_device_properties(0)
            if "A100" not in properties.name or properties.total_memory < 74 * 1024**3:
                raise RuntimeError(f"Expected A100 80 GB, found {properties.name} ({properties.total_memory} bytes)")
            if not torch.cuda.is_bf16_supported() or next(model.parameters()).dtype != torch.bfloat16:
                raise RuntimeError("The pinned CellGemma model must run in BF16")
            if not str(torch.version.cuda).startswith("13.2"):
                raise RuntimeError(f"Expected the pinned CUDA 13.2 PyTorch wheel, found {torch.version.cuda}")
            runtime = {
                "python": platform.python_version(),
                "torch": str(torch.__version__),
                "torch_cuda": torch.version.cuda,
                "transformers": transformers.__version__,
                "gpu": properties.name,
                "gpu_memory_bytes": properties.total_memory,
                "dtype": "bfloat16",
            }
            for manifest in cap_manifests.values():
                manifest["runtime"] = runtime
            for cap in CAPS:
                _write_json_atomic(
                    run_root / f"cap_{cap}" / "generation_manifest.json", cap_manifests[str(cap)]
                )
            model_cache.commit()

            class DeadlineStoppingCriteria(StoppingCriteria):
                def __call__(self, input_ids, scores, **kwargs):
                    return deadline_expired(deadline)

            turn_id = tokenizer.convert_tokens_to_ids("<turn|>")
            eos_ids = {tokenizer.eos_token_id, turn_id}
            model_context = getattr(model.config, "max_position_embeddings", MAX_CONTEXT_TOKENS)
            outputs = {str(cap): [] for cap in CAPS}
            for cap in CAPS:
                cap_dir = run_root / f"cap_{cap}"
                for prompt_row in prompts:
                    wrapped = f"<bos><|turn>user\n{prompt_row['prompt']}<turn|>\n<|turn>model\n"
                    input_ids = tokenizer(wrapped, return_tensors="pt", add_special_tokens=False).to("cuda:0")
                    prompt_tokens = int(input_ids["input_ids"].shape[1])
                    if prompt_tokens + max(CAPS) > min(model_context, MAX_CONTEXT_TOKENS):
                        raise ValueError(f"Prompt exceeds context budget for {prompt_row['case_id']}")
                    if time.time() >= deadline:
                        raise TimeoutError("The full generation batch reached its one-hour deadline")
                    torch.manual_seed(0)
                    torch.cuda.manual_seed_all(0)
                    torch.cuda.reset_peak_memory_stats()
                    torch.cuda.synchronize()
                    generation_start = time.monotonic()
                    with torch.inference_mode():
                        generated = model.generate(
                            **input_ids,
                            max_new_tokens=cap,
                            do_sample=True,
                            temperature=0.7,
                            pad_token_id=tokenizer.pad_token_id,
                            eos_token_id=list(eos_ids),
                            stopping_criteria=StoppingCriteriaList([DeadlineStoppingCriteria()]),
                        )[0, prompt_tokens:]
                    torch.cuda.synchronize()
                    elapsed = time.monotonic() - generation_start
                    generated_tokens = int(generated.shape[0])
                    response = tokenizer.decode(generated, skip_special_tokens=True).strip()
                    reached_deadline = time.time() >= deadline
                    truncated = bool(
                        reached_deadline
                        or (generated_tokens >= cap and int(generated[-1]) not in eos_ids)
                    )
                    record = {
                        "case_id": prompt_row["case_id"],
                        "prompt_sha256": prompt_row["prompt_sha256"],
                        "response": response,
                        "response_sha256": sha256_text(response),
                        "prompt_tokens": prompt_tokens,
                        "generated_tokens": generated_tokens,
                        "truncated": truncated,
                        "generation_seconds": elapsed,
                        "cuda_peak_allocated_bytes": int(torch.cuda.max_memory_allocated()),
                        "cuda_peak_reserved_bytes": int(torch.cuda.max_memory_reserved()),
                        "stopped_at_batch_deadline": reached_deadline,
                        "max_new_tokens": cap,
                        "seed": 0,
                        "do_sample": True,
                        "temperature": 0.7,
                    }
                    _write_json_atomic(cap_dir / case_filename(prompt_row["case_id"]), record)
                    outputs[str(cap)].append(record)
                    cap_manifests[str(cap)]["outputs"] = outputs[str(cap)]
                    _write_json_atomic(cap_dir / "generation_manifest.json", cap_manifests[str(cap)])
                    model_cache.commit()
                    if reached_deadline:
                        raise TimeoutError("Batch deadline reached; the partial case was checkpointed")
                cap_manifests[str(cap)]["status"] = "complete"
                cap_manifests[str(cap)]["completed_utc"] = datetime.now(timezone.utc).isoformat()
                _write_json_atomic(cap_dir / "generation_manifest.json", cap_manifests[str(cap)])
                model_cache.commit()
            result = {
                "status": "generation_complete",
                "run_id": run_id,
                "model_id": MODEL_ID,
                "model_revision": MODEL_REVISION,
                "python": platform.python_version(),
                "torch": str(torch.__version__),
                "torch_cuda": torch.version.cuda,
                "transformers": transformers.__version__,
                "gpu": properties.name,
                "gpu_memory_bytes": properties.total_memory,
                "dtype": "bfloat16",
                "batch_runtime_seconds": time.monotonic() - started,
                "volume_run_path": str(run_root),
                "caps": cap_manifests,
            }
            _write_json_atomic(run_root / "run_manifest.json", result)
            model_cache.commit()
            return result
        except Exception as exc:
            for cap in CAPS:
                if cap_manifests[str(cap)]["status"] != "complete":
                    cap_manifests[str(cap)]["status"] = "failed"
                    cap_manifests[str(cap)]["failure"] = f"{type(exc).__name__}: {exc}"
                    _write_json_atomic(
                        run_root / f"cap_{cap}" / "generation_manifest.json", cap_manifests[str(cap)]
                    )
            run_manifest["status"] = "failed"
            run_manifest["failure"] = f"{type(exc).__name__}: {exc}"
            _write_json_atomic(run_root / "run_manifest.json", run_manifest)
            model_cache.commit()
            raise

    @app.local_entrypoint()
    def main(confirm_cloud_run: bool = False) -> None:
        require_remote_approval(confirm_cloud_run)
        require_local_preflight()
        prompts = load_frozen_prompts()
        run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ-") + uuid.uuid4().hex[:8]
        deadline_epoch = time.time() + BATCH_BUDGET_SECONDS
        pending_path = LOCAL_OUTPUT_ROOT / ".pending" / f"{run_id}.json"
        _write_json_atomic(pending_path, {
            "status": "submitted",
            "run_id": run_id,
            "volume": VOLUME_NAME,
            "remote_path": f"runs/{run_id}",
            "recovery_command": f"python3 scripts/retrieve_gse167128_cellgemma_modal.py --confirm-volume-read {run_id}",
        })
        print(f"Starting approved one-off run {run_id} with exactly three frozen prompts.", flush=True)
        try:
            result = generate_batch.remote(prompts, run_id, deadline_epoch)
            output_path = write_local_outputs(result)
            pending_path.unlink(missing_ok=True)
            print(f"Generation manifests saved locally under {output_path}.", flush=True)
        except BaseException:
            print(f"Recover any committed outputs with: python3 scripts/retrieve_gse167128_cellgemma_modal.py --confirm-volume-read {run_id}", flush=True)
            raise
else:
    app = None
