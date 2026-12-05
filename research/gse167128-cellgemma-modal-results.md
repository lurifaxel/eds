# CellGemma Modal smoke tests and output-cap experiment

**Status:** #113 operational validation passed. #112 bounded exploratory run completed. The longer output did not improve prediction accuracy. No confirmatory or therapeutic inference is supported.

## Protocol and provenance

The experiment followed the frozen [#112 issue protocol](https://github.com/lurifaxel/eds/issues/112) and [runner guide](gse167128-modal-runner.md). It used the three prespecified GSE167128 conditions from one previously inspected, non-cEDS donor-derived fibroblast line. It compared 80 and up to 8,192 generated tokens on one A100-80GB using BF16, pinned `google/cellgemma-e4b` revision `6212145e0131d3744171739ea5232afc6aaa7c76`, seed 0, temperature 0.7, and frozen local decoders. No decoder was refit. Only the three approved public-data prompts were sent; treated expression, decoders, and evaluation data stayed local.

All six generations returned. At 80 tokens, all three outputs hit the cap. At 8,192, `RNAtagTest4/d13` stopped naturally after 1,227 tokens; the other two reached the cap. “Complete” means every case returned, not that every response reached natural EOS. The run used PyTorch 2.15.0+cu132, CUDA 13.2, Transformers 5.25.1, and an NVIDIA A100-SXM4-80GB. The batch ran for 1,835.24 seconds.

The primary decision rule required the longer arm to improve aggregate delta RMSE over the 80-token arm and both simple baselines without material ECM/stress deterioration. The rule was not met. All results are descriptive across three conditions; no significance test was planned or performed.

## Results

Lower RMSE is better. Pearson and ECM/stress RMSE are secondary diagnostics. Values are means across three conditions.

| Decoder or baseline | Cap 80 delta RMSE | Cap 80 Pearson | Cap 80 ECM/stress RMSE | Cap 8,192 delta RMSE | Cap 8,192 Pearson | Cap 8,192 ECM/stress RMSE |
|---|---:|---:|---:|---:|---:|---:|
| No change | 0.272397 | — | 0.309264 | 0.272397 | — | 0.309264 |
| Training-only mean shift | 0.274065 | 0.157739 | 0.294986 | 0.274065 | 0.157739 | 0.294986 |
| CellGemma ridge | 0.275576 | 0.149957 | 0.304486 | 0.337855 | 0.098166 | 0.397168 |
| CellGemma rank-to-effect | 0.280342 | 0.131284 | 0.393710 | 0.324637 | 0.096060 | 0.439955 |

The longer cap increased mean unique valid signed-gene coverage from 38.3 to 1,984.3 genes per case. It also produced 496 total unknown signed tokens, three malformed tokens, and 2,352 duplicate occurrences across cases. At cap 80, there were five unknown signed tokens, no malformed tokens, and no duplicates. Coverage increased without better accuracy; both decoder methods worsened on delta RMSE, Pearson, and ECM/stress RMSE at the longer cap.

Observed normalized-expression deltas and decoder outputs for collagen V genes are listed below. A delta assigned through a baseline fallback is not a CellGemma prediction. Target status in the case JSON indicates whether a gene token was present or remained unknown.

| Condition | Observed COL5A1 / COL5A2 | Cap 80 ridge output status | Cap 8,192 ridge output status |
|---|---:|---|---|
| RNAtagTest4/d13 | −0.2286 / −0.2372 | COL5A1 unknown; COL5A2 decoded (−0.7167) | COL5A1 absent after natural EOS, baseline only; COL5A2 decoded (−0.7587) |
| RNAtagTest5/d37 | +0.0085 / +0.0440 | Both unknown due to truncation | Both unknown due to truncation |
| RNAtagTest6/pair_10 | −0.0688 / −0.4371 | Both unknown due to truncation | COL5A1 decoded (+0.6308), opposite the observed direction; COL5A2 unknown |

All delta values use the saved normalized log1p profiles and remain transcript-level comparisons. They do not measure collagen V protein, fibril assembly, matrix function, or patient benefit.

## Operational results and resource use

- CPU smoke: passed. The returned synthetic input hash matched. Billing visibility was delayed and did not invalidate the returned result.
- GPU smoke: passed on the second attempt. It loaded the pinned model and returned 16 synthetic tokens on A100-80GB. The first attempt failed during local deserialization after remote generation; the plain-text PyTorch version fix resolved it.
- Full #112: all six case outputs returned; local evaluation completed. First app stopped before tasks after the same serialization issue was found in the runner. Its retry completed successfully.
- All task apps are stopped. The one-off model cache was deleted after output retrieval.
- Final Modal workspace summary for December reports `$1.61861917` metered and `$0` billed. This is workspace-wide and may include other activity; the summary attributes `$1.55801340` to ephemeral apps and `$0.05850411` to network egress. The project remained under the authorized `$10` credit ceiling and `$0` out-of-pocket limit. Usage reports can lag.
- Smoke manifests, including failed attempts, are preserved under [`smoke/`](cellgemma-modal-2026-12-05/smoke/). The full generation outputs, per-cap evaluations, manifests, and comparison are preserved under [`run/`](cellgemma-modal-2026-12-05/run/). Each response and prompt hash remains in the per-case artifact; prompt text itself is not duplicated here.

## Interpretation and review

This experiment does not support predictive utility beyond simple baselines or therapeutic utility. It does not disprove possible utility in another context. The long cap traded prediction performance for greater token coverage in a tiny, already inspected test set. Unknown tokens in truncated responses are not zero-response observations. One long response ended naturally, so absent COL5A1 there is classified as baseline-only, not truncation-unknown.

An independent AI critical reviewer checked all run manifests, prompt hashes, case coverage, metrics, and collagen V interpretation. It found no material data or interpretation errors and agreed that this is a bounded negative benchmark result. This review is not qualified human or specialist review.

Limitations include reuse of three previously inspected conditions, one non-cEDS cell line, small descriptive sample count, incomplete outputs, unknown chemical pretraining overlap, and no protein or matrix assay. Do not advance to broader candidate screening on these results. Reconsider only with independent donor- or disease-relevant validation and prespecified improvement over simple baselines.

## Reproduction

The run used the approved remote launcher. Evaluation is local and uses the frozen preprocessing and decoder artifacts:

```sh
uv run --with numpy==2.5.5 python3 scripts/evaluate_gse167128_cellgemma_modal.py research/gse167128-results/modal-cellgemma-runs/20261205T200558Z-976ce48c
```

The raw response and evaluation files are in the versioned artifact directory linked above. Their manifests contain the pinned model revision, generation parameters, per-case prompt and response hashes, runtime metadata, and generation status.
