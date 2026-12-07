# Issue #146: GESTALT collagen V age analysis

**State:** Analysis complete; awaiting independent review. This is a healthy-donor calibration study, not a cEDS or treatment study.

## Conclusion

Published RNA models and a reproducible donor-level protein refit show small age associations for COL5A1 and COL5A2 in GESTALT fibroblasts. Under the prespecified 20% per 20-year threshold, all four 95% target intervals remain inside the material-effect region. The evidence therefore argues against age being a major driver of these two measurements in this healthy cohort.

The result does not establish absence of smaller age effects. It does not generalize to COL5A1 haploinsufficiency, dominant-negative variants, intact skin, secreted collagen, matrix deposition, fibril assembly, or tissue function. RNA and intracellular protein abundance are not functional collagen V.

## Cohort, metadata, and prior analyses

GSE226189 contains 82 cultured primary skin fibroblast samples from healthy GESTALT donors aged 22–89. The original study used inner-axilla biopsies and expanded cells; RNA was collected within four passages. GEO sample titles expose age, sex, donor code, and GR labels. The series matrix does not define GR labels as technical batches or provide a collection-batch crosswalk. The study paper reports sex and batch adjustment in its RNA model. [GEO GSE226189](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE226189), [RNA study](https://doi.org/10.1111/acel.13915).

The 2022 proteome study assayed lysates from the same 82 donors. Its supplement links each proteome row to a GT donor code, age, sex, race code, and BMI. All 82 donor IDs and ages matched the RNA records; sex codes agreed with GEO labels. This confirms paired data layers, not independent replication. [Proteome study](https://doi.org/10.1111/acel.13609), [ProteomeXchange PXD029785](https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD029785).

Neither source reports cEDS genotypes or mutation classifications. These samples represent healthy aging, not COL5A1 haploinsufficiency or dominant-negative cEDS.

The RNA paper already reports a full DESeq2 linear age model for 16,455 coding transcripts, including coefficients and standard errors. Its coefficient scale is log2 fold-change per year, adjusted for sex and collection batch. The table includes direct Ensembl mappings for both collagen V genes and the fixed comparator panel. I derived Wald intervals from the published coefficient and standard error. I did not refit RNA because the public matrix lacks the paper's batch crosswalk.

The 2022 proteome paper reports adjusted age betas for 9,341 proteins. Its supplement also contains donor-level log2-normalized TMT abundance, supporting a reproducible target-panel refit and confidence intervals. The 2026 reanalysis uses the same paired cohort and focuses on autophagy–lysosome biology. It does not report COL5A1 or COL5A2 in the main article; its supplement endpoint returned HTTP 403. It is not independent replication. [2026 reanalysis](https://doi.org/10.3390/ijms27156808), [supplement link](https://www.mdpi.com/article/10.3390/ijms27156808/s1).

## Frozen analysis and provenance

Before target inspection, the pushed plan fixed age as continuous and donor as the unit. It also fixed the comparator panel: COL1A1, COL1A2, COL3A1, COL11A1, and COL11A2. The provisional material threshold is an abundance ratio of at least 1.20 or at most 0.80 over 20 years. It is a decision threshold, not an established biological boundary. [Analysis plan](issue-146-analysis-plan.md).

The RNA report gives published coefficients, standard errors, nominal P values, and Benjamini–Hochberg adjusted P values. Per-decade and 20-year ratios use `2^(years × beta)`. RNA 95% intervals use the DESeq2 Wald approximation `beta ± 1.96 × SE`.

The protein refit uses log2-normalized abundance with continuous age, sex as a factor, race codes as a factor, and BMI. Missing values are excluded per protein. Pointwise 95% intervals use the model's t distribution. I also fit the numeric-code version as a reproduction check because the paper does not explain covariate coding. That model reproduces all six published protein age betas within 2.0 × 10⁻¹⁰. Factor coding is used for reported estimates because race categories are nominal.

The RNA model's batch-adjusted effects cannot be independently refit from GEO metadata. The protein values are normalized intracellular TMT abundance; they are not secretion, assembly, deposition, fibril, or functional measurements.

Public supplement workbooks were retrieved from Europe PMC. Both source articles report open access under CC BY 4.0; the articles identify the works as U.S. Government work in the USA. The GEO sample matrix was used only as local metadata; NCBI notes submitter rights may apply. No raw reads or raw mass-spectrometry files were downloaded. Source files and donor-level derived values remain local under the ignored `data/issue-146-gestalt/` directory. [NCBI GEO data-use notice](https://www.ncbi.nlm.nih.gov/geo/info/disclaimer.html).

The input manifest records local file hashes and sizes at [research/outputs/issue-146/input_manifest.tsv](outputs/issue-146/input_manifest.tsv). These hashes support local reproducibility; they are not publisher-supplied checksums.

## Results

### RNA age models

Ratios compare predicted abundance over the stated age interval. CIs are pointwise 95% Wald intervals for the 20-year ratio.

| Gene | Age beta, log2/year | Ratio per 10 years | Ratio per 20 years (95% CI) | Nominal P | Global BH q |
|---|---:|---:|---:|---:|---:|
| COL5A1 | −0.001799 | 0.988 | 0.975 (0.871–1.092) | 0.664 | 0.925 |
| COL5A2 | 0.001481 | 1.010 | 1.021 (0.927–1.124) | 0.676 | 0.927 |
| COL1A1 | 0.002562 | 1.018 | 1.036 (0.911–1.178) | 0.587 | 0.901 |
| COL1A2 | 0.001174 | 1.008 | 1.016 (0.929–1.112) | 0.722 | 0.941 |
| COL3A1 | 0.000499 | 1.003 | 1.007 (0.895–1.133) | 0.909 | 0.982 |
| COL11A1 | 0.038052 | 1.302 | 1.695 (1.233–2.328) | 0.001 | 0.292 |
| COL11A2 | −0.000379 | 0.997 | 0.995 (0.817–1.211) | 0.958 | 0.993 |

COL11A1 is a comparator, not a collagen V target. Its nominal RNA association does not survive global adjustment and has no corresponding protein association in this cohort.

### Protein age models

The primary estimand is the published age coefficient. The refit uses categorical sex and race codes, plus BMI. Its intervals are sensitivity estimates. Published q values cover the full protein screen. COL11A2 was not quantified as a protein group.

| Gene | Protein group | Donors / missing | Published beta, log2/year | Factor-coded refit beta | Refit 20-year ratio (95% CI) | Refit P | Published global BH q |
|---|---|---:|---:|---:|---:|---:|---:|
| COL5A1 | P20908 | 82 / 0 | 0.000773 | 0.000781 | 1.011 (0.988–1.035) | 0.358 | 0.617 |
| COL5A2 | P05997 | 82 / 0 | −0.000144 | −0.000237 | 0.997 (0.980–1.014) | 0.697 | 0.921 |
| COL1A1 | P02452 | 82 / 0 | −0.000318 | −0.000391 | 0.995 (0.973–1.016) | 0.617 | 0.847 |
| COL1A2 | P08123 | 82 / 0 | −0.000362 | −0.000422 | 0.994 (0.979–1.009) | 0.440 | 0.733 |
| COL3A1 | P02461 | 82 / 0 | 0.001784 | 0.001310 | 1.018 (0.984–1.054) | 0.293 | 0.407 |
| COL11A1 | P12107 | 63 / 19 | 0.004060 | 0.002712 | 1.038 (0.915–1.179) | 0.555 | 0.634 |

Both collagen V chains have one directly annotated UniProt protein group. They have complete values across all 82 donors. The missingness policy did not replace absent protein values with zero.

The numeric-code refit reproduces the published protein age betas. The factor-coded refit changes COL5A1 from 0.000773 to 0.000781, and COL5A2 from −0.000144 to −0.000237. Both estimates remain far below the provisional material threshold. The publication does not describe its coding choice.

### Diagnostics

For factor-coded protein models, COL5A1 residuals departed from Shapiro–Wilk normality (P=0.004); COL5A2 did not (P=0.062). Maximum absolute standardized residuals were 3.96 and 3.26. Maximum Cook's distances were 0.075 and 0.105, respectively. Leave-one-donor-out slopes remained positive for COL5A1 and negative for COL5A2. Their resulting 20-year ratios stayed between 1.006–1.014 and 0.993–0.999, respectively.

The COL5A1 residual warning makes its conventional t interval less secure. Its estimated change remains small under every leave-one-donor-out fit. No RNA residual diagnostics could be reproduced from the published summary table.

## Interpretation and next steps

The data support using healthy GESTALT fibroblasts as a low-variation baseline for collagen V age calibration. Within the prespecified threshold, neither target shows evidence of a material age-associated change in RNA or intracellular protein abundance. The confidence intervals do not establish that age has no smaller effect.

No treatment ranking, candidate hypothesis, or assay threshold changes. This result does not unblock issues #3, #36, or #38. No separate issue is warranted because the bounded analysis found no decision-changing age effect or unresolved computational dependency. Reassess if genotype-confirmed cEDS datasets show a different age pattern, or if functional collagen V endpoints become available.

## Reproduction

Python 3 standard library parsed the public spreadsheets. R 4.2.2 `stats` performed the protein models. No third-party package is required by these scripts.

```bash
mkdir -p data/issue-146-gestalt
curl -L 'https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9124301/supplementaryFiles' -o /tmp/gestalt-proteome.zip
unzip -p /tmp/gestalt-proteome.zip ACEL-21-e13609-s002.xlsx > data/issue-146-gestalt/ACEL-21-e13609-s002.xlsx
curl -L 'https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10652340/supplementaryFiles' -o /tmp/gestalt-rna.zip
unzip -p /tmp/gestalt-rna.zip ACEL-22-e13915-s004.xlsx > data/issue-146-gestalt/ACEL-22-e13915-s004.xlsx
curl -L 'https://ftp.ncbi.nlm.nih.gov/geo/series/GSE226nnn/GSE226189/matrix/GSE226189_series_matrix.txt.gz' -o data/issue-146-gestalt/GSE226189_series_matrix.txt.gz
python3 scripts/extract_issue146_gestalt.py
Rscript scripts/analyze_issue146_gestalt.R
python3 -m unittest tests/test_issue146_gestalt.py
```

The extractor verifies 82 unique GEO donors, exact RNA/protein donor matching, age agreement, sex-code agreement, direct target mappings, and panel coverage. The R script verifies 82 unique donors and reproduces published protein age betas. The local derived tables remain in the ignored data directory.

## Independent review

A separate AI reviewer reran extraction and protein models from the local ignored data. It verified 82 paired donors, mappings, ratios, intervals, missingness, diagnostics, and privacy handling. The reviewer found no material analytical or scientific error. The report now distinguishes published coefficients from factor-coded refit intervals. Qualified human specialist review remains separate and pending.
