# GSE182515 FOXF2 and MKX analysis plan

## Question and scope

Test whether FOXF2 or MKX knockdown in primary human scar fibroblasts changes direct COL5A1/COL5A2 RNA measurements alongside a prespecified matrix and stress panel. This dataset can assess transcriptional association in scar cells. It cannot establish cEDS relevance, collagen V protein production, fibril assembly, or therapeutic benefit.

## Verified inputs and sample structure

GSE182515 provides raw count tables for FOXF2 and MKX siRNA experiments. GEO lists three patient-labeled samples per perturbation and three scrambled controls per experiment [S334]. The count-table column aliases are HaPri, JaRho, and ToFi. The FOXF2 and MKX files contain identical raw-count vectors for all three scrambled controls. The analysis retains one copy of each shared control and models nine biological libraries.

The aliases pair across conditions within each count table. A verified alias-to-GEO-number or alias-to-paper-patient crosswalk is unavailable. The paper describes cells from patients 3, 5, and 6, while GEO titles label the three samples 1, 2, and 3 [S335]. The model therefore blocks by count-table alias and does not claim a clinical patient mapping.

GEO describes scar-derived primary fibroblasts and calls the treatments “knock out.” The paper describes siRNA knockdown 72 hours after transfection [S335]. This report uses “knockdown.” These cells are not cEDS fibroblasts, and the intervention is not collagen V restoration.

Raw inputs are acquired by `scripts/fetch_gse182515.py`. Their URLs, SHA-256 digests, byte counts, and retrieval dates are recorded in `gse182515-acquisition.json`. Raw data remain untracked under `data/geo/GSE182515/`.

## Prespecified measurements

Primary molecular endpoints are direct Ensembl rows COL5A1 (`ENSG00000130635`) and COL5A2 (`ENSG00000204262`). Stable IDs were checked against Ensembl's symbol lookup service. No expression inference or imputation is used.

The fixed context panel is stored in `gse182515-gene-panel.csv`. It covers fibrillar and FACIT collagens, collagen VI, matrix assembly and crosslinking, matrix turnover, matricellular genes, and a small stress/inflammatory set. The panel is descriptive and is not a data-mined signature. It does not replace genome-wide quality checks.

## Statistical analysis

1. Validate unique Ensembl IDs, nonnegative integer counts, matching row order, expected sample columns, and exact equality of shared scrambled controls.
2. Use all nine libraries once. Factor levels are scrambled reference, FOXF2 knockdown, and MKX knockdown. Donor blocks are the three count-table aliases.
3. Retain features with at least 10 counts in at least two libraries. Report filtered feature count and verify both targets remain.
4. Fit one DESeq2 negative-binomial model, `~ donor + condition`, using R 4.2.2, Bioconductor 3.16, and DESeq2 1.38.3. Extract only FOXF2 versus scrambled and MKX versus scrambled Wald contrasts from that fit.
5. Save all feature-level results, normalized counts, donor-level target counts and ratios, fitted model, contrast caches, input and script hashes, and session information. Cache keys include inputs, script, and software versions.
6. Report log2 fold changes and approximate Wald 95% intervals. Treat adjusted P values as exploratory because there are only three donor blocks. Do not rank drugs, infer inverse perturbations, or claim therapeutic restoration.

No additional contrast, pathway enrichment, or post hoc panel selection is planned. A sensitivity model may be added only if a documented sample or model diagnostic warrants it, and will be labeled exploratory.

## Quality checks and stop rules

Summarize raw library totals, size factors, principal-component separation, and FOXF2/MKX target knockdown. Compare paired target and fixed-panel directions using both DESeq2 normalized counts and raw library-size CPM. This sensitivity check is descriptive and does not replace the count model. Flag large donor inconsistency and cross-target suppression. These are checks, not exclusion criteria. No sample is excluded based only on outcome direction.

Stop if donor pairing cannot be reconstructed, shared controls differ, or counts are not raw integers. Also stop if a target fails the filter or the design is rank deficient. Preserve the failed check and explain the stop.

## Interpretation limits

Stevenson et al. reported broad extracellular-structure changes after FOXF2 knockdown and limited genome-wide changes after MKX knockdown. They did not establish a collagen V restoration effect [S335]. Their reported effects provide context, not confirmation of this reanalysis. Changes in COL5A1 or COL5A2 transcript alone do not measure assembled type V collagen or fibril function.

The experiment is small, uses scar fibroblasts rather than cEDS cells, lacks genotype classification, and has unresolved sample-label crosswalks. It cannot distinguish COL5A1 haploinsufficiency from dominant-negative cEDS mechanisms. It provides no treatment-safety or patient-benefit evidence.
