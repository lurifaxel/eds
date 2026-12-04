# NNMT knockdown modifies the TGF-β response of COL5A1 and COL5A2 RNA

Bounded analysis for [issue #101](https://github.com/lurifaxel/eds/issues/101). The analysis reuses the E-MTAB-15932 count matrix from the reviewed [issue #100 analysis](emtab15932-nnmt-paired-response.md). It asks whether the TGF-β response changes with NNMT knockdown beyond any baseline siRNA effect.

## Prespecified interaction

The official [BioStudies record](https://www.ebi.ac.uk/biostudies/arrayexpress/studies/E-MTAB-15932) links the processed matrix and SDRF to the Tosevska et al. 2026 study [S256, S259]. Both files match the SHA-256 values verified for issue #100:

- siNNMT_TGF_rawCounts.tsv: 34e271f0d9a5bb7ce8d698f2d4183a0f1677da7d8ef4c520e5f6d8733fc81c2e
- E-MTAB-15932.sdrf.txt: c2af6455ba348cb1983cf7ea25e931a5d614781bc5f89b787a5bddbec61c78db

The matrix contains 16 samples: four donors, each with siControl and siNNMT, with or without TGF-β stimulus. The SDRF confirms all four conditions for donor labels rep4 through rep7. Its “No treatment” label means no TGF-β stimulus; siRNA treatment remains applied. Additional SDRF assay rows absent from the count matrix were excluded.

The only inferential contrast was the donor-blocked interaction coefficient from the model with donor, stimulus, siRNA, and stimulus-by-siRNA terms. Its estimate is the change in the siNNMT effect under TGF-β relative to the siNNMT effect without TGF-β. This does not repeat the #100 TGF-only contrast.

## Method

The analysis uses R 4.2.2, Bioconductor 3.16, and DESeq2 1.38.3. The script filters genes to at least 10 counts in two or more of the 16 samples. It fits one negative-binomial Wald interaction contrast. The confidence interval is the coefficient plus or minus 1.96 standard errors. Adjusted p-values cover all retained genes and the two prespecified targets.

Run from repository root with the hash-verified input files:

    R_LIBS_USER=/path/to/r-library Rscript scripts/analyze_emtab15932_nnmt_interaction.R

The [analysis script](../scripts/analyze_emtab15932_nnmt_interaction.R) validates the source hashes, sample-to-donor mapping, full 2×2 design, model rank, package versions, and direct collagen-gene coverage. The fitted model and interaction contrast are atomically saved in a hash-keyed local cache. Committed tables preserve the sample map, normalized counts, target estimates, donor-level difference-in-differences, and QC summaries. Source files and fitted caches remain ignored.

## Results

The interaction coefficient was negative for both collagen V genes. In this experiment, NNMT knockdown was associated with lower COL5A1 and COL5A2 RNA specifically under TGF-β, relative to each gene's siRNA effect without TGF-β.

| Target | Interaction log2FC | Wald 95% CI | Wald p-value | BH across retained genes | BH across two targets |
|---|---:|---:|---:|---:|---:|
| COL5A1 | -0.747 | -1.207 to -0.286 | 1.48e-03 | 7.90e-03 | 1.48e-03 |
| COL5A2 | -1.234 | -1.580 to -0.889 | 2.54e-12 | 1.39e-10 | 5.08e-12 |

All four donor-level difference-in-differences are negative for both genes. COL5A1 ranges from -1.10 to -0.38 log2 units. COL5A2 ranges from -1.44 to -1.02. This pattern supports a TGF-specific transcript response in this dataset, not an increase in functional collagen V.

## Interpretation and limitations

The interaction analysis clarifies that the TGF-treated decreases in #100 exceed the baseline siNNMT effect in this dataset. It supports the paper's reported direction for COL5A1 and adds an interaction result for COL5A2. It does not establish the underlying mechanism.

Only four healthy donor fibroblast cultures from one study were analyzed. The data are non-cEDS and RNA-only. They do not establish secreted collagen V, heterotrimer assembly, matrix deposition, tissue mechanics, or patient benefit. The result does not show whether NNMT inhibition reproduces NNMT knockdown. The separate inhibitor dataset E-MTAB-17206 remains excluded because its sample provenance is unresolved.

A significant RNA interaction does not establish a therapeutic effect. No candidate ranking or track score changed. Independent critical review found no material error. The reviewer asked us to clarify the SDRF “No treatment” stimulus label; that clarification is incorporated above. Qualified specialist review remains necessary for translational conclusions.

## Reproducibility artifacts

- [Sample mapping](../research/emtab15932-interaction-results/sample-mapping.csv)
- [Interaction estimates](../research/emtab15932-interaction-results/interaction-results.csv)
- [Paired donor interactions](../research/emtab15932-interaction-results/paired-donor-interactions.csv)
- [Normalized target counts](../research/emtab15932-interaction-results/normalized-target-counts.csv)
- [Library QC](../research/emtab15932-interaction-results/library-qc.csv)
- [Run information](../research/emtab15932-interaction-results/run-info.txt)

No clinical claim, drug recommendation, laboratory experiment, or treatment ranking follows from this analysis.
