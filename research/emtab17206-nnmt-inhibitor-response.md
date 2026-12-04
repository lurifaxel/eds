# NNMT inhibitor response in healthy dermal fibroblasts

Bounded analysis for [issue #102](https://github.com/lurifaxel/eds/issues/102). This is a provisional, non-cEDS RNA analysis.

## Question and sample selection

Does NNMT inhibitor NCGC00685960 change COL5A1 or COL5A2 RNA in healthy primary dermal fibroblasts? The inhibitor/control comparison uses four source-matched healthy pairs from E-MTAB-17206.

The official [BioStudies record](https://www.ebi.ac.uk/biostudies/arrayexpress/studies/E-MTAB-17206) supplied the count matrix and SDRF. Their SHA-256 values match the #98 audit. Both collagen genes are directly measured features.

The selected assay names end in `_HC`. Their source identifiers are DF10, DF19, DF1, and DF20. Each source has one `Ctrl` and one `WuXi` assay. The SDRF's individual labels are rep1 through rep4, but those labels alone do not identify donors. The source-name pairing defines this analysis's matched units. Disease fields are blank for these samples. Healthy classification relies on `_HC` labels and the published study description.

We excluded three SSc inhibitor pairs and all siRNA libraries. The article reports four healthy and two SSc inhibitor donors, while the archive lists three SSc pairs. This unresolved SSc discrepancy does not affect the selected healthy subset.

The protocol describes 5,000 nM NCGC00685960 for 72 hours [S257, S259]. The inhibitor samples are not annotated as TGF-β stimulated. This comparison therefore tests a pharmacologic perturbation in a separate context from #100 and #101.

## Prespecified analysis

The R script uses R 4.2.2, Bioconductor 3.16, and DESeq2 1.38.3. It filters genes at raw count ≥10 in at least two selected samples. One donor-blocked negative-binomial Wald contrast estimates inhibitor versus control.

Confidence intervals use estimate ±1.96 standard errors. Adjusted p-values cover all retained genes and the two prespecified targets. Donor-level normalized-count ratios are descriptive. No other contrast was calculated.

The script verifies source hashes, four complete pairs, direct target IDs, design rank, and software versions. It atomically caches the fitted model and contrast. Input data and caches remain ignored. Result tables and relative cache paths are committed.

Run from the repository root after downloading both files from BioStudies into `data/arrayexpress/E-MTAB-17206/`:

```sh
R_LIBS_USER=/path/to/r-library Rscript scripts/analyze_emtab17206_nnmt_inhibitor.R
```

## Results

Both estimated RNA effects were negative. All four donor-specific normalized-count ratios were below one for both genes.

| Target | Log2 fold change | Wald 95% CI | Wald p-value | BH, all retained genes | BH, two targets |
|---|---:|---:|---:|---:|---:|
| COL5A1 | -0.212 | -0.356 to -0.068 | 0.00396 | 0.339 | 0.00793 |
| COL5A2 | -0.120 | -0.240 to -0.0003 | 0.0494 | 1.000 | 0.0494 |

The COL5A1 effect did not survive genome-wide correction. COL5A2's estimate was small and borderline after correction across the two targets. Neither gene passed genome-wide correction. These are exploratory target-level estimates from four donors.

## Interpretation and limitations

This analysis adds a small-molecule inhibitor result to the countervailing NNMT RNA evidence. Its direction is concordant with the TGF-β siRNA response, but the cohorts, assay, stimulus, and perturbation differ. It does not establish a shared mechanism or replicate the #100/#101 contrasts.

The RNA changes do not establish protein abundance, heterotrimer assembly, matrix deposition, tissue mechanics, or cEDS benefit. The four healthy donors do not represent COL5A1 haploinsufficiency or dominant-negative cEDS. Dose-response, target engagement, viability, and functional endpoints were not analyzed here.

The source-pair mapping is reproducible from archived source identifiers, but public disease fields are blank. A qualified human reviewer should confirm whether `_HC` and the four source IDs represent the intended healthy donor units before translational use.

Independent critical review confirmed the sample mapping, model, adjustments, and reported values. It found no material error. No treatment ranking or track priority changed.

## Reproducibility artifacts

- [Analysis script](../scripts/analyze_emtab17206_nnmt_inhibitor.R)
- [Sample mapping](emtab17206-results/sample-mapping.csv)
- [Target results](emtab17206-results/target-results.csv)
- [Paired donor effects](emtab17206-results/paired-donor-effects.csv)
- [Normalized target counts](emtab17206-results/normalized-target-counts.csv)
- [Library QC](emtab17206-results/library-qc.csv)
- [Run information](emtab17206-results/run-info.txt)

No clinical claim, drug recommendation, laboratory experiment, or treatment ranking follows from this analysis.
