# GSE45564: exploratory miR-29a perturbation assessment

Checked 2026-12-02. This analysis was performed after inspecting the target rows. It is exploratory and does not establish a treatment or functional collagen rescue.

## Design and provenance

[GSE45564](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE45564) profiles human dermal fibroblasts on the [GPL6244](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL6244) Affymetrix Human Gene 1.0 ST array. Control-inhibitor samples are GSM1109793–95. miR-29a-inhibitor samples are GSM1109796–98. GEO labels them biological replicates but does not establish independent donors or pairing.

The individual GEO protocols describe 90 nM inhibitor exposure for 15 hours, followed by 48 hours in fresh medium. The [associated paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC3767426/) describes the microarray as 48 hours of treatment. Its general cell methods also describe 15 hours of exposure and 48 hours in fresh medium. Confirm the array-specific timing before replication.

The GEO [sample table](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM1109793&targ=self&form=text&view=full) identifies values as log2 GC-RMA signals. The current GEO annotation maps transcript clusters 8159142 and 8057620 to COL5A1 and COL5A2, respectively. These are hybridization measurements, with possible probe and cross-hybridization limitations.

## Observed values

| Gene | Control log2 signals | Inhibitor log2 signals | Difference in means | Ratio of geometric means |
| --- | --- | --- | ---: | ---: |
| COL5A1 | 9.3170, 9.3851, 9.3459 | 9.5999, 9.5013, 9.4715 | 0.175 | 1.129 |
| COL5A2 | 9.9718, 10.1318, 9.9908 | 10.6962, 10.7543, 10.7469 | 0.701 | 1.626 |

Within-group sample standard deviations are 0.034 and 0.067 log2 units for COL5A1 controls and inhibitor samples, respectively. For COL5A2 they are 0.087 and 0.032. These describe the six arrays, not uncertainty across independent donors. The small group sizes and unknown donor relationships prevent reliable generalization.

All six original CEL headers record a scan date of 2011-05-27. The [header audit](gse45564-scan-dates.csv) includes exact times and header hashes. Same-day scanning does not exclude other batch or donor confounding. Scan times do not establish preparation dates.

The paper focuses on TET and TDG regulation. Neither collagen gene was found in its main text, figures, or tables. Its supplementary PDF was not inspected. Increased RNA signal does not show chain synthesis, trimer assembly, secretion, deposition, or improved matrix function. These cells are not established as COL5A1-haploinsufficient cEDS cells.

## Reproduction

Download the [series matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE45nnn/GSE45564/matrix/GSE45564_series_matrix.txt.gz) and [GPL6244 annotation](https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPL6nnn/GPL6244/annot/GPL6244.annot.gz). The compressed files used here have SHA-256 values:

- Matrix: `3420bbe818e5aad5aee0395db3b04b39051b692af1433d6dfc42973645ec3c79`
- Annotation: `99ee70f87e02c75ff1c8dc57b6c40c0482c7ef2760e004301315ac34344ac6dc`

Run `python3 scripts/inspect_gse45564.py MATRIX.gz ANNOTATION.gz`. The script checks sample IDs and target annotations and reports individual signals, means, standard deviations, and ratios. It does not perform significance testing.

To reproduce the CEL header audit, save the [GEO sample records](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE45564&targ=gsm&form=text&view=full) as a SOFT file. Run `python3 scripts/geo_cel_scan_dates.py SAMPLES.soft`. Header hashes cover only the first 32,768 decompressed bytes, not complete CEL files. GEO hosts the original CEL files; they are not redistributed here.

## Next decision

Treat these signals as hypotheses, not a prespecified test. Before an independent experiment, prespecify donor-resolved controls, target engagement, meaningful effects, and uncertainty. Measure both collagen V chains, assembled secreted material, matrix deposition, and relevant function. Include broader extracellular matrix and fibrosis markers. Verify genotype, culture conditions, and probe specificity before interpreting replication.
