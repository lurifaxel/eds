# E-MTAB-15932 donor-paired NNMT knockdown analysis

Bounded analysis for [issue #100](https://github.com/lurifaxel/eds/issues/100). This is a target-level reanalysis of an existing non-cEDS RNA-seq dataset. It is not a treatment or efficacy study.

## Question and prespecified contrast

Among TGF-β-treated primary human dermal fibroblasts, does NNMT knockdown change COL5A1 or COL5A2 RNA versus siControl? The primary comparison is donor-paired siNNMT versus siControl across the four matched donors. COL5A1 and COL5A2 were specified as the two target genes before fitting.

The source is E-MTAB-15932, linked to the Tosevska et al. 2026 study [S256, S259]. The official BioStudies record lists a processed raw-count matrix and SDRF. The files were downloaded from the record's public file store. Their SHA-256 values match those recorded by the prior audit:

- siNNMT_TGF_rawCounts.tsv: 34e271f0d9a5bb7ce8d698f2d4183a0f1677da7d8ef4c520e5f6d8733fc81c2e
- E-MTAB-15932.sdrf.txt: c2af6455ba348cb1983cf7ea25e931a5d614781bc5f89b787a5bddbec61c78db

The count matrix directly measures stable Ensembl features ENSG00000130635 (COL5A1) and ENSG00000204262 (COL5A2). The SDRF confirms donor labels rep4 through rep7, each with a TGF-β siControl and siNNMT sample. The matrix contains 16 samples across TGF-β and untreated conditions. Only the eight TGF-β samples were used. Additional SDRF assay rows not present in the count-matrix columns were excluded.

## Analysis

The reproducible analysis is implemented in [the R script](../scripts/analyze_emtab15932_nnmt_pair.R). It uses R 4.2.2, Bioconductor 3.16, and DESeq2 1.38.3. The DESeq2 design is ~ donor + treatment, with siControl as the reference. Genes were retained when raw counts were at least 10 in two or more selected samples. One Wald contrast estimates siNNMT versus siControl. The reported confidence intervals use the Wald estimate plus or minus 1.96 standard errors. Adjusted p-values are reported both across all retained genes and across the two prespecified targets.

Run from repository root after placing the two source files at the documented paths:

    R_LIBS_USER=/path/to/r-library Rscript scripts/analyze_emtab15932_nnmt_pair.R

The script verifies source hashes, sample mapping, count identifiers, design rank, package versions, and target coverage. It atomically persists the fitted model and contrast in a hash-keyed local cache. Committed result files include the sample mapping, target estimates, normalized target counts, paired donor effects, filtered-feature count sums, and size factors. Source files and fitted caches are ignored and are not committed.

## Results

NNMT knockdown was associated with lower RNA for both collagen V chains in this TGF-β-treated healthy-fibroblast context. All four donor-specific normalized-count ratios were below one for both genes.

| Target | Log2 fold change | Wald 95% CI | Wald p-value | BH across retained genes | BH across two targets |
|---|---:|---:|---:|---:|---:|
| COL5A1 | -1.406 | -1.761 to -1.051 | 7.90e-15 | 1.40e-13 | 1.58e-14 |
| COL5A2 | -0.338 | -0.506 to -0.170 | 7.95e-05 | 3.84e-04 | 7.95e-05 |

The donor-level pattern is consistent but imprecise with only four biological donors. COL5A1 log2 ratios range from -1.73 to -1.11. COL5A2 ratios range from -0.66 to -0.13. The direction is consistent with the paper's reported lower COL5A1 RNA in the TGF-β/siNNMT condition [E148, E150].

## Interpretation and limitations

This result is a countervailing RNA signal for a collagen-restoration rationale: NNMT knockdown did not raise either collagen transcript in this experiment. It does not show whether NNMT inhibition has the same effects. It does not establish a cEDS response, secreted protein, type V collagen assembly, matrix deposition, tissue mechanics, or patient benefit. The result should not be used to prioritize NNMT for cEDS without considering its separate antifibrotic effects and appropriate functional endpoints.

Only four healthy donor fibroblast cultures were analyzed. The comparison uses one study, one assay, one TGF-β context, and one reported siRNA experiment. It cannot establish generality across donors, cEDS mutation classes, tissues, doses, or treatment durations. Transcript abundance cannot determine whether assembled heterotrimers or matrix function changed. Because only TGF-β-treated samples were compared, this contrast does not estimate a TGF-β-by-siRNA interaction or test whether knockdown specifically attenuates TGF-β induction.

The separate NNMT inhibitor dataset E-MTAB-17206 was not analyzed because its public donor mapping remains inconsistent with the paper's reported donor count. The RNA-seq platform and donor cohort also differ; do not combine it with this contrast.

Independent critical review found no material scientific or statistical errors. It recommended clarifying that the QC count sum includes only filtered features; the script and output label were corrected. The reviewer did not repeat the model fit. Qualified specialist review is required before translational conclusions.

## Reproducibility artifacts

- [Analysis script](../scripts/analyze_emtab15932_nnmt_pair.R)
- [Sample mapping](../research/emtab15932-results/sample-mapping.csv)
- [Target results](../research/emtab15932-results/target-results.csv)
- [Paired donor effects](../research/emtab15932-results/paired-donor-effects.csv)
- [Normalized target counts](../research/emtab15932-results/normalized-target-counts.csv)
- [Library QC](../research/emtab15932-results/library-qc.csv)
- [Run information](../research/emtab15932-results/run-info.txt)

No clinical claim, drug recommendation, laboratory experiment, or treatment ranking follows from this analysis.
