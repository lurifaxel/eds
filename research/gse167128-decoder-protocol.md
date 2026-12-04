# GSE167128 assay-matched decoder protocol

Status: intervention split, preprocessing and oracle decoder complete; statistical token adapter implemented under issue #86. No end-to-end treatment predictions have been evaluated.

## Question and limits

Can measured treatment-response rankings help a lightweight decoder reconstruct bulk dermal fibroblast expression responses? This is an oracle reconstruction test. It does not test whether CellGemma predicts unknown treatment responses and cannot nominate treatments.

## Locked intervention split

The split is recorded in `gse167128-results/gse167128_decoder_split.csv`. It uses seed `20261204`, groups all qualifying replicate wells by run and condition, and stratifies conditions within each treatment run. Eligible groups require at least two wells passing the pre-existing `totalCounts > 700,000` gate. DMSO controls, other cell types, and singleton conditions are excluded.

The script rejects compound identifiers shared between intervention groups. All wells from a condition remain in one partition. The resulting 55 groups and 156 treatment wells are split into 37 train, 7 validation, and 11 test conditions. Run counts are 18, 16, and 21 conditions; training uses 12, 11, and 14, validation 2, 2, and 3, and test 4, 3, and 4, respectively. Test groups remain in the same runs represented in training, so this split estimates within-run intervention generalization, not transport to a new run, donor, or cell model.

Each row contains the SHA-256 of the source sample manifest. Regenerate with:

```sh
python3 scripts/make_gse167128_decoder_split.py \
  research/gse167128-results/gse167128_sample_manifest.csv \
  research/gse167128-results/gse167128_decoder_split.csv
```

Do not change the seed, membership, or grouping after viewing response outcomes. Any methodological change requires a documented decision and a new untouched test set.

## Analysis constraints before fitting

- Reuse the prespecified #73 sample gate and same-run DMSO controls.
- Build targets from raw integer counts normalized to library size and transformed with natural log1p. Do not substitute DESeq2 log2 fold changes.
- Compute any mean-shift baseline using training conditions only. Keep validation and test outcomes out of scaling, ranking thresholds, feature selection, fitting, and tuning.
- Use only directly observed protein-coding genes with a documented symbol mapping. Verify direct COL5A1 and COL5A2 inclusion before fitting.
- Reconstruct CellGemma decoder and token details from the official inference guide and technical report. Label any assay-specific adaptation as such.
- Compare the training-only mean-shift, rank-to-effect and regularized baselines with a capacity-limited decoder. Evaluate COL5A1/2, preselected ECM/stress genes and transcriptome-wide reconstruction on locked validation/test conditions.
- Save parameters, preprocessing state, predictions, metrics, environment, input hashes, resource use, and model artifact checksums so failures do not require refitting completed stages.

## Verified decoder recipe and assay adaptation

