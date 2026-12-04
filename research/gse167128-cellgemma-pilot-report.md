# GSE167128 CellGemma feasibility pilot

Status: exploratory pilot and independent critical review complete.

## Question and scope

Do CellGemma-generated signed tokens add useful expression information beyond no-change and the training-only mean-shift baseline in three GSE167128 conditions?

This is a bounded prediction feasibility analysis, not a cEDS treatment evaluation. The model used a non-cEDS GM00942 dermal fibroblast line. Its response conditions were selected from the locked test partition without consulting treatment profiles. The test set had already informed the #81 oracle analysis, so these results are exploratory.

## Execution

The protocol was frozen before generation in commit `4cbbb5b`. The runner used CellGemma E4B revision `6212145e0131d3744171739ea5232afc6aaa7c76` and locally cached weights. Three test conditions were selected, one per run: lapatinib ditosylate, regorafenib, and a JNJ-7706621 plus SB-202190 combination.

Prompts used qualified same-run DMSO control profiles and the training-only mean shift. They did not use treated expression, measured DEGs, or oracle ranks. The primary ridge decoder was selected by validation RMSE. Rank-to-effect was retained as a frozen comparator. Both used the persisted #86 artifact.

Each generation stopped at the 50-token cap. All three outputs are truncated. The output checkpoints, prompts, hashes, predictions, and resource details are preserved in `research/gse167128-results/cellgemma-pilot/`. No DESeq2 contrast was recalculated.

## Results

| Method | Mean condition delta RMSE | Mean condition delta Pearson | ECM/stress panel delta RMSE |
| --- | ---: | ---: | ---: |
| No change | 0.27240 | Undefined | 0.30926 |
| Training mean shift | 0.27406 | 0.15774 | 0.29499 |
| CellGemma plus ridge | 0.27503 | 0.15245 | 0.30443 |
| CellGemma plus rank-to-effect | 0.27843 | 0.13769 | 0.39371 |

The predicted delta for no change is constant zero, so its Pearson correlation is undefined. It is not scored as zero correlation. Ridge and rank-to-effect performed worse than no change and mean shift on mean transcriptome RMSE. Mean shift performed best on the selected ECM/stress panel. These are descriptive results from three previously inspected test conditions, without uncertainty estimates or statistical testing.

Generated-token direction agreed with observed nonzero RNA change signs for 12/25, 13/24, and 15/23 genes across the three conditions. These small, unadjusted diagnostics are not evidence of functional effects. One output repeated `+SNRNP70`. The combination output also contained two signed genes absent from the assay matrix.

COL5A1 and COL5A2 tokens were absent from all three outputs. Because every generation hit the token cap, both targets are unknown due to truncation. Their reconstructed values contain only the training-derived mean shift. They do not indicate absent biological responses.

## Resource use

The run completed in 444 seconds. Per-case generation times were 78.3, 73.8, and 275.8 seconds. The combination prompt took longest. Peak process RSS was 3,187,572,736 bytes. Peak MPS allocation was 14,811,250,688 bytes, below the prespecified 14 GiB limit.

Live process sampling near completion showed about 93% CPU utilization. Aggregate CPU time was not recorded. No GSE167128 R analysis or CellGemma pilot process remains active.

## Interpretation and decision

This pilot does not support a broad CellGemma screen on GSE167128. The selected model-plus-decoder pipelines did not outperform simple baselines. The small test sample, prior test inspection, truncated generation, assay mismatch, unknown compound pretraining overlap, and single non-cEDS line prevent generalization claims.

The data contain no functional collagen V, fibril assembly, matrix, wound, or patient outcome measures. No drug is nominated. Do not interpret these model predictions as treatment advice or therapeutic evidence.

Reconsider an end-to-end benchmark only with a fresh, assay-compatible locked test set, preferably spanning independent donors and runs. Close #82 as a bounded no-advance result. No new issue is opened because that validation resource is unavailable.

## Independent critical review

A separate AI reviewer inspected the protocol, runner, provenance, outputs and metrics. The reviewer independently recalculated ridge RMSE and found it consistent. It confirmed that treatment profiles were accessed only after all three generations and saved predictions. It found no material scientific or statistical error. The reviewer did not run inference or refit models and is not a qualified human specialist.

The review identified missing per-case progress messages and aggregate CPU measurement in the runner used for this execution. A follow-up runner change adds those measurements for future runs. Historical metrics record a 93% live CPU sample near completion; total CPU time remains unavailable. No additional inference was run.

## Reproducibility

Run the pilot with:

```sh
/Users/axel/.cache/eds-cellgemma-venv/bin/python scripts/run_gse167128_cellgemma_pilot.py
```

The runner reuses checksum-matched per-condition outputs and saves each generation before evaluating measured responses. See the [frozen protocol](research/gse167128-cellgemma-pilot-protocol.md) and [issue #82](https://github.com/lurifaxel/eds/issues/82).

Independent AI critical review is complete. It reproduced ridge RMSE and found no material error. Qualified human specialist review remains outstanding.
