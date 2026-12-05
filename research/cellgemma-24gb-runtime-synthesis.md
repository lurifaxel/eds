# CellGemma local-runtime synthesis — issues #84 and #106

**Date:** 2026-12-05

**Conclusion:** The M5 24 GB Mac can run the official Tahoe quickstart with the pinned Transformers 4-bit/BF16 configuration and with a pinned third-party pre-quantized MLX 4-bit checkpoint, each at a 50-token cap under its documented memory stop. The results characterize execution only, not prediction accuracy or cEDS biology. The matched greedy MPS reference for #106 crossed the 25% memory floor before generating a token; cross-implementation concordance is infeasible on the currently authorized hardware and remains unknown.

## Runtime evidence

| Run | Load | Generation | Total | Peak process RSS | MPS allocation after load / generation | Lowest sampled system-free memory | Output |
|---|---:|---:|---:|---:|---:|---:|---|
| Original M5 4-bit/BF16, 50-token cap | 9.69 s | 11.07 s | 22.22 s | 2.57 GB | Not saved / 13.62 GB | 22% (reported in original run) | 50 tokens; 25 valid signed genes; 0 invalid |
| Repeat M5 4-bit/BF16, 50-token cap | 6.41 s | 6.82 s | 14.25 s | 8.50 GB | 9.80 / 13.62 GB | Not retained by runner | Same decoded response as original |
| Corrected repeat, M5 4-bit/BF16, 50-token cap | 7.07 s | 7.00 s | 15.14 s | 8.19 GB | 9.80 / 13.62 GB | 25% across nine samples | Same decoded response; 25 valid signed genes; 0 invalid |
| M5 Metal affine 2-bit, group 64 | Model loaded | First forward failed | — | — | Passed 14 GiB load check / — | 21% | No token; pinned Transformers requested unavailable v1 kernel for Torch 2.15 |
| M5 MLX-LM development snapshot, one-step limit | Model loaded in ~3.3 s | Stopped during prompt prefill | — | ~8.4 GiB max RSS in reduced-prefill attempt | Not reported by MLX | 19% (2,048 prefill); 21% (512 prefill) | No token; 25% free-memory stop |
| Pre-quantized MLX 4-bit, official 4,128-token prompt | 1.04 s | 31.26 tokens/s | 5.81 s | 9.02 GB | Not applicable | 39% | 50 tokens; 25 valid signed genes |
| Matched official MPS 4-bit/BF16 greedy reference | Loaded; stopped on first forward | No token | — | Not retained by interrupted runner | Not retained | 22% (25% stop) | No reference output; no concordance result |

Source records: [original benchmark](https://github.com/lurifaxel/eds/blob/research/issue-84-cellgemma-24gb/research/cellgemma-24gb-benchmark.md), [Metal 2-bit result](cellgemma-24gb-metal-2bit-result.md), [MLX one-step result](cellgemma-mlx-one-step-result.json), [repeat 1](cellgemma-24gb-bnb4-repeat-result.json), [repeat 2 with memory samples](cellgemma-24gb-bnb4-repeat2-result.json), [pre-quantized MLX result](cellgemma-mlx-prequantized-results.md), and [MPS stop record](cellgemma-mlx-prequantized-mps-greedy-resource-stop.json).

## Interpretation and practical limit

- The three seed-0 M5 4-bit quickstart runs decoded the same signed-token response: 25 valid Tahoe genes, no invalid signed tokens. The repeat runs were faster than the first, but the page-cache state and system conditions were uncontrolled; this is not a cold/warm causal comparison or a speedup estimate.
- The repeat with retained monitoring sampled system-free memory down to 25% and swap use up to 3509.75 MiB. Post-run memory recovered; the 4-bit run completed under the original 20%/14 GiB/180 s limits. Peak process RSS varied materially across runs (2.57–8.50 GB), so do not treat one RSS sample as a stable model footprint.
- The 2-bit Metal attempt loaded the model but failed on its first forward because the pinned Transformers build asks for kernel v1, with no compatible Torch 2.15 build. No performance or quality comparison is available.
- Current MLX-LM development source matches the checkpoint architecture and tokenizer IDs, and loads the checkpoint. However, the one-step 4,128-token prefill crossed the 25% safety floor with both default and 512-token chunking. No token, decoder compatibility, or useful MLX inference was demonstrated.
- The pre-quantized MLX 4-bit checkpoint completed the same 4,128-token prompt and a 50-token greedy generation, retaining 39% minimum sampled system-free memory. This is runtime feasibility for a third-party quantized derivative only; no accuracy or biological inference follows. The matched official MPS greedy reference crossed the 25% floor at 22% before producing a token. Issue #106 is closed as an infeasible concordance comparison on the current authorized hardware. Do not lower the floor or retry with a shorter prompt.
- The 50-token output omits gene-specific COL5A1/COL5A2 residual tokens; the decoder reports only baseline changes for those genes in this single smoke example. This is not a biological negative or an accuracy result.
- The separate #95 50/80-token six-case evaluation found more unique valid genes with the longer cap but no RMSE/Pearson improvement; all six outputs remained truncated. It does not justify raising the local default cap based on accuracy.

## Recommendation and unresolved limits

For bounded local execution, use explicit MPS, 4-bit weights, BF16 compute, the pinned local checkpoint, and a 50-token cap with active memory/swap monitoring. Keep a ≥20% system-free-memory stop, 14 GiB MPS ceiling, and wall-time checkpoint. The 25-token run truncated a signed gene; longer output improved list coverage in #95 without improved measured accuracy. The 4-bit demo has not been formally accuracy-benchmarked by the model authors, and this work did not validate task accuracy. Full BF16, controlled warm-start timing, a separate prefill-throughput measure, and alternate released Metal kernels remain unmeasured. No cloud run, model change, or treatment conclusion is authorized or implied.