The official CellGemma [model card](https://gemma.ai/models/cellgemma/model-card/) and [technical report](https://storage.googleapis.com/deepmind-media/gemma/cellgemma-report.pdf) describe protein-coding count profiles scaled to a dataset-specific median library depth, then transformed with natural `log1p`. The report lists each training dataset's target depth, but not a bulk RNAtag-seq equivalent. The preprocessing code therefore estimates a new target depth as the median selected protein-coding library size across training treatment wells and qualified DMSO controls from the represented runs. Held-out treated wells do not affect that depth.

The decoder input has 12 features: direction, within-direction rank, total up/down genes, and an eight-way task-type one-hot vector. It concatenates baseline expression, applies batch normalization, three 32-unit ReLU layers, a linear output, and a non-negative exponential bound. The report specifies asymmetric MSE weight `alpha=50` for predicted residuals whose magnitude exceeds the target, Adam at `1e-3`, batch size 4096, and one training epoch. For the global-mean residual task, the public reconstruction example uses the eighth one-hot index.

The report describes direction as `+1/-1` and rank as starting at one. The executable model-card reconstruction example instead encodes up/down as `1/0` and ranks from zero. The public example is the primary compatibility reference for this assay decoder. This discrepancy must be retained in interpretation and checked before any end-to-end conclusion.

Before opening test metrics, the operational advancement rule is: consider the separate end-to-end benchmark only if the oracle ExpressionDecoder improves both mean per-condition response Pearson and response RMSE over the mean-shift baseline on the locked test conditions, with the same direction of change on validation. Otherwise stop the CellGemma branch as a bounded no-advance result. This rule is a project decision, not a significance threshold; only 11 held-out conditions are available, so uncertainty must be reported and no generalization claim follows.

For oracle targets, use the existing 55 cached DESeq2 primary contrasts. Export genes with the analysis's transcriptome-wide `padj < 0.05`; do not rerun or alter those contrasts. This is an assay-specific bulk adaptation to CellGemma's ranked-DEG targets. Rank mapped genes by absolute residual from the training-only global mean-shift baseline. The residual sign determines the up/down list. Genes outside that q-value set receive zero decoder residual during reconstruction. This does not imply that excluded genes lack biological response.

The implemented representation uses 20,452 annotation-resolved protein-coding symbols across 55 conditions. The target depth is 977,706.5 counts. It contains 25,897 mapped oracle token instances across 46 conditions; nine conditions have no cached q<0.05 genes. The compressed matrices and provenance sidecar are `gse167128-results/gse167128_decoder_preprocessing.npz` and `.json`.

## Decoder result and advancement decision

The model trained once on 19,581 oracle instances from 37 conditions. The saved checkpoint was reused for evaluation. The evaluation run took 1.14 seconds and peaked at 368 MB RSS. Artifacts, input hashes, model weights, predictions, per-condition metrics, and checksums are saved under `gse167128-results/decoder/`.

Independent critical review recomputed the test Pearson and RMSE from saved predictions and found no material error in the reported metrics, split handling, or leakage controls. The review did not refit models or run CellGemma inference. The R cache key includes the analysis script hash, input hashes, and DESeq2 version. Reruns reuse cached fits when all remain unchanged; editing the script can invalidate the cache and repeat contrasts. Preserve the existing cache directory when changing analysis code.

On 11 locked test conditions, the expression decoder had mean per-condition response Pearson 0.2001 and RMSE 0.3277. Mean shift scored 0.1972 and 0.3281. Paired bootstrap intervals show the decoder's small improvements: Pearson +0.0029 (95% interval 0.0009 to 0.0052) and RMSE reduction 0.00032 (0.00008 to 0.00063). Validation changes had the same direction but were similarly small.

The train-only rank-to-effect and ridge baselines performed materially better on test: Pearson 0.2955 and 0.2818, RMSE 0.3133 and 0.3146. Their preselected ECM/stress-panel RMSEs were 0.3008 and 0.2956, versus 0.3833 for the decoder. The decoder therefore does not justify the #82 end-to-end CellGemma benchmark under that issue's meaningful-improvement criterion. The prespecified comparison with mean shift technically passed narrowly; this does not override the stronger simpler baselines or establish practical value. Treat this as a bounded no-advance result pending independent review.

This is an oracle reconstruction using measured-response rankings, not an end-to-end prediction test. Its test conditions come from the same donor-derived GM00942 line and represented runs. It cannot establish cEDS relevance, treatment efficacy, or generalization to new donors, runs, cell types, or assays. Qualified human review remains necessary before treating the finding as validated science.

## Gene mapping and feature coverage

The count matrix has 63,677 Ensembl identifiers. `scripts/fetch_ensembl_grch37_mapping.py` retrieves mappings from the official [Ensembl GRCh37 REST lookup](https://grch37.rest.ensembl.org/documentation/info/lookup_post), in documented batches of at most 1,000 identifiers. The pinned Ensembl data release is 116 and REST API release is 15.12. The archived GRCh37 service represents hg19 and remains available through the Ensembl stable archive. Source and output SHA-256 values, release, retrieval time, and licensing note are recorded in `gse167128-results/ensembl-grch37-release116.csv.gz.manifest.json`. Ensembl states project-generated data are available without restriction; third-party constraints can still apply.

All 63,677 IDs resolve. Of these, 22,810 rows are protein-coding and map to 20,539 distinct symbols. Duplicate symbols occur because several Ensembl rows share one label. The mapping resolver keeps a single protein-coding row when its symbol is unique. For duplicate labels, it keeps the sole row on a primary chromosome and excludes alternate-contig rows. It excludes 87 symbols with no unique primary-chromosome row, including groups with multiple primary rows. This annotation-only rule avoids selecting mappings from expression outcomes. The resolver is tested.

The pinned CellGemma snapshot's Tahoe control profile lists 19,720 genes. After symbol mapping and ambiguity exclusion, 17,403 overlap that profile, including directly measured COL5A1 and COL5A2. This is coverage against a dataset control profile, not a claim that Tahoe defines the model's complete vocabulary. The Tahoe controls file is external to this repository; its SHA-256 is `3b8508d709bff931693c7b917a8bee043f42a37cd3e4fe1d0d99ded6516dd935`, from model snapshot `6212145e0131d3744171739ea5232afc6aaa7c76`.

The source study does not report the Ensembl annotation release used to create its count matrix. Release 116 is a reproducible mapping reference, but not verified as the original annotation release. A post hoc mapping QC found 23 ambiguous labels with nonzero counts in more than one Ensembl row among the 284 submitted GM00942 wells. The annotation rule excludes all ambiguous labels regardless of expression; no candidate selection or model fitting used these counts. Report the exclusion and old-annotation uncertainty.

Do not treat missing genes as measured zero. Report effective sample size as 55 intervention conditions from one non-cEDS donor-derived line, not 156 independent biological replicates.

## Statistical decoder adapter: issue #86

The official CellGemma inference guide, model card, pinned tokenizer and recorded #79 output support parsing generated `+GENE` and `-GENE` tokens into ordered direction-specific lists. Unknown symbols are filtered before ranks and counts. The adapter implements zero-based ranks, up/down counts and the global-mean task encoding. This follows the executable public example; the technical report's sign and rank conventions differ.

`scripts/statistical_gse167128_decoder.py` contains the shared rank-to-effect and ridge implementations used by the oracle analysis and reusable inference adapter. `scripts/fit_gse167128_statistical_decoders.py` fits from the existing preprocessing NPZ and reuses a checksum-matched artifact. The fit uses 19,581 token instances from 31 of 37 locked training conditions. Six training conditions had no oracle tokens; they remain in the locked split and do not contribute fitting instances. No validation or test response enters fitting. The fitted artifact and JSON provenance sidecar are under `gse167128-results/decoder/`.

Inference requires only a generated token string, a control profile in the saved gene order, and the fitted artifact. Callers must explicitly state whether generation was truncated; omission is an error. It computes the training-derived mean-shift baseline and gene residuals. Unknown symbols, duplicates, malformed signed tokens, empty outputs, truncation, nonnegative expression bounds, and sign agreement are reported. Duplicate genes are preserved in feature construction, and later duplicate assignments overwrite earlier vector assignments, matching NumPy indexed assignment. In a truncated response, an absent COL5A1 or COL5A2 token is marked unknown due to truncation. For a completed response, an absent token remains baseline-only. Neither status means no biological response.

Tests verify shared numerical methods against the original ridge calculation, token ordering and ranks, the recorded #79 token output, train-only fitting, provenance-aware artifact reuse, explicit truncation labels and nonnegative expression. The artifact records code, input, mapping and preprocessing hashes. No model was loaded or inference generated for this task. The adapter is calibrated on an oracle representation where ranks come from measured treatment responses. It is not demonstrated to produce accurate response magnitudes from CellGemma-generated rankings. The 11 previously inspected test conditions remain exploratory and were not reevaluated.

An independent AI reviewer checked token compatibility against the official inference guide and model card, train-only fitting, reconstruction, edge cases, artifact provenance, and test coverage. The review identified that omitted truncation status could mislabel missing targets and requested a numerical ridge regression test. Both were fixed; the API now requires explicit truncation status. A follow-up review found no material remaining scientific or statistical issue. The reviewer did not run CellGemma inference or refit models, and is not a qualified human specialist.

Actual generated-token benchmarking under #82 remains separate, exploratory and contingent on a prespecified pilot protocol. Independent donor confirmation remains unavailable through #83. No candidate ranking or treatment claim follows from this work.
