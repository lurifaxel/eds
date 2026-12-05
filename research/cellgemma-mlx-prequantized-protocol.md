# CellGemma pre-quantized MLX M5 follow-up

**Issue:** [#106](https://github.com/lurifaxel/eds/issues/106)  
**Date:** 2026-12-05  
**Status:** Prespecified; candidate metadata verified, model files not yet downloaded.

## Question and rationale

Can the third-party pre-quantized MLX export `pratikgx/cellgemma-e4b-MLX-4bit` run the official Tahoe Panobinostat 0.5 µM quickstart on the 24 GB M5 within a 25% system-free-memory floor? If it runs, how closely does its deterministic greedy signed-gene output agree with a greedy output from the existing supported 4-bit/BF16 MPS implementation using the same prompt and tokenizer IDs?

Issue #84 completed the original M5 4-bit/BF16 run and found the MLX full-precision path exceeded its conservative memory stop during prefill. The new checkpoint's model card reports a PLE-safe MLX 4-bit conversion from Google's official CellGemma weights, 9.23 GiB on disk, and lower peak MLX memory on a 64 GB M5 Pro. It explicitly warns that the 4-bit gene ranks drift from BF16. Those resource and comparison values are self-reported on different hardware and do not establish feasibility or fidelity on this 24 GB Mac.

## Provenance and inputs

- Official base: `google/cellgemma-e4b`, revision `6212145e0131d3744171739ea5232afc6aaa7c76`; model card declares Apache-2.0.
- Candidate: `pratikgx/cellgemma-e4b-MLX-4bit`, Hub revision `ff849b43bae9a275008d96a6b2818a5365561f79`, last modified 2026-12-02. Candidate card declares Apache-2.0 and says it was converted directly from the official weights without additional training.
- Candidate weight files: `model-00001-of-00003.safetensors` 3,744,670,455 bytes, SHA-256 `d2508c602bb0420a37e5a67b8f0502df2f130fae09a64f5a5c4d9bbaf9ef5b43`; `model-00002-of-00003.safetensors` 6,069,289,109 bytes, SHA-256 `f58f1c952a7bf940b384d846d3d044f331e5ec31bff524a7b642cf82eac578de`; `model-00003-of-00003.safetensors` 55,050,998 bytes, SHA-256 `8606f1c240fff619ef3704acd662954f2c8d1f2d8a550b8128893fa8e71c23c6`. These are Hugging Face LFS object hashes reported by the official Hub API; recompute after download.
- Other required assets: `model.safetensors.index.json` 102,480 bytes, `tokenizer.json` 36,338,171 bytes (Hub SHA-256 `70a0687845650b46ebf14dfab645e654f43d404f739b4896ccd97c57b6920096`), `tokenizer_config.json`, `config.json`, and `generation_config.json`. No ExpressionDecoder or control assets are needed for the loader/runtime check; use the existing pinned official source copy for those if downstream reconstruction is attempted.
- Model card reports 4-bit affine group-size-64 attention/MLP projections, BF16 token embeddings, per-layer embeddings and layer norms, and an 8-bit router projection. The total checkpoint weight size is 9,909,955,562 bytes (about 9.23 GiB), plus small metadata/tokenizer assets.
- At preflight (2026-12-05): 24 GiB unified memory; 86% system memory free; swap used 2,104.69 MiB; 412 GiB disk available. No CellGemma or MLX inference process was active.
- Available isolated MLX environment: Python 3.13.15, `mlx==0.32.5`, `mlx-metal==0.32.5`, `transformers==5.26.0`, `numpy==2.5.5`, `safetensors==0.8.0`, and MLX-LM source commit `3c5fda5c25b7a0822fbd5db7d4b9223a6f9a18ca`. PyTorch is not installed in this environment. Use the existing frozen PyTorch/Transformers environment for the original MPS greedy reference; record its exact versions separately.

## Prespecified protocol

1. Download only the pinned candidate snapshot to a dedicated task cache. Do not fetch a second copy of the official 15.6 GB base model. Record actual file sizes and recomputed SHA-256 values before loading.
2. Read the candidate card and config and inspect the safetensors index and headers. Do not execute repository code or use `trust_remote_code`.
3. Before allocating model weights, encode the exact official 4,128-token Tahoe prompt, including BOS and turn markers, with both the candidate MLX tokenizer and frozen Hugging Face tokenizer. Require exact full ID-array and inspected special-token parity; stop before loading if parity fails.
4. Start only at >=50% system-wide free memory. Record `memory_pressure`, swap use and available disk. Load the pre-quantized model in one bounded process and attempt one greedy token using the official turn wrapper. Maximum 180 seconds; stop the process at <25% free memory or on instability. Do not retry with shorter prompt/context or reduced memory floor.
5. Only if the one-token check completes and post-step free memory remains >=25%, run one deterministic greedy generation capped at 50 tokens on the same official prompt, with the same 180-second and 25% stops. Record 2-second system-memory/swap samples, process peak RSS, MLX peak/active memory where available, load/prefill/generation time, token count, finish reason, and signed-token validity.
6. Generate one greedy reference from the existing 4-bit/BF16 explicit-MPS configuration using the same prompt and tokenizer IDs, if the existing frozen runner can do so without changing other settings. Record the baseline separately. Compare exact decoded text, valid-token count, direction-specific top-10/top-50 overlap, signed-rank correlation and ExpressionDecoder outputs only as inter-implementation concordance. Do not describe this as accuracy or use a ground-truth claim.
7. Preserve any threshold stop or incompatibility without retries. Do not run drug ranking, candidate selection, cloud inference, or a full virtual screen.

## Decision thresholds and limitations

- **Fit:** both one-token and 50-token runs complete within 180 seconds while system free memory never falls below 25%; where reported, MPS allocation remains <=14 GiB.
- **Resource no-go:** either run is stopped at the threshold. This does not imply architecture incompatibility.
- **Compatibility no-go:** tokenizer parity fails, model/config/weight loading fails, or the prequantized tensors cannot be loaded by the pinned MLX-LM integration.
- An output match or overlap against another implementation measures reproducibility between two computational configurations, not biological validity. The candidate is a third-party quantized derivative. The author's 64 GB M5 Pro benchmark is not an independent replication, and rank drift is a known limitation.

## Results

Pending download and bounded execution. No inference, biological scoring, or treatment conclusion has been made.
