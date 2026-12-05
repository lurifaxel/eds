#!/usr/bin/env python3
"""Run the official bounded Tahoe CellGemma prompt on a pinned MLX checkpoint."""

import argparse
import hashlib
from importlib.metadata import version
import json
import os
import platform
import resource
import shutil
import signal
import subprocess
import sys
import threading
import time
from pathlib import Path

import mlx.core as mx
import numpy as np
from mlx_lm.generate import stream_generate
from mlx_lm.sample_utils import greedy_sampler
from mlx_lm.utils import load_model, load_tokenizer, maybe_set_recommended_wired_limit
from transformers import AutoTokenizer


BASE_REVISION = "6212145e0131d3744171739ea5232afc6aaa7c76"
CANDIDATE_REVISION = "ff849b43bae9a275008d96a6b2818a5365561f79"
WEIGHT_HASHES = {
    "model-00001-of-00003.safetensors": "d2508c602bb0420a37e5a67b8f0502df2f130fae09a64f5a5c4d9bbaf9ef5b43",
    "model-00002-of-00003.safetensors": "f58f1c952a7bf940b384d846d3d044f331e5ec31bff524a7b642cf82eac578de",
    "model-00003-of-00003.safetensors": "8606f1c240fff619ef3704acd662954f2c8d1f2d8a550b8128893fa8e71c23c6",
    "tokenizer.json": "70a0687845650b46ebf14dfab645e654f43d404f739b4896ccd97c57b6920096",
}
PROMPT_INSTRUCTION = (
    "Examine how the single-cell sample, captured in 'Source:', responds"
    " transcriptionally to the perturbation under the stated experimental"
    " conditions. You are given the dataset-wide average prediction in 'Mean"
    " Global prediction:' and you need to predict the residual from that mean"
    " to the true final expression."
)


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(8 * 1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def system_memory_snapshot():
    pressure = subprocess.run(
        ["memory_pressure"], capture_output=True, text=True, timeout=5
    )
    free = None
    for line in pressure.stdout.splitlines():
        if "System-wide memory free percentage:" in line:
            free = int(line.rsplit(" ", 1)[-1].rstrip("%"))
            break
    swap = subprocess.run(
        ["sysctl", "vm.swapusage"], capture_output=True, text=True, timeout=5
    )
    return {
        "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "system_memory_free_percent": free,
        "swap_usage": swap.stdout.strip(),
    }


def build_prompt(base_dir):
    controls = json.loads((base_dir / "controls_sample.json").read_text())
    mean_delta = json.loads(
        (base_dir / "decoders/tahoe/mean_delta_global.json").read_text()
    )
    control = controls["tahoe"]
    genes = [gene.upper() for gene in control["genes"]]
    control_expression = np.asarray(
        control["cells"][0]["expression"], dtype=np.float32
    )
    mean_vector = np.asarray([float(mean_delta[g]) for g in genes], dtype=np.float32)
    baseline = np.maximum(0.0, control_expression + mean_vector)

    def sentence(values):
        ranked = [genes[i] for i in np.argsort(values)[::-1] if values[i] > 0]
        return " ".join(ranked[:1000])

    prompt = (
        f"{PROMPT_INSTRUCTION}\n\n"
        "Drug name: Panobinostat\n"
        "Drug SMILES: Cc1[nH]c2ccccc2c1CCNCc1ccc(/C=C/C(=O)NO)cc1\n"
        "Concentration: 0.5 uM\n\n"
        f"Source: {sentence(control_expression)}\n\n"
        f"Mean Global prediction: {sentence(baseline)}\nTarget: "
    )
    wrapped = f"<bos><|turn>user\n{prompt}<turn|>\n<|turn>model\n"
    return wrapped, genes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate-dir", type=Path, required=True)
    parser.add_argument("--base-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--max-new-tokens", type=int, default=50)
    parser.add_argument("--start-free-percent", type=int, default=50)
    parser.add_argument("--min-free-percent", type=int, default=25)
    parser.add_argument("--max-wall-seconds", type=float, default=180.0)
    args = parser.parse_args()
    candidate_dir = args.candidate_dir.expanduser().resolve()
    base_dir = args.base_dir.expanduser().resolve()
    output = args.output.resolve()

    if not 1 <= args.max_new_tokens <= 50:
        parser.error("The bounded run is capped at 50 generated tokens.")
    if not (0 < args.min_free_percent < args.start_free_percent < 100):
        parser.error("Require 0 < min-free-percent < start-free-percent < 100.")

    # Verify the pinned local candidate before any model weights are loaded.
    checksums = {}
    for name, expected in WEIGHT_HASHES.items():
        path = candidate_dir / name
        if not path.is_file():
            raise FileNotFoundError(path)
        observed = sha256(path)
        checksums[name] = {"sha256": observed, "matches_hub_lfs_sha256": observed == expected}
        if observed != expected:
            raise ValueError(f"SHA-256 mismatch for {name}: {observed}")

    wrapped_prompt, genes = build_prompt(base_dir)
    config = json.loads((candidate_dir / "config.json").read_text())
    base_tokenizer = AutoTokenizer.from_pretrained(
        str(base_dir), local_files_only=True
    )
    tokenizer = load_tokenizer(
        str(candidate_dir), eos_token_ids=config.get("eos_token_id")
    )
    tokenizer.add_eos_token("<turn|>")
    base_ids = base_tokenizer.encode(wrapped_prompt, add_special_tokens=False)
    candidate_ids = tokenizer.encode(wrapped_prompt, add_special_tokens=False)
    base_vocab, candidate_vocab = base_tokenizer.get_vocab(), tokenizer.get_vocab()
    special_tokens = ("<bos>", "<|turn>", "<turn|>")
    tokenizer_check = {
        "base_revision": BASE_REVISION,
        "candidate_revision": CANDIDATE_REVISION,
        "base_vocab_size": len(base_vocab),
        "candidate_vocab_size": len(candidate_vocab),
        "full_vocab_mapping_identical": base_vocab == candidate_vocab,
        "prompt_token_count_base": len(base_ids),
        "prompt_token_count_candidate": len(candidate_ids),
        "prompt_ids_identical": base_ids == candidate_ids,
        "base_prompt_ids_sha256": hashlib.sha256(
            np.asarray(base_ids, dtype="<u4").tobytes()
        ).hexdigest(),
        "candidate_prompt_ids_sha256": hashlib.sha256(
            np.asarray(candidate_ids, dtype="<u4").tobytes()
        ).hexdigest(),
        "base_special_token_ids": {
            token: base_tokenizer.convert_tokens_to_ids(token)
            for token in ("<bos>", "<|turn>", "<turn|>")
        },
        "candidate_special_token_ids": {
            token: tokenizer.convert_tokens_to_ids(token)
            for token in ("<bos>", "<|turn>", "<turn|>")
        },
        "base_special_token_ids": {
            token: base_tokenizer.convert_tokens_to_ids(token)
            for token in special_tokens
        },
        "candidate_special_token_ids": {
            token: tokenizer.convert_tokens_to_ids(token)
            for token in special_tokens
        },
    }
    if not tokenizer_check["full_vocab_mapping_identical"] or not tokenizer_check["prompt_ids_identical"]:
        raise ValueError(f"Tokenizer parity failed: {tokenizer_check}")

    disk = shutil.disk_usage(candidate_dir)
    initial_memory = system_memory_snapshot()
    if initial_memory["system_memory_free_percent"] is None:
        raise RuntimeError("Could not read the initial system-free-memory percentage")
    if initial_memory["system_memory_free_percent"] < args.start_free_percent:
        raise MemoryError(
            f"Start requires >= {args.start_free_percent}% free; "
            f"observed {initial_memory['system_memory_free_percent']}%"
        )

    memory_samples = [initial_memory]
    monitor_stop = threading.Event()
    stop_reason = {"value": None}
    stop_lock = threading.Lock()
    progress_path = output.with_suffix(output.suffix + ".progress.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    start = time.perf_counter()
    result = {
        "candidate_repo": "pratikgx/cellgemma-e4b-MLX-4bit",
        "candidate_revision": CANDIDATE_REVISION,
        "base_repo": "google/cellgemma-e4b",
        "base_revision": BASE_REVISION,
        "candidate_config_model_type": config.get("model_type"),
        "candidate_quantization": config.get("quantization"),
        "checksums": checksums,
        "tokenizer_check": tokenizer_check,
        "hardware": platform.platform(),
        "python": sys.version,
        "mlx_version": version("mlx"),
        "mlx_metal_version": version("mlx-metal"),
        "mlx_lm_source": "3c5fda5c25b7a0822fbd5db7d4b9223a6f9a18ca",
        "transformers_version": version("transformers"),
        "max_new_tokens": args.max_new_tokens,
        "start_free_percent_required": args.start_free_percent,
        "min_free_percent": args.min_free_percent,
        "max_wall_seconds": args.max_wall_seconds,
        "available_disk_bytes_before_load": disk.free,
        "memory_samples": memory_samples,
        "status": "preflight_passed",
    }

    def write_progress():
        progress_path.write_text(json.dumps({
            "status": result.get("status"),
            "memory_samples": memory_samples,
            "stop_reason": stop_reason["value"],
        }, indent=2) + "\n")

    write_progress()

    def monitor():
        while not monitor_stop.wait(2.0):
            try:
                sample = system_memory_snapshot()
            except Exception as error:
                sample = {"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                          "sampling_error": repr(error)}
            memory_samples.append(sample)
            write_progress()
            free = sample.get("system_memory_free_percent")
            reason = None
            if free is not None and free < args.min_free_percent:
                reason = f"system_free_memory_below_{args.min_free_percent}_percent"
            elif time.perf_counter() - start > args.max_wall_seconds:
                reason = f"wall_time_over_{args.max_wall_seconds}_seconds"
            if reason:
                with stop_lock:
                    stop_reason["value"] = reason
                os.kill(os.getpid(), signal.SIGINT)
                return

    monitor_thread = threading.Thread(target=monitor, name="mlx-resource-monitor", daemon=True)
    monitor_thread.start()
    responses, generated_ids = [], []
    model_loaded = False
    try:
        maybe_set_recommended_wired_limit()
        load_start = time.perf_counter()
        model, loaded_config = load_model(candidate_dir, lazy=False, strict=True)
        model.eval()
        model_loaded = True
        result["load_seconds"] = time.perf_counter() - load_start
        result["loaded_model_config_model_type"] = loaded_config.get("model_type")
        result["mlx_active_memory_bytes_after_load"] = int(mx.get_active_memory())
        result["mlx_peak_memory_bytes_after_load"] = int(mx.get_peak_memory())
        result["status"] = "loaded"
        write_progress()

        generation_start = time.perf_counter()
        generator = stream_generate(
            model, tokenizer, candidate_ids, max_tokens=args.max_new_tokens,
            sampler=greedy_sampler,
        )
        first = next(generator)
        generated_ids.append(int(first.token))
        responses.append(first.text)
        one_token_memory = system_memory_snapshot()
        memory_samples.append(one_token_memory)
        result["one_token_check"] = {
            "completed": True,
            "system_memory": one_token_memory,
            "generation_tokens": first.generation_tokens,
            "prompt_tokens": first.prompt_tokens,
            "prompt_tokens_per_second": first.prompt_tps,
            "mlx_peak_memory_bytes": int(mx.get_peak_memory()),
        }
        if (one_token_memory["system_memory_free_percent"] is None
                or one_token_memory["system_memory_free_percent"] < args.min_free_percent):
            result["status"] = "resource_stop_after_first_token"
            stop_reason["value"] = f"system_free_memory_below_{args.min_free_percent}_percent_after_first_token"
            generator.close()
        else:
            for item in generator:
                generated_ids.append(int(item.token))
                responses.append(item.text)
                result["finish_reason"] = item.finish_reason
                result["prompt_tokens_per_second"] = item.prompt_tps
                result["generation_tokens_per_second"] = item.generation_tps
            result["status"] = "completed"
        result["generation_seconds"] = time.perf_counter() - generation_start
        result["response"] = "".join(responses).strip()
        result["generated_token_ids"] = generated_ids
        result["generated_tokens_observed"] = len(generated_ids)
        valid_genes = set(genes)
        signed = [token for token in result["response"].split()
                  if token.startswith(("+", "-"))]
        valid_signed = [token for token in signed if token[1:].upper() in valid_genes]
        result["signed_token_validation"] = {
            "signed_tokens": len(signed),
            "valid_signed_tokens": len(valid_signed),
            "invalid_signed_tokens": [token for token in signed
                                      if token[1:].upper() not in valid_genes],
            "unique_valid_genes": len({token[1:].upper() for token in valid_signed}),
            "duplicate_valid_tokens": len(valid_signed)
            - len({token[1:].upper() for token in valid_signed}),
        }
        result["mlx_active_memory_bytes_after_generation"] = int(mx.get_active_memory())
        result["mlx_peak_memory_bytes_after_generation"] = int(mx.get_peak_memory())
        result["peak_process_rss_bytes"] = int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    except KeyboardInterrupt:
        result["status"] = "stopped"
        result["stop_reason"] = stop_reason["value"] or "keyboard_interrupt"
        result["partial_response"] = "".join(responses).strip()
        result["partial_generated_token_ids"] = generated_ids
        result["partial_generated_tokens_observed"] = len(generated_ids)
        if model_loaded:
            result["mlx_active_memory_bytes_at_stop"] = int(mx.get_active_memory())
            result["mlx_peak_memory_bytes_at_stop"] = int(mx.get_peak_memory())
            result["peak_process_rss_bytes"] = int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    except Exception as error:
        result["status"] = "error"
        result["error"] = repr(error)
    finally:
        monitor_stop.set()
        monitor_thread.join(timeout=3)
        memory_samples.append(system_memory_snapshot())
        result["memory_samples"] = memory_samples
        result["stop_reason"] = stop_reason["value"]
        result["total_seconds"] = time.perf_counter() - start
        result["peak_process_rss_bytes"] = int(
            resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        )
        output.write_text(json.dumps(result, indent=2) + "\n")
        progress_path.unlink(missing_ok=True)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
