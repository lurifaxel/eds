# CellGemma inference on a 24 GB Mac — issue #84

**Status:** Provisional hardware/runtime result; no biological or predictive validation (2026-12-05).

## Question and scope

Can the pinned CellGemma quickstart run more practically on the available 24 GB Mac than on the previously measured 16 GB M1 Pro? This is a hardware/runtime comparison only. It cannot validate CellGemma prediction accuracy for cEDS, GSE167128, collagen V function, or treatment effects.

## Verified host and environment

- MacBook Pro model identifier `Mac17,2`, Apple M5, 10 CPU cores, 24 GB unified memory.
- macOS 27.2.1 (arm64); current host Python is 3.14.6.
- Before downloading, `memory_pressure` reported 83% system-wide free memory and the system volume had 444 GiB available. Access to this machine is available in this session.
- The isolated benchmark environment uses the repository freeze: Python 3.14.5, PyTorch 2.15.0, Transformers 5.25.1, bitsandbytes 0.50.2, and the other exact versions in [`cellgemma-python-freeze.txt`](cellgemma-python-freeze.txt).
- `torch.backends.mps.is_available()` and `is_built()` both returned true on this machine.

The host-specific Python patch differs from the frozen patch, so the benchmark uses the frozen Python 3.14.5 environment rather than the system interpreter.

## Model and benchmark inputs

The official `google/cellgemma-e4b` model is pinned to revision `6212145e0131d3744171739ea5232afc6aaa7c76`. The Hub API returned the same revision, the Apache-2.0 card license, and 15,605,677,626 bytes across 51 files. No model cache existed before this run.

The comparison reuses the official Tahoe Panobinostat 0.5 µM quickstart, prompt, Tahoe control and decoder, explicit MPS placement, 4-bit bitsandbytes quantization, BF16 compute, seed 0, and a 50-token cap. Inputs are loaded from the exact pinned local snapshot after acquisition. Report cold load and generation separately. The output is stochastic and hardware/library behavior may differ.

## Previous 16 GB reference

The recorded M1 Pro run used the same Python/package freeze, model revision, prompt, placement, quantization, precision, seed, and token cap. It had 4,128 input tokens; model load took 11.29 s and generation of 50 tokens took 101.05 s. Peak process RSS was 2.32 GB and MPS driver allocation after generation was 13.08 GB. The previous report records free memory reaching 25% and swap reaching about 9.38 GB of 10.24 GB. It produced 25 valid signed entries; neither COL5A1 nor COL5A2 appeared in the truncated output. These are execution and output observations, not accuracy or biological evidence.

## Execution limits and outstanding results

The first Hub transfer reached about 2.0 GiB in 20 minutes. After the cache copy over Tailscale proved slower, a Hub download with Xet disabled completed the pinned 51-file snapshot. It took 43:57 from the HTTP fallback process start. The cache remains external to Git. Verification resolved the exact pinned local snapshot, checked expected byte sizes for all three shards and key JSON files, parsed the index/tokenizer/control JSON, and opened every safetensors header. The index maps 665 tensors across shards (315, 1, and 349 keys).

## M5 execution and comparison

The official Tahoe Panobinostat 0.5 µM quickstart ran on MPS using the frozen Python/package environment, explicit MPS placement, bitsandbytes 4-bit quantization, BF16 compute, seed 0, and a 50-token cap. The prompt had 4,128 tokens. The run completed in 22.22 s total, with 9.69 s model load and 11.07 s generation. It generated 50 tokens, containing 25 valid signed Tahoe gene tokens and no invalid signed tokens. Peak process RSS was 2.57 GB; MPS driver allocation after generation was 13.62 GB. System-wide free memory was 82% before loading, fell to 22% during weight loading, and recovered to 80% after the run. Swap use was 2.12 GB during loading and 1.97 GB after the run. The process completed without OOM; peak MPS allocation during loading was not instrumented.

| Metric | 16 GB M1 Pro reference | 24 GB M5 | M5 vs M1 |
| --- | ---: | ---: | ---: |
| Prompt tokens | 4,128 | 4,128 | matched |
| Generated tokens | 50 | 50 | matched |
| Valid signed gene tokens | 25 | 25 | matched |
| Invalid signed tokens | 0 | 0 | matched |
| Model load | 11.29 s | 9.69 s | 1.17× faster |
| Generation | 101.05 s | 11.07 s | 9.13× faster |
| Total | 116.47 s | 22.22 s | 5.24× faster |
| Peak process RSS | 2.32 GB | 2.57 GB | 0.25 GB higher |
| MPS allocation after generation | 13.08 GB | 13.62 GB | 0.54 GB higher |
| Observed swap use | 9.38 GB peak | 2.12 GB during load; 1.97 GB after | lower in sampled M5 readings; sampling was not matched |

