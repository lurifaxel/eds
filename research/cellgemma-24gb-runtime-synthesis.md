# CellGemma local-runtime synthesis — issue #84

**Date:** 2026-12-05

**Conclusion:** The M5 24 GB Mac can run the pinned official Tahoe quickstart in Transformers with 4-bit weights and BF16 compute at a 50-token cap. This is the only completed local configuration. Alternative low-bit paths either fail at kernel loading or cross the prespecified memory floor before generating a token. The results characterize execution only, not prediction accuracy or cEDS biology.

## Runtime evidence

| Run | Load | Generation | Total | Peak process RSS | MPS allocation after load / generation | Lowest sampled system-free memory | Output |
|---|---:|---:|---:|---:|---:|---:|---|
| Original M5 4-bit/BF16, 50-token cap | 9.69 s | 11.07 s | 22.22 s | 2.57 GB | Not saved / 13.62 GB | 22% (reported in original run) | 50 tokens; 25 valid signed genes; 0 invalid |
| Repeat M5 4-bit/BF16, 50-token cap | 6.41 s | 6.82 s | 14.25 s | 8.50 GB | 9.80 / 13.62 GB | Not retained by runner | Same decoded response as original |
| Corrected repeat, M5 4-bit/BF16, 50-token cap | 7.07 s | 7.00 s | 15.14 s | 8.19 GB | 9.80 / 13.62 GB | 25% across nine samples | Same decoded response; 25 valid signed genes; 0 invalid |
| M5 Metal affine 2-bit, group 64 | Model loaded | First forward failed | — | — | Passed 14 GiB load check / — | 21% | No token; pinned Transformers requested unavailable v1 kernel for Torch 2.15 |
| M5 MLX-LM development snapshot, one-step limit | Model loaded in ~3.3 s | Stopped during prompt prefill | — | ~8.4 GiB max RSS in reduced-prefill attempt | Not reported by MLX | 19% (2,048 prefill); 21% (512 prefill) | No token; 25% free-memory stop |

Source records: [original benchmark](https://github.com/lurifaxel/eds/blob/research/issue-84-cellgemma-24gb/research/cellgemma-24gb-benchmark.md), [Metal 2-bit result](cellgemma-24gb-metal-2bit-result.md), [MLX one-step result](cellgemma-mlx-one-step-result.json), [repeat 1](cellgemma-24gb-bnb4-repeat-result.json), [repeat 2 with memory samples](cellgemma-24gb-bnb4-repeat2-result.json).

## Interpretation and practical limit

- The three seed-0 M5 4-bit quickstart runs decoded the same signed-token response: 25 valid Tahoe genes, no invalid signed tokens. The repeat runs were faster than the first, but the page-cache state and system conditions were uncontrolled; this is not a cold/warm causal comparison or a speedup estimate.
- The repeat with retained monitoring sampled system-free memory down to 25% and swap use up to 3509.75 MiB. Post-run memory recovered; the 4-bit run completed under the original 20%/14 GiB/180 s limits. Peak process RSS varied materially across runs (2.57–8.50 GB), so do not treat one RSS sample as a stable model footprint.
- The 2-bit Metal attempt loaded the model but failed on its first forward because the pinned Transformers build asks for kernel v1, with no compatible Torch 2.15 build. No performance or quality comparison is available.
- Current MLX-LM development source matches the checkpoint architecture and tokenizer IDs, and loads the checkpoint. However, the one-step 4,128-token prefill crossed the 25% safety floor with both default and 512-token chunking. No token, decoder compatibility, or useful MLX inference was demonstrated.
- The 50-token output omits gene-specific COL5A1/COL5A2 residual tokens; the decoder reports only baseline changes for those genes in this single smoke example. This is not a biological negative or an accuracy result.
- The separate #95 50/80-token six-case evaluation found more unique valid genes with the longer cap but no RMSE/Pearson improvement; all six outputs remained truncated. It does not justify raising the local default cap based on accuracy.

## Recommendation and unresolved limits

For bounded local execution, use explicit MPS, 4-bit weights, BF16 compute, the pinned local checkpoint, and a 50-token cap with active memory/swap monitoring. Keep a ≥20% system-free-memory stop, 14 GiB MPS ceiling, and wall-time checkpoint. The 25-token run truncated a signed gene; longer output improved list coverage in #95 without improved measured accuracy. The 4-bit demo has not been formally accuracy-benchmarked by the model authors, and this work did not validate task accuracy. Full BF16, controlled warm-start timing, a separate prefill-throughput measure, and alternate released Metal kernels remain unmeasured. No cloud run, model change, or treatment conclusion is authorized or implied.
