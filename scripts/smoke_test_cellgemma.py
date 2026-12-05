#!/usr/bin/env python3
"""Run Google's bounded Tahoe Panobinostat example on a cached CellGemma model."""

import argparse
import json
import os
import platform
import re
import resource
import signal
import subprocess
import threading
import time
from pathlib import Path

import numpy as np
import safetensors.torch
import torch
from huggingface_hub import hf_hub_download, snapshot_download
from torch import nn
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig, MetalConfig


MODEL_ID = "google/cellgemma-e4b"
MODEL_REVISION = "6212145e0131d3744171739ea5232afc6aaa7c76"
MAX_NEW_TOKENS = 128
MAX_MPS_BYTES = 14 * 1024**3
PROMPT_INSTRUCTION = (
    "Examine how the single-cell sample, captured in 'Source:', responds"
    " transcriptionally to the perturbation under the stated experimental"
    " conditions. You are given the dataset-wide average prediction in 'Mean"
    " Global prediction:' and you need to predict the residual from that mean"
    " to the true final expression."
)
MEAN_GLOBAL_TASK_ONE_HOT = [0.0] * 7 + [1.0]


class ExpressionDecoder(nn.Module):
    def __init__(self, input_dim, hidden_dims, max_exp_arg=88.0):
        super().__init__()
        self.max_exp_arg = max_exp_arg
        self.bn0 = nn.BatchNorm1d(input_dim + 1)
        layers, width = [self.bn0], input_dim + 1
        for hidden in hidden_dims:
            layers.extend((nn.Linear(width, hidden), nn.ReLU()))
            width = hidden
        layers.append(nn.Linear(width, 1))
        self.mlp = nn.Sequential(*layers)

    def forward(self, features, control_expression):
        eps, ctrl = 1e-6, control_expression.view(-1, 1)
        values = self.mlp(torch.cat((features, ctrl), dim=1))
        safe_ctrl = ctrl - torch.where(values >= 0, eps, -eps)
        exp_term = (values / safe_ctrl).clamp(max=self.max_exp_arg)
        negative_delta = safe_ctrl * (torch.exp(exp_term) - 1.0)
        return torch.where(values > 0, values, negative_delta) + eps


def load_json(repo_id, revision, filename, cache_dir):
    path = hf_hub_download(
        repo_id, filename, revision=revision, cache_dir=cache_dir,
        local_files_only=True,
    )
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def build_ranked_sentence(expression, genes):
    ranked = [genes[i] for i in np.argsort(expression)[::-1] if expression[i] > 0]
    return " ".join(ranked[:1000])


def parse_response(text, gene_to_index):
    signed = [token for token in text.split() if token.startswith(("+", "-"))]
    up = [token[1:].upper() for token in signed if token.startswith("+")]
    down = [token[1:].upper() for token in signed if token.startswith("-")]
    up = [gene for gene in up if gene in gene_to_index]
    down = [gene for gene in down if gene in gene_to_index]
    return signed, up, down


def system_memory_snapshot():
    pressure = subprocess.run(["memory_pressure"], capture_output=True, text=True, timeout=5)
    match = re.search(r"System-wide memory free percentage: (\d+)%", pressure.stdout)
    swap = subprocess.run(["sysctl", "vm.swapusage"], capture_output=True, text=True, timeout=5)
    return {
        "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "system_memory_free_percent": int(match.group(1)) if match else None,
        "swap_usage": swap.stdout.strip(),
    }