The signed-token list was identical in these two seeded runs. Neither output contained signed COL5A1 or COL5A2 residual tokens; their reported deltas were baseline-only values from the global mean prediction. This is a single-example runtime comparison, not a reproducibility estimate or a validation of model accuracy, cEDS biology, GSE167128 transfer, collagen V function, or treatment effects. No conclusion about the effect of memory capacity alone follows from the chip-generation comparison.

A separate 25-token run on the same M5/MPS/4-bit/BF16 setup took 5.71 s to generate and 13.64 s total (6.90 s model load in a new process with a likely warm filesystem cache). It produced 12 valid signed genes followed by an incomplete `+` token at the cap; the truncated output is unsuitable for gene-level interpretation. Peak RSS was 7.98 GB and post-generation MPS allocation was 13.62 GB. This supports retaining the 50-token quickstart cap when complete signed-gene entries are required. The two budgets are runtime probes only, not a quality comparison.

## Measured state and limits

- The 24 GB Mac completed both bounded runs within the 15-minute wall-time. MPS driver allocation after generation was 12.69 GiB, below the 14 GiB allocation threshold; peak MPS allocation during weight loading was not instrumented.
- The available M5 is a practical fallback for longer local work than the 16 GB M1 Pro, and this run was much faster; it still entered memory pressure during loading. For repeatable gene-level output, use the 50-token cap, explicit MPS placement, 4-bit weights and BF16 compute, with memory/swap monitoring and a wall-time checkpoint on longer runs.
- The only weight-quantization configuration verified here is 4-bit/BF16 compute. Google documents full BF16 inference at roughly 18 GB of VRAM and describes 4-bit as a lightweight demo whose accuracy is not formally benchmarked ([official inference guide](https://gemma.ai/models/cellgemma/inference/)). Full BF16 was not attempted: the M5 4-bit run itself reduced system-wide free memory to 22% during load, and the checkpoint shards total about 15.46 GB before runtime allocations. Other quantization levels and MLX remain unmeasured.
- The 25-token cap cut off a signed-gene entry, while the 50-token quickstart produced 25 complete valid entries. The 25-token run had the highest observed process RSS (7.98 GB); monitor system memory and swap rather than inferring safety from the MPS post-generation allocation alone.
- No controlled prefill-throughput or persistent-model warm-start measurement was made. The second process had a shorter load time with a likely warm file cache, but it is not a controlled cold/warm comparison.
- The same Tahoe control and decoder reconstruction completed and emitted the same 25 valid signed tokens as the M1 reference. There is no independent prediction benchmark on this example.

The exact 50-token output is preserved in [`cellgemma-24gb-smoke-result.json`](cellgemma-24gb-smoke-result.json), and the 25-token diagnostic in [`cellgemma-24gb-smoke-25token-result.json`](cellgemma-24gb-smoke-25token-result.json). The script is bounded to at most 50 generated tokens and was run from the frozen environment against the pinned local snapshot.

### Current measured state

| Item | Result |
| --- | --- |
| Host and MPS backend | Verified; see above. |
| Frozen Python/package environment | Installed and importable; exact versions match the freeze. |
| Pinned model revision and license | Verified from the Hub API. |
| Model cache | Complete pinned snapshot outside Git; expected file sizes and headers verified. |
| M5 inference runtime, memory, output | Measured at 25- and 50-token caps on MPS/4-bit/BF16; see table, notes and JSON. |
| Recommended local configuration | Explicit MPS, 4-bit weights with BF16 compute, 50-token cap, and active memory/swap monitoring. |
| Immediate next action | Use this bounded configuration only for the preregistered longer-output feasibility pilot; do not infer biological utility from runtime. |

## Sources and provenance

- Official pinned model revision and model card: https://huggingface.co/google/cellgemma-e4b/tree/6212145e0131d3744171739ea5232afc6aaa7c76
- Official inference example and prior run details: [`cellgemma-local-feasibility.md`](cellgemma-local-feasibility.md) and [`cellgemma-smoke-result.json`](cellgemma-smoke-result.json).
- Frozen software inventory: [`cellgemma-python-freeze.txt`](cellgemma-python-freeze.txt).
