# GSE45564: exploratory miR-29a perturbation assessment

Checked 2026-12-02. This analysis was performed after inspecting the target rows. It is exploratory and does not establish a treatment or functional collagen rescue.

## Design and provenance

[GSE45564](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE45564) profiles human dermal fibroblasts on the [GPL6244](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL6244) Affymetrix Human Gene 1.0 ST array. Control-inhibitor samples are GSM1109793–95. miR-29a-inhibitor samples are GSM1109796–98. GEO labels them biological replicates but does not establish independent donors or pairing.

The source paper describes the anti-miR-29a reagent as also reducing miR-29b and miR-29c. Its results cannot be attributed selectively to miR-29a. The individual GEO protocols describe 90 nM inhibitor exposure for 15 hours, followed by 48 hours in fresh medium. The [associated paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC3767426/) describes the microarray as 48 hours of treatment. Its general cell methods also describe 15 hours of exposure and 48 hours in fresh medium. Confirm the array-specific timing before replication.

The GEO [sample table](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM1109793&targ=self&form=text&view=full) identifies values as log2 GC-RMA signals. The current GEO annotation maps transcript clusters 8159142 and 8057620 to COL5A1 and COL5A2, respectively. These are hybridization measurements, with possible probe and cross-hybridization limitations.

## Observed values

| Gene | Control log2 signals | Inhibitor log2 signals | Difference in means | Ratio of geometric means |
| --- | --- | --- | ---: | ---: |
| COL5A1 | 9.3170, 9.3851, 9.3459 | 9.5999, 9.5013, 9.4715 | 0.175 | 1.129 |
| COL5A2 | 9.9718, 10.1318, 9.9908 | 10.6962, 10.7543, 10.7469 | 0.701 | 1.626 |

Within-group sample standard deviations are 0.034 and 0.067 log2 units for COL5A1 controls and inhibitor samples, respectively. For COL5A2 they are 0.087 and 0.032. These describe the six arrays, not uncertainty across independent donors. The small group sizes and unknown donor relationships prevent reliable generalization. Omitting one array per group gives log2 difference ranges of 0.121–0.219 for COL5A1 and 0.660–0.769 for COL5A2. These nine leave-one-out combinations are a sensitivity check, not a confidence interval.

## Exploratory context panel

The [context plan](gse45564-analysis-plan.md) was recorded after the two target rows were inspected. The additional panel was selected before its rows were inspected. Ratios compare geometric means of processed signals, not measured protein or donor-level effects.

| Transcript cluster | Inhibitor/control ratio |
| --- | ---: |
| COL1A1 8016646 | 1.311 |
| COL1A2 8134263 | 1.174 |
| COL3A1 8046922 | 1.488 |
| ACTA2 7934906 | 0.735 |
| FN1 8058765 | 0.954 |
| CTGF 8129562 | 0.957 |
| TET1 7927876 | 1.599 |
| TET2 8096669 | 1.439 |
| TET2 8096675 | 1.739 |
| TET3 8042811 | 1.567 |

COL1A2 cluster 7930777 also maps to PNLIP and was excluded by the annotation rule. TET2 clusters are separate measurements, not independent donors. The results show mixed marker directions. They do not establish fibrosis or its absence. The [full results](gse45564-results.json) retain each array value and group standard deviation.

Unknown donor independence, pairing, and allocation prevent defensible p-values and false-discovery control. No formal null or treatment effect has been established. A donor-resolved experiment is required for inferential analysis.

All six original CEL headers record a scan date of 2011-05-27. The [header audit](gse45564-scan-dates.csv) includes exact times and header hashes. Same-day scanning does not exclude other batch or donor confounding. Scan times do not establish preparation dates. Raw CEL files were not reprocessed, and array-level expression quality metrics were not assessed.

The paper focuses on TET and TDG regulation. Neither collagen gene was found in its main text, figures, or tables. Its supplementary PDF was not inspected. Increased RNA signal does not show chain synthesis, trimer assembly, secretion, deposition, or improved matrix function. These cells are not established as COL5A1-haploinsufficient cEDS cells.

## Reproduction

Download the [series matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE45nnn/GSE45564/matrix/GSE45564_series_matrix.txt.gz) and [GPL6244 annotation](https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPL6nnn/GPL6244/annot/GPL6244.annot.gz). The compressed files used here have SHA-256 values:

- Matrix: `3420bbe818e5aad5aee0395db3b04b39051b692af1433d6dfc42973645ec3c79`
- Annotation: `99ee70f87e02c75ff1c8dc57b6c40c0482c7ef2760e004301315ac34344ac6dc`

Run `python3 scripts/inspect_gse45564.py MATRIX.gz ANNOTATION.gz`. The script checks sample IDs and annotations and reports individual signals, means, standard deviations, and ratios. It does not perform significance testing. The recorded run used Python 3.14.5. The results JSON SHA-256 is `6522686abf464ea14e170495867f721279923340f10a251496267679df02bd06`.

To reproduce the CEL header audit, save the [GEO sample records](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE45564&targ=gsm&form=text&view=full) as a SOFT file. Run `python3 scripts/geo_cel_scan_dates.py SAMPLES.soft`. Header hashes cover only the first 32,768 decompressed bytes, not complete CEL files. GEO hosts the original CEL files; they are not redistributed here. [NCBI policy](https://www.ncbi.nlm.nih.gov/home/about/policies/) places no NCBI restrictions on molecular data use. Submitters may assert rights; verify those before redistribution.

## Next decision

Treat these signals as hypotheses, not a prespecified test. A candidate alternative is [GSE42613](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE42613). Its [source study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3924601/) reports three dermal fibroblast isolates and one technical duplicate. It tests a miR-29b mimic, the opposite perturbation, and needs independent probe and sample verification. No donor-resolved same-direction inhibitor dataset was established in this bounded investigation. Before an independent experiment, prespecify donor-resolved controls, target engagement, meaningful effects, and uncertainty. Measure both collagen V chains, assembled secreted material, matrix deposition, and relevant function. Include broader extracellular matrix and fibrosis markers. Verify genotype, culture conditions, and probe specificity before interpreting replication.

The first context-panel run failed on the annotation end marker. The parser was corrected and a regression test added. The successful run and all 15 tests are recorded above.

## Independent review

The configured scientific reviewer independently checked GEO sample records, platform mappings, file hashes, calculations, sensitivity ranges, and the alternative dataset. It identified the family-specificity and alternative-dataset omissions; both were corrected. The reviewer did not inspect complete CEL files, the supplementary PDF, or array-level quality metrics. This targeted AI review is not specialist assessment.