def main():
    total_start = time.perf_counter()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache-dir", type=Path, default=Path.home() / ".cache/huggingface/hub")
    parser.add_argument("--output", type=Path, default=Path("research/cellgemma-smoke-result.json"))
    parser.add_argument("--max-new-tokens", type=int, default=50)
    parser.add_argument("--quantization", choices=("bnb4", "metal2"), default="bnb4")
    parser.add_argument("--max-wall-seconds", type=float, default=900.0)
    parser.add_argument("--greedy", action="store_true", help="Use deterministic greedy decoding.")
    parser.add_argument("--min-system-free-percent", type=int, default=20)
    args = parser.parse_args()
    if not 1 <= args.max_new_tokens <= MAX_NEW_TOKENS:
        parser.error(f"The smoke run is capped at {MAX_NEW_TOKENS} generated tokens.")
    if not torch.backends.mps.is_available():
        raise RuntimeError("Apple MPS is unavailable; this run requires MPS.")

    initial_memory = system_memory_snapshot()
    if not 1 <= args.min_system_free_percent <= 99:
        parser.error("--min-system-free-percent must be between 1 and 99.")
    if initial_memory["system_memory_free_percent"] is not None and initial_memory["system_memory_free_percent"] < args.min_system_free_percent:
        raise MemoryError(
            f"Initial system-wide free memory was below the {args.min_system_free_percent}% stop threshold"
        )
    memory_samples = [initial_memory]
    monitor_stop = threading.Event()
    progress_path = args.output.with_suffix(args.output.suffix + ".progress.json")
    progress_path.parent.mkdir(parents=True, exist_ok=True)
    progress_path.write_text(json.dumps({"memory_samples": memory_samples}, indent=2) + "\n", encoding="utf-8")

    def monitor_memory():
        while not monitor_stop.wait(2.0):
            try:
                sample = system_memory_snapshot()
            except Exception as error:
                sample = {"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "sampling_error": repr(error)}
            memory_samples.append(sample)
            progress_path.parent.mkdir(parents=True, exist_ok=True)
            progress_path.write_text(json.dumps({"memory_samples": memory_samples}, indent=2) + "\n", encoding="utf-8")
            free_percent = sample.get("system_memory_free_percent")
            if free_percent is not None and free_percent < args.min_system_free_percent:
                os.kill(os.getpid(), signal.SIGINT)
                return

    monitor_thread = threading.Thread(target=monitor_memory, name="system-memory-monitor", daemon=True)
    monitor_thread.start()
    cache_dir = str(args.cache_dir.expanduser())
    model_dir = snapshot_download(
        MODEL_ID, revision=MODEL_REVISION, cache_dir=cache_dir,
        local_files_only=True,
    )
    tokenizer = AutoTokenizer.from_pretrained(model_dir, local_files_only=True)
    if args.quantization == "bnb4":
        quantization = BitsAndBytesConfig(
            load_in_4bit=True, bnb_4bit_compute_dtype=torch.bfloat16,
        )
        quantization_name = "bitsandbytes 4-bit, bfloat16 compute"
    else:
        quantization = MetalConfig(bits=2, group_size=64)
        quantization_name = "Transformers Metal affine 2-bit, group size 64, bfloat16 compute"
    load_start = time.perf_counter()
    model = AutoModelForCausalLM.from_pretrained(
        model_dir, device_map={"": "mps"}, dtype=torch.bfloat16,
        quantization_config=quantization, local_files_only=True,
    ).eval()
    load_seconds = time.perf_counter() - load_start
    mps_after_load = int(torch.mps.driver_allocated_memory())
    if mps_after_load > MAX_MPS_BYTES:
        raise MemoryError(f"Model load exceeded 14 GiB MPS allocation ({mps_after_load} bytes)")
    if time.perf_counter() - total_start > args.max_wall_seconds:
        raise TimeoutError(f"Model load exceeded {args.max_wall_seconds:.0f}-second wall limit")

    controls = load_json(MODEL_ID, MODEL_REVISION, "controls_sample.json", cache_dir)
    mean_deltas = load_json(
        MODEL_ID, MODEL_REVISION,
        "decoders/tahoe/mean_delta_global.json", cache_dir,
    )
    config = load_json(MODEL_ID, MODEL_REVISION, "decoders/tahoe/config.json", cache_dir)
    decoder_path = hf_hub_download(
        MODEL_ID, "decoders/tahoe/model.safetensors", revision=MODEL_REVISION,
        cache_dir=cache_dir, local_files_only=True,
    )
    decoder = ExpressionDecoder(config["input_dim"], config["hidden_dims"])
    decoder.load_state_dict(safetensors.torch.load_file(decoder_path))
    decoder.eval()

    control = controls["tahoe"]
    genes = [gene.upper() for gene in control["genes"]]
    control_expression = np.asarray(control["cells"][0]["expression"], dtype=np.float32)
    mean_deltas = {gene.upper(): float(value) for gene, value in mean_deltas.items()}
    mean_vector = np.asarray([mean_deltas[gene] for gene in genes], dtype=np.float32)
    baseline = np.maximum(0.0, control_expression + mean_vector)
    prompt = (
        f"{PROMPT_INSTRUCTION}\n\n"
        "Drug name: Panobinostat\n"
        "Drug SMILES: Cc1[nH]c2ccccc2c1CCNCc1ccc(/C=C/C(=O)NO)cc1\n"
        "Concentration: 0.5 uM\n\n"
        f"Source: {build_ranked_sentence(control_expression, genes)}\n\n"
        f"Mean Global prediction: {build_ranked_sentence(baseline, genes)}\n"
        "Target: "
    )
    inputs = tokenizer(
        f"<bos><|turn>user\n{prompt}<turn|>\n<|turn>model\n",
        return_tensors="pt", add_special_tokens=False,
    ).to(model.device)
    eos_turn_id = tokenizer.convert_tokens_to_ids("<turn|>")
    torch.manual_seed(0)
    generation_start = time.perf_counter()
    with torch.no_grad():
        outputs = model.generate(
            **inputs, max_new_tokens=args.max_new_tokens, do_sample=not args.greedy,
            **({} if args.greedy else {"temperature": 0.7}),
            pad_token_id=tokenizer.pad_token_id,
            eos_token_id=[tokenizer.eos_token_id, eos_turn_id],
        )
    generation_seconds = time.perf_counter() - generation_start
    generation_mps_bytes = int(torch.mps.driver_allocated_memory())
    if generation_mps_bytes > MAX_MPS_BYTES:
        raise MemoryError(f"Generation exceeded 14 GiB MPS allocation ({generation_mps_bytes} bytes)")
    if time.perf_counter() - total_start > args.max_wall_seconds:
        raise TimeoutError(f"Run exceeded {args.max_wall_seconds:.0f}-second wall limit")
    generated_ids = outputs[0, inputs["input_ids"].shape[1]:]
    response = tokenizer.decode(generated_ids, skip_special_tokens=True).strip()
    truncated = (
        len(generated_ids) >= args.max_new_tokens
        and int(generated_ids[-1]) not in {tokenizer.eos_token_id, eos_turn_id}
    )
    monitor_stop.set()
    monitor_thread.join(timeout=3)
    final_memory = system_memory_snapshot()
    memory_samples.append(final_memory)
    if final_memory["system_memory_free_percent"] is not None and final_memory["system_memory_free_percent"] < args.min_system_free_percent:
        raise MemoryError(
            f"Final system-wide free memory was below the {args.min_system_free_percent}% stop threshold"
        )
    if any(
        item.get("system_memory_free_percent") is not None
        and item["system_memory_free_percent"] < args.min_system_free_percent
        for item in memory_samples
    ):
        raise MemoryError(
            f"System-wide free memory crossed the {args.min_system_free_percent}% stop threshold during inference"
        )

    gene_to_index = {gene: index for index, gene in enumerate(genes)}
    signed, up, down = parse_response(response, gene_to_index)
    residual = np.zeros_like(baseline)
    features, control_values, indices = [], [], []
    for direction, selected in ((1.0, up), (0.0, down)):
        for rank, gene in enumerate(selected):
            index = gene_to_index[gene]
            features.append(
                [direction, float(rank), float(len(up)), float(len(down))]
                + MEAN_GLOBAL_TASK_ONE_HOT
            )
            control_values.append(baseline[index])
            indices.append(index)
    if features:
        with torch.no_grad():
            deltas = decoder(
                torch.tensor(features, dtype=torch.float32),
                torch.tensor(control_values, dtype=torch.float32),
            ).cpu().numpy().flatten()
        residual[indices] = deltas
    predicted_expression = baseline + residual
    expression_delta = predicted_expression - control_expression
    mps_after_generation = int(torch.mps.driver_allocated_memory())
    memory = {
        "peak_process_rss_bytes": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "mps_driver_allocated_after_model_load_bytes": mps_after_load,
        "mps_driver_allocated_after_generation_bytes": mps_after_generation,
        "mps_allocation_limit_bytes": MAX_MPS_BYTES,
    }
    result = {
        "model_id": MODEL_ID,
        "model_revision": MODEL_REVISION,
        "model_path": str(model_dir),
        "python": platform.python_version(),
        "torch": torch.__version__,
        "transformers": __import__("transformers").__version__,
        "bitsandbytes": __import__("bitsandbytes").__version__ if args.quantization == "bnb4" else None,
        "kernels": __import__("kernels").__version__ if args.quantization == "metal2" else None,
        "device": str(model.device),
        "device_map": "explicit MPS placement",
        "quantization": quantization_name,
        "do_sample": not args.greedy,
        "temperature": None if args.greedy else 0.7,
        "minimum_system_free_percent": args.min_system_free_percent,
        "metal_config": {"bits": 2, "group_size": 64} if args.quantization == "metal2" else None,
        "max_wall_seconds": args.max_wall_seconds,
        "model_load_mps_driver_allocated_bytes": mps_after_load,
        "mps_driver_allocated_after_generation_bytes": generation_mps_bytes,
        "example": "Tahoe Panobinostat, 0.5 uM, official quickstart",
        "max_new_tokens": args.max_new_tokens,
        "prompt_tokens": int(inputs["input_ids"].shape[1]),
        "generated_tokens": int(outputs.shape[1] - inputs["input_ids"].shape[1]),
        "truncated": bool(truncated),
        "seed": 0,
        "do_sample": True,
        "temperature": 0.7,
        "generation_seconds": generation_seconds,
        "model_load_seconds": load_seconds,
        "total_seconds": time.perf_counter() - total_start,
        "memory_sample_interval_seconds": 2.0,
        "system_memory_samples": memory_samples,
        "signed_tokens": signed,
        "valid_tahoe_gene_tokens": len(up) + len(down),
        "invalid_signed_tokens": [
            token for token in signed if token[1:].upper() not in gene_to_index
        ],
        "collagen_v": {
            gene: {
                "mean_global_baseline_delta_log1p_normalized_expression": float(mean_deltas[gene]),
                f"signed_residual_token_in_{args.max_new_tokens}_token_output": gene in up or gene in down,
                "reconstructed_expression_delta_from_control": float(
                    expression_delta[gene_to_index[gene]]
                ),
                "interpretation": (
                    "baseline only; no gene-specific residual token in this truncated output"
                    if gene not in up and gene not in down
                    else "baseline plus decoded residual; smoke output only"
                ),
            }
            for gene in ("COL5A1", "COL5A2") if gene in gene_to_index
        },
        "expression_delta_scale": "decoder output minus input on the model's normalized log1p expression scale; not conventional log2 fold change",
        "predicted_expression_nonnegative": bool(np.all(predicted_expression >= 0)),
        "memory": memory,
        "response": response,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    progress_path.unlink(missing_ok=True)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
