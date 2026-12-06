# Issue #125: FOXF2/MKX and collagen V in GSE182515

## Decision

GSE182515 can test whether collagen V transcripts shift during FOXF2 or MKX knockdown in scar fibroblasts. It cannot test therapeutic restoration in cEDS.

This analysis found no collagen V-specific signal. COL5A1 and COL5A2 estimates were modestly negative across interventions. Their intervals span zero, and genome-wide adjusted P values exceed 0.55.

FOXF2 knockdown changed several matrix and inflammatory transcripts. It also reduced MKX. Therefore, the observed expression changes cannot be attributed to FOXF2 alone. Neither knockdown supports an activation or treatment inference.

## Dataset and provenance

GEO GSE182515 contains nine RNA-seq libraries from cultured primary fibroblasts derived from mature normotrophic burn scars. The study record describes three patient-labeled samples for each scrambled, FOXF2, and MKX condition [S334].

The two supplementary raw-count tables each contain three perturbation columns and three scrambled columns. Their scrambled columns have identical count vectors. The analysis retains one shared control per alias, producing nine libraries rather than twelve.

The count-table prefixes are HaPri, JaRho, and ToFi. They occur across each condition and support blocking by alias. A public mapping from these aliases to GEO patient numbers or paper patient numbers was not found. The paper says its RNA-seq donors were patients 3, 5, and 6. GEO titles label the three donors 1, 2, and 3 [S334–S335]. The crosswalk remains unresolved.

GEO labels the interventions “knock out,” while the paper methods describe siRNA knockdown. This report uses “knockdown.” These cells were not classified as cEDS, and their COL5A1 mechanisms are unknown.

The count tables directly measure Ensembl gene rows. COL5A1 (`ENSG00000130635`) and COL5A2 (`ENSG00000204262`) were present and passed the count filter. Panel identifiers were checked with Ensembl's symbol lookup service [S336]. No expression values were inferred.

GEO provides public downloads. Its record did not identify a separate reuse license for these supplementary files. The repository records source URLs and SHA-256 digests, but does not redistribute raw count files.

## Prespecified analysis

The fixed 35-gene panel covers fibrillar and FACIT collagens, collagen VI, matrix assembly and turnover, collagen modification, matricellular genes, and selected stress or inflammatory genes. Its symbols and Ensembl identifiers are in `gse182515-gene-panel.csv`.

Features passed the fixed filter when at least two libraries had ten or more counts. This retained 18,523 of 60,683 rows. MMP9 did not pass; its total count was six. Both collagen V genes and both perturbation targets passed.

One DESeq2 model used `~ donor + condition`, with three aliases and three conditions. Its design matrix was full rank. The model produced two prespecified Wald contrasts against scrambled controls.

DESeq2 default independent filtering and Benjamini–Hochberg adjustment were retained across tested genes. Approximate 95% intervals use each estimate plus or minus 1.96 standard errors. Adjusted P values are exploratory with only three donor blocks.

The analysis reports raw library totals, size factors, PCA scores, normalized counts, fixed-panel results, knockdown checks, donor-level collagen ratios, and CPM-ratio sensitivity values. No samples were excluded. CPM sensitivity is descriptive and does not replace the prespecified model.

## Results

| Contrast | COL5A1 log2 fold change (95% interval) | Adjusted P | COL5A2 log2 fold change (95% interval) | Adjusted P |
|---|---:|---:|---:|---:|
| FOXF2 knockdown vs scrambled | −0.113 (−0.267, 0.040) | 0.804 | −0.183 (−0.368, 0.003) | 0.552 |
| MKX knockdown vs scrambled | −0.031 (−0.184, 0.122) | 0.995 | −0.134 (−0.319, 0.052) | 0.976 |

COL5A2 normalized counts fell in all three FOXF2 aliases. COL5A1 also fell in all three. For MKX knockdown, COL5A1 was mixed across aliases. COL5A2 was slightly higher in one alias and lower in two.

Library-size CPM ratios preserved all FOXF2-associated collagen V directions. For MKX knockdown, CPM ratios made COL5A2 negative in all three aliases. The small HaPri DESeq2-normalized ratio was slightly positive. This donor-level direction is normalization-sensitive.

