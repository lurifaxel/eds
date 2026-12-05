"""One short synthetic CellGemma generation on an A100 after the CPU stage passes."""

from __future__ import annotations

import json
import hashlib
import os
import platform
import re
import time

GPU_PROMPT = (
    "Predict residual expression changes for a synthetic fibroblast-like cell after the fictional "
    "non-biological perturbation SYNTHETIC_SMOKE_ONLY. Source: ACTB, GAPDH, RPLP0. "
    "Mean Global prediction: +ACTB. Return up to 16 signed gene symbols as +GENE or -GENE."
)
MAX_NEW_TOKENS = 16
MODEL_ID = "google/cellgemma-e4b"
MODEL_REVISION = "6212145e0131d3744171739ea5232afc6aaa7c76"


def validate_run_id(run_id: str) -> str:
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,80}", run_id):
        raise ValueError("Invalid smoke run ID")
    return run_id

if os.environ.get("EDS_MODAL_SMOKE_APPROVED") == "1" or os.environ.get("MODAL_IS_REMOTE") == "1":
    import modal

    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    image = (
        modal.Image.debian_slim(python_version="3.12")
        .pip_install_from_requirements(
            str(root / "requirements-modal-cellgemma-runtime.lock.txt"),
            index_url="https://download.pytorch.org/whl/cu132",
            extra_index_url="https://pypi.org/simple",
        )
    )
    app = modal.App("eds-cellgemma-smoke-gpu")

    @app.function(image=image, gpu="A100-80GB", cpu=1, memory=32768,
                  timeout=600, startup_timeout=600, retries=0, max_containers=1)
    def gpu_smoke() -> dict:
        import torch
        import transformers
        from huggingface_hub import snapshot_download
        from transformers import AutoModelForCausalLM, AutoTokenizer

        if not torch.cuda.is_available() or torch.cuda.device_count() != 1:
            raise RuntimeError("Expected exactly one visible CUDA device")
        props = torch.cuda.get_device_properties(0)
        if "A100" not in props.name or props.total_memory < 74 * 1024**3:
            raise RuntimeError(f"Expected A100 80 GB, found {props.name}")
        if not torch.cuda.is_bf16_supported():
            raise RuntimeError("CUDA device does not support BF16")
        if not str(torch.version.cuda).startswith("13.2"):
            raise RuntimeError(f"Expected CUDA 13.2, found {torch.version.cuda}")

        download_start = time.monotonic()
        model_path = snapshot_download(
            MODEL_ID, revision=MODEL_REVISION, cache_dir="/tmp/cellgemma-hf-cache"
        )
        download_seconds = time.monotonic() - download_start
        tokenizer = AutoTokenizer.from_pretrained(model_path, local_files_only=True)
        load_start = time.monotonic()
        model = AutoModelForCausalLM.from_pretrained(
            model_path, dtype=torch.bfloat16, device_map={"": "cuda:0"}, local_files_only=True
        ).eval()
        model_load_seconds = time.monotonic() - load_start
        if next(model.parameters()).dtype != torch.bfloat16:
            raise RuntimeError("Pinned model did not load with BF16 weights")

        wrapped = f"<bos><|turn>user\n{GPU_PROMPT}<turn|>\n<|turn>model\n"
        inputs = tokenizer(wrapped, return_tensors="pt", add_special_tokens=False).to("cuda:0")
        torch.cuda.reset_peak_memory_stats()
        torch.cuda.synchronize()
        generation_start = time.monotonic()
        with torch.inference_mode():
            generated = model.generate(
                **inputs,
                max_new_tokens=MAX_NEW_TOKENS,
                do_sample=False,
                pad_token_id=tokenizer.pad_token_id,
                eos_token_id=tokenizer.eos_token_id,
            )[0, inputs["input_ids"].shape[1]:]
        torch.cuda.synchronize()
        generation_seconds = time.monotonic() - generation_start
        response = tokenizer.decode(generated, skip_special_tokens=True).strip()
        return {
            "stage": "gpu",
            "python": platform.python_version(),
            "torch": str(torch.__version__),
            "cuda": torch.version.cuda,
            "transformers": transformers.__version__,
            "gpu": props.name,
            "gpu_memory_bytes": props.total_memory,
            "dtype": "bfloat16",
            "model_id": MODEL_ID,
            "model_revision": MODEL_REVISION,
            "synthetic_input_sha256": hashlib.sha256(GPU_PROMPT.encode()).hexdigest(),
            "download_seconds": download_seconds,
            "model_load_seconds": model_load_seconds,
            "generation_seconds": generation_seconds,
            "generated_tokens": int(generated.shape[0]),
            "response_sha256": hashlib.sha256(response.encode()).hexdigest(),
            "cuda_peak_allocated_bytes": int(torch.cuda.max_memory_allocated()),
            "cuda_peak_reserved_bytes": int(torch.cuda.max_memory_reserved()),
            "checkpointed": False,
            "result_returned": True,
        }

    @app.local_entrypoint()
    def main(run_id: str, confirm_gpu_smoke: bool = False) -> None:
        validate_run_id(run_id)
        if not confirm_gpu_smoke:
            raise SystemExit("GPU smoke requires explicit stage approval")
        result = gpu_smoke.remote()
        print("EDS_MODAL_SMOKE_RESULT=" + json.dumps({"run_id": run_id, **result}), flush=True)
else:
    app = None
