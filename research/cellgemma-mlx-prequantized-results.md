# Pre-quantized CellGemma MLX feasibility on the 24 GB M5

**Issue:** [#106](https://github.com/lurifaxel/eds/issues/106)

**Date:** 2026-12-05

**Conclusion:** This pinned third-party MLX 4-bit checkpoint completed the 50-token official Tahoe quickstart within the prespecified 25% system-free-memory floor. A matched greedy MPS reference did not complete because it crossed the same floor before producing a token. No model-accuracy or cEDS result is available.

## Candidate and provenance

The candidate was `pratikgx/cellgemma-e4b-MLX-4bit`, Hub revision `ff849b43bae9a275008d96a6b2818a5365561f79`, retrieved from the [model card](https://huggingface.co/pratikgx/cellgemma-e4b-MLX-4bit) and [Hub revision metadata](https://huggingface.co/api/models/pratikgx/cellgemma-e4b-MLX-4bit/tree/ff849b43bae9a275008d96a6b2818a5365561f79?recursive=true&expand=true). The card declares Apache-2.0 and says it was directly converted from Google's official `google/cellgemma-e4b` weights without additional training. It describes 4-bit affine group-size-64 attention and MLP projections, with BF16 token embeddings, per-layer embeddings and layer norms, and an 8-bit router projection. Its own benchmark and gene-rank comparisons are reported on a 64 GB M5 Pro, not this device; the card warns that 4-bit output ranks drift from BF16.

The three safetensors shards total 9,869,010,562 bytes (9.19 GiB). Their SHA-256 values matched Hugging Face LFS metadata. The `tokenizer.json` hash also matched Hub metadata. The safetensors index assigned all 1,181 tensor entries to their corresponding shard with no missing or extra keys. No remote code was enabled. The candidate's model type is `gemma4_text`; its declared quantization is 4-bit affine, group size 64.

The official tokenizer file SHA-256 is `5a30584f1062c75d8817ebf2abc46f94293ecd38d0ad2de2b6a8fc9df8879bfe`; the candidate tokenizer file SHA-256 is `70a0687845650b46ebf14dfab645e654f43d404f739b4896ccd97c57b6920096`. Despite differing file hashes, the parsed JSON objects and all 282,240 token-to-ID mappings are identical. The exact official Tahoe Panobinostat prompt encoded to 4,128 tokens in both tokenizers, with identical full ID arrays and BOS/turn token IDs. Prompt ID array SHA-256: `1b3d83409c3bcec2eb7adb14a32a8a38e20daf11ced253dc8bff575bda4de09f`.

## Prespecified run and result

The run used the local official base snapshot at revision `6212145e0131d3744171739ea5232afc6aaa7c76` for the published 4,128-token Tahoe Panobinostat 0.5 µM prompt, and the pinned pre-quantized candidate. Start threshold was 50% system-free memory; stop threshold was 25%, with a 180-second ceiling. No dataset or second copy of the base model was downloaded.

| Measure | Observed |
| --- | ---: |
| Start system-free memory | 86% |
| Load time | 1.043 s |
| Prompt processing | 1,320.8 tokens/s, about 3.13 s to first token |
| Greedy decode | 31.26 tokens/s |
| Total process time | 5.805 s |
| Output | 50 tokens; reached token cap |
| Valid signed gene tokens | 25 / 25; zero invalid, zero duplicates |
| MLX active memory after load | 9.870 GB |
| Peak MLX memory after prompt/generation | 10.789 GB |
| Peak process RSS | 9.016 GB |
| Minimum sampled system-free memory | 39% |
| Sampled swap | 2,096.69 MiB throughout |

The model generated the following 25 signed genes: `+HSP90B1 -MDM2 +HSPA5 -SMAD3 +PDIA4 -PTPRJ +CALR -CA12 +H1-0 -FNDC3B +H3-3B -GRB10 +MYH9 -SOD2 +HSP90AA1 -GBE1 +AREG -SPTBN1 +SAT1 -NDRG1 +DHRS2 -PTK2 +ARL6IP1 -USP34 +JPT1`. These are unvalidated model output labels from a non-cEDS tool prompt, not observed biological results. Full environment, memory samples, generated token IDs, and output are in [the machine-readable MLX record](cellgemma-mlx-prequantized-mlx-greedy.json).

## Greedy MPS reference attempt

The comparison used the existing official `google/cellgemma-e4b` snapshot in the frozen PyTorch 2.15.0 / Transformers 5.25.1 / bitsandbytes 0.50.2 environment with explicit MPS placement, 4-bit weights, BF16 compute, greedy decoding, the same prompt and a 50-token cap. The preflight sample showed 83% free memory. During the first model forward, the monitor observed 22% free and stopped the run under the 25% rule. The process exited with code 130 before generating a token. After exit, free memory recovered to 80%. No lower-floor or shorter-context retry was made. The resource samples and failure summary are in [the MPS stop record](cellgemma-mlx-prequantized-mps-greedy-resource-stop.json).

Because the matched MPS reference did not produce output, this work reports no greedy inter-implementation overlap, rank correlation, or decoder comparison. The existing original MPS result used sampling, so it is not substituted as a greedy reference. The candidate model card's 64 GB M5 Pro comparison is author-reported and not an independent reference for this run.

## Interpretation and next step

The pre-quantized MLX checkpoint is a feasible 24 GB M5 runtime path for this capped example while retaining the 25% memory margin. It completed with 39% minimum sampled system-free memory, whereas the earlier BF16 MLX prefill attempts crossed the floor at 19% and 21% under their respective conditions. Those runs were not controlled comparisons, so they do not quantify relative memory savings. This is a runtime feasibility result only. It does not show that the quantized output is accurate, biologically useful, or suitable for cEDS prioritization.

## Official reference snapshot integrity addendum

After the run, the three official base-model shards in the local snapshot at revision `6212145e0131d3744171739ea5232afc6aaa7c76` were independently hashed with SHA-256 and checked against the pinned Hugging Face model API manifest [S300]. All sizes and hashes matched: `model-00001-of-00003.safetensors`, 4,953,075,430 bytes, `d32c67754e1bf17fe98d5905fe069f31e4d713dd22851bb8e45ee54ff8bbe5b9`; `model-00002-of-00003.safetensors`, 6,069,289,112 bytes, `1169c1e380b2058920ef491f7d2ce07349d29ff0d7e8b7d628b65a287eeed088`; `model-00003-of-00003.safetensors`, 4,438,775,486 bytes, `8ca25d2f8050af10a6837ff7b281f2e7a890b800f39284ec2c50687eeb5bae37`. This confirms integrity of the official model weights used for the bounded MPS reference attempt; it does not change the threshold stop or provide a generated comparator response.

## Decision

Close the bounded #106 comparison as infeasible on the currently authorized 24 GB M5. The exact matched greedy MPS reference crossed the prespecified 25% free-memory floor at 22% before producing a token. The issue's completion rule explicitly permits closing when a safeguarded reference cannot be obtained on authorized hardware. Do not retry by lowering the floor or reducing the prompt. Reopen only if another authorized, compatible system becomes available that can run the exact greedy reference under the same safeguards.

The pre-quantized MLX 4-bit path remains a demonstrated runtime option for this capped example. Cross-implementation concordance remains unknown; this decision does not validate accuracy, biology, or a cEDS use case.