The fixed panel showed adjusted decreases after FOXF2 knockdown for IL6, CXCL8, MMP1, MMP3, and PLOD2. COL5A1 and COL5A2 did not meet that threshold. Other collagen-I/III genes showed modest estimates with wide intervals. This pattern does not establish a collagen V-specific response or a functional matrix change.

FOXF2 RNA fell by an estimated 2.01 log2 fold change after its knockdown. MKX RNA also fell by 0.54 log2 fold change in that contrast. MKX knockdown reduced MKX by 1.43 log2 fold change. FOXF2 RNA did not show a clear response to MKX knockdown.

The original paper reported 503 FOXF2 and 18 MKX differentially expressed genes. It also reported reduced collagen I per cell after FOXF2 knockdown in some scar and keloid fibroblast cultures. The normotrophic-scar responses were heterogeneous, including no change in patients 1 and 2, an increase in patient 3, and a decrease in patient 4 [S335]. The paper measured collagen I, not collagen V.

## Interpretation and limitations

This is not evidence that increasing FOXF2 or MKX would increase functional type V collagen. The interventions reduced gene activity. Their reverse effects are unknown.

FOXF2-associated changes may partly reflect secondary MKX reduction. The fixed panel also includes inflammatory changes, and the sample size cannot separate broad stress responses from matrix regulation reliably.

The study used cultured scar fibroblasts, not genotype-defined cEDS cells. It cannot distinguish COL5A1 haploinsufficiency from dominant-negative cEDS. RNA abundance does not establish secreted collagen V, heterotrimer assembly, fibril incorporation, mechanics, wound healing, or patient benefit.

Other limits include three donor aliases, unresolved patient-label mapping, culture effects, no independent replication, and a notable range in library totals. PCA scores separate aliases strongly, consistent with donor variation. No phenotype or protein data were supplied with these RNA-seq libraries.

## Reproducibility and review

Acquisition is implemented in `scripts/fetch_gse182515.py`. It validates GEO sample accessions and count archives, then records content hashes in `gse182515-acquisition.json`.

The analysis is implemented in `scripts/analyze_gse182515.R`. It validates shared controls and sample structure, fits one donor-blocked model, and caches the fitted model and contrasts. Cache keys include input, panel, script, and software hashes. Cached files remain untracked under `gse182515-results/cache/`.

Reproduce with R 4.2.2, Bioconductor 3.16, and DESeq2 1.38.3:

```sh
python3 scripts/fetch_gse182515.py
R_LIBS_USER=/path/to/user/library Rscript scripts/analyze_gse182515.R
python3 -m unittest tests.test_fetch_gse182515 -v
```

The acquisition tests passed 3 of 3. The R analysis completed and was rerun from its matching cache. It generated two contrasts from one saved fit. Independent critical review found no material model or coding error. The reviewer agreed that estimates do not support collagen V restoration and emphasized the cross-suppression and sample-label limitations.

## Disposition and next work

Keep FOXF2/MKX as low-priority scar-biology context. Do not rank either as a cEDS treatment candidate or change track priorities. The data do not answer whether a specific COL5A1 haploinsufficient background responds differently.

The next decision-relevant experiment would require genotype-defined cEDS fibroblasts, a perturbation that increases functional collagen V, target-specific controls, and protein or fibril-function outcomes. That need is already represented by blocked experimental issues. Do not create a duplicate issue from this RNA-only analysis.

## Output files

- `gse182515-acquisition.json`: source URLs, dates, sizes, and hashes.
- `gse182515-results/foxf2-all-genes.csv` and `mkx-all-genes.csv`: complete contrast results.
- `gse182515-results/collagen-v-targets.csv`: prespecified COL5A1/COL5A2 estimates.
- `gse182515-results/collagen-v-donor-ratios.csv`: donor-level target ratios.
- `gse182515-results/knockdown-targets.csv`: FOXF2/MKX perturbation checks.
- `gse182515-results/panel-contrasts.csv` and `panel-donor-ratios.csv`: fixed-panel effects and donor-level ratios.
- `gse182515-results/panel-filter-status.csv`: retained features and low-count exclusions.
- `gse182515-results/normalized-counts.csv`, `sample-qc.csv`, and `pca-scores.csv`: normalized values and sample checks.
- `gse182515-results/run-info.txt` and `sessionInfo.txt`: software versions and provenance.
