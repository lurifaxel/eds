# Bounded decoder optimization ablation

**Issue:** [#87](https://github.com/lurifaxel/eds/issues/87)  
**Status:** Partial exploratory train-validation result. Independent critical review is complete. Feature-scaling and fresh-holdout gates remain unmet.

## Question

The original oracle decoder followed the reported single epoch, batch size 4096, and asymmetric penalty alpha 50. It performed only five optimizer steps. Issue #87 asked whether this weak result reflected limited optimization, loss conservatism, or limited data.

This ablation does not test CellGemma prediction of unknown responses. It cannot nominate treatments or establish relevance to cEDS.

## Prespecified comparison

The original reference model and results were preserved. Three settings were specified before fitting, each with three fixed seeds:

| Setting | Epochs | Batch size | Overprediction penalty |
| --- | ---: | ---: | ---: |
| Reference | 1 | 4096 | 50 |
| A | 20 | 4096 | 50 |
| B | 10 | 512 | 50 |
| C | 10 | 512 | 1 |

The architecture, target construction, asymmetric loss form, preprocessing, locked intervention split, and DESeq2 outputs were retained. Setting C changes the loss penalty as explicitly scoped by issue #87. This is an exploratory decoder ablation, not a replacement for the reference methodology or primary RNA analysis.

Fitting used 19,581 training instances from 37 conditions. Evaluation used 1,458 instances from seven validation conditions. Three seeds were used for each new setting. Frozen mean-shift, rank-to-effect, and ridge predictions were reused. The 11 test conditions were not evaluated. The saved source archive contains all partitions, but downstream arrays retained only training and validation rows.

## Results

Mean per-condition validation metrics are shown below. RMSE and panel RMSE are lower when better; Pearson correlation is higher when better.

| Method | Response RMSE | Response Pearson | ECM/stress-panel RMSE |
| --- | ---: | ---: | ---: |
| Mean shift | 0.276692 | 0.205932 | 0.287950 |
| Rank-to-effect | 0.273928 | 0.261246 | 0.269179 |
| Ridge | 0.273409 | 0.251608 | 0.279661 |
| A: 20 epochs, batch 4096, alpha 50 | 0.272077 (SD 0.000130) | 0.252148 (0.001137) | 0.251861 (0.003756) |
| B: 10 epochs, batch 512, alpha 50 | 0.271795 (0.000028) | 0.254063 (0.000446) | 0.236753 (0.002258) |
| C: 10 epochs, batch 512, alpha 1 | 0.271036 (0.000002) | 0.263320 (0.000080) | 0.223315 (0.004249) |

Values in parentheses are standard deviations across three seeds. Final training residual RMSE decreased from 0.3643 in A to 0.2929 in B and 0.1857 in C. Mean validation residual RMSE decreased from 0.2844 to 0.2554 and 0.1530, respectively.

All three settings reduced response RMSE and panel RMSE relative to each frozen comparator. All three exceeded mean-shift Pearson, but settings A and B remained below rank-to-effect Pearson. Setting C modestly exceeded all three comparator Pearson values. The observed gains are small for transcriptome-wide reconstruction. The comparison does not isolate epoch count, batch size, and penalty independently. Validation performance informed this bounded comparison, so it is not an independent confirmation.

Issue #87 also requested a feature-scaling comparison. The executed plan omitted it, and that completion gate remains unmet. The seven-condition validation set has already informed this ablation; adding another tuning variant would further reuse it. Do not interpret these results as evidence for or against feature scaling.

Collagen-gene metrics are not informative. COL5A1 contributed one validation oracle token, while COL5A2 contributed none. Both genes are directly measured in the source assay, but oracle-token coverage is sparse.

## Execution and reproducibility

The final nine-model fitting pass completed in 4.079 seconds wall time and 2.586 CPU seconds. Peak process RSS was 360.6 MB. Aggregate checkpointed fit time was 1.639 seconds wall and 1.682 CPU seconds.

A later resume check completed in 0.570 seconds wall and 0.570 CPU seconds, with 337.2 MB peak RSS. It reused all nine saved models and trained zero epochs. No EDS analysis process remains active.

Models, per-epoch histories, logs, metrics, and per-condition validation results are saved under `gse167128-results/decoder-ablation/`. Each checkpoint is resumable. Metrics and checkpoints record input, ablation-code, imported-model-code, runtime, environment-lock, checkpoint, prediction, and output hashes. Resume validation rejects mismatches. The analysis used Python 3.14.5, NumPy 2.5.5, Torch 2.15.0, CPU, and one Torch thread.

The GSE167128 primary and pool-adjusted analyses were not rerun. Their models, contrasts, and progress checkpoints remain in the ignored cache. `scripts/analyze_gse167128.R` uses `drop = FALSE` for model-matrix construction, fits only conditions with at least two qualified treatment replicates, and gates contrasts on the same minimum. Singleton treatment identifiers are intersected with normalized model columns before replicate summaries. A singleton therefore yields no fitted contrast and no invalid matrix indexing. Seven single-replicate conditions remain unevaluable.

## Interpretation and decision

More optimization and a weaker overprediction penalty are consistent with reducing conservative residual estimates. This bundled ablation cannot attribute the change to one factor or distinguish undertraining from limited information in the oracle targets.

The seven-condition validation set comes from one non-cEDS donor-derived line. The selected variants and seeds do not establish superiority or generalization. No test outcomes were used. No drug ranking, disease inference, or treatment conclusion follows.

Do not continue neural hyperparameter tuning or advance an end-to-end benchmark without a fresh compatible held-out dataset. The independent fibroblast datasets reviewed under #83 do not currently provide cEDS samples or donor-held-out confirmation. Feature scaling remains untested. The independent critical reviewer found the corrected comparisons and interpretation appropriate. The reviewer did not rerun safe loading because its environment lacked the pinned dependencies; the primary analysis environment safely reloaded all checkpoints.

No DESeq2 contrast, CellGemma inference, cloud job, laboratory experiment, purchase, or patient-facing action occurred.
