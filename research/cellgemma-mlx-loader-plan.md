# CellGemma MLX-LM bounded loader/decoder check

**Status:** Completed with a resource no-go at the one-step prefill gate.

**Date:** 2026-12-05

## Question and expected information gain

Can upstream MLX-LM at the exact source revision containing its `gemma4_text` implementation load the locally cached CellGemma checkpoint, preserve tokenizer IDs for the frozen quickstart prefix, and complete one decoder step on the 24 GB M5 without crossing conservative memory limits? A positive result unlocks a later, separately prespecified 50-token runtime comparison. A no-go identifies an architecture, tokenizer, dependency, or resource barrier before a larger run.

## Evidence and limits

The local checkpoint is `google/cellgemma-e4b` revision `6212145e0131d3744171739ea5232afc6aaa7c76`, with `model_type=gemma4_text`, 42 layers, per-layer input embeddings, 18 shared-KV layers, and standard `tokenizer.json`. Upstream's latest published MLX-LM release is v0.32.2, which predates its current `gemma4_text` source layout. Pin MLX-LM to upstream commit `3c5fda5c25b7a0822fbd5db7d4b9223a6f9a18ca` (current main at planning time) and MLX to PyPI `0.32.5`; use Python 3.13 in a dedicated venv. This is a pinned development snapshot, not a released MLX-LM build. Check dependency resolution and model support before loading.

The Mac currently has 24 GiB unified memory and over 400 GiB free disk. The previous Metal load reached 21% system-free memory and 6374 MiB swap. A full-precision MLX load may exceed the new conservative threshold; an early resource no-go is acceptable and must be preserved.

## Prespecified protocol

1. Create a separate venv under `~/.cache/eds-cellgemma-mlx-venv`; do not modify the frozen Transformers environment or system Python. Install the exact MLX-LM Git commit and MLX 0.32.5. Record the lock/pip freeze, Python/OS/hardware, source commit, and install errors. Do not fetch any model or dataset; set Hugging Face offline mode and use only the verified local snapshot.
2. Before model loading, compare the pinned Hugging Face tokenizer and MLX-LM tokenizer encodings for the exact existing 4,128-token Tahoe prompt, including BOS and turn markers. Require identical token ID arrays and special-token IDs. If parity fails, stop with no model load.
3. Perform one cold local model load followed by at most one greedy decoder step over the same prompt. No conversion, quantization, generation loop, warm run, or biological scoring. Save decoded text/token IDs and timings as a technical smoke artifact.
4. Sample system free memory and swap every 2 seconds from before load until exit. Stop the process if system free memory falls below 25%, wall time exceeds 180 seconds, or the process becomes unstable. Capture peak process RSS where available and any MLX/Metal allocation indicators. A stop-triggered failure is a resource result, not a model incompatibility.
5. On completion, document whether all checkpoint weights loaded, tokenizer/prompt parity, first-step success, cold load/step/total time, peak RSS, free-memory/swap trace, and any failures. This one-token smoke cannot establish signed-gene validity, prediction quality, useful throughput, or scientific accuracy.

## Resource-adaptive follow-up

The first correctly invoked decoder attempt loaded the checkpoint and matched tokenizer IDs, but the default 2,048-token prefill chunk crossed the 25% free-memory stop (minimum observed 19%) before completing the first step. No token was generated. One resource-adaptive repeat is prespecified using the supported `prefill_step_size=512`, retaining the same local-only checkpoint, exact token-ID parity, one greedy step maximum, 25% system-free-memory floor, and 180-second wall cap. This tests lower-memory prompt chunking; it does not relax the safety threshold. Preserve a new failure if the smaller chunk still crosses the cutoff.

## Completion criteria

Complete when the isolated environment and artifacts are reproducible and either (a) the exact local checkpoint/tokenizer completes the bounded load and one-step smoke within all limits, or (b) a specific compatibility/resource no-go is documented. Before a 50-token run, update this issue and prespecify output validation and corresponding memory/time thresholds.

## Official sources

- [MLX-LM release v0.32.2](https://github.com/ml-explore/mlx-lm/releases/tag/v0.32.2)
- [Pinned upstream source commit](https://github.com/ml-explore/mlx-lm/commit/3c5fda5c25b7a0822fbd5db7d4b9223a6f9a18ca)
- [Gemma4 text implementation at the pinned commit](https://github.com/ml-explore/mlx-lm/tree/3c5fda5c25b7a0822fbd5db7d4b9223a6f9a18ca/mlx_lm/models/gemma4_text)


## Result

The isolated environment installed successfully and exposed the pinned `gemma4_text` implementation. The baseline and MLX-loaded tokenizers produced identical IDs for the exact 4,128-token Tahoe prompt and identical inspected special-token IDs. `mlx_lm.load(..., lazy=False)` returned successfully in about 3.3–3.7 seconds. However, the first prefill step crossed the 25% system-free-memory floor before one output token was generated. With default 2,048-token prefill chunks the sampled minimum was 19%; repeating with supported `prefill_step_size=512` still reached 21%. Each process was interrupted under the stop rule; after exit free memory recovered to 85%, and no MLX process remained. See the [attempt records](cellgemma-mlx-one-step-attempt1.json), [second attempt record](cellgemma-mlx-one-step-attempt2.json), [default-prefill stop](cellgemma-mlx-one-step-attempt3.json), and [final result](cellgemma-mlx-one-step-result.json). No decoder token, signed-gene validity, prediction, or biological result was obtained. No further retry below the stop threshold is planned.
