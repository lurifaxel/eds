# GSE293186 endothelial-vesicle fibroblast RNA audit

**Issue:** [#158](https://github.com/lurifaxel/eds/issues/158)
**Track:** T03, exploratory
**Status:** Completed descriptive audit; no candidate advanced
**Assessment date:** 2026-12-09

## Question and decision

Does endothelial-cell-derived extracellular vesicle (ECEV) exposure alter COL5A1 or COL5A2 RNA in dermal fibroblasts? If so, is the response selective relative to other matrix genes?

The dataset supports descriptive comparison of three GEO-labeled samples per condition. It does not establish independent donor-level replication. Therefore, this report uses normalized group means without inferential statistics.

## Sources and provenance

- The primary study is Yuan et al., PMID [41161638](https://pubmed.ncbi.nlm.nih.gov/41161638/), DOI [10.1016/j.jid.2025.10.584](https://doi.org/10.1016/j.jid.2025.10.584). It studied primary human dermal fibroblasts and wild-type mouse wounds.
- The official [GEO series GSE293186](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE293186) was public on 2025-10-15. It links BioProject [PRJNA1243317](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1243317) and six SRA samples.
- GEO supplies a feature-count matrix and a DESeq2 results table. GEO sample records describe hg38 mapping and FeatureCounts-derived values. Both COL5A1 and COL5A2 map to distinct Ensembl gene identifiers in the matrix.
- GEO's [disclaimer](https://www.ncbi.nlm.nih.gov/geo/info/disclaimer.html) says users must follow rights asserted by submitters or copyright holders. I found no dataset-specific license. Files were analyzed locally and are not redistributed.
- Downloaded files are under ignored `data/issue-158-ecev-collagen-v/`. SHA-256: count matrix `f8376efff0b1bc88cd86a110b6cc190e20bba8bcc684ed6d63208a7a84dbebf7`; DESeq2 table `489bd329ca4366684094307db53748804a08247e9966f3db8c223bd37a398934`; GEO SOFT metadata `47d252b9f3629cc542ea3c816ae32e564aa6f2aef982e794aa6e742d191bf183`.

## Sample and contrast audit

GEO labels three samples as control medium and three as ECEV exposure for 72 hours. All records say primary dermal fibroblasts. Titles use `_1` through `_3`; they provide no donor, cell-lot, or independent-experiment identifiers. The published article's replicate descriptions apply to several culture assays, but do not establish the RNA-seq biological unit. I therefore treat the three samples per group as GEO sample replicates only.

The contrast is ECEV-treated versus control fibroblasts in vitro. It is not a cEDS comparison. The article separately reports wild-type mouse wound outcomes; those animals do not validate the human-cell RNA contrast or cEDS transfer.

## Prespecified fixed panel and method

Before calculating normalized effects, I fixed a small panel from the article's stated ETV1/FGF2 mechanism and matrix endpoints: COL5A1, COL5A2, COL1A1, COL1A2, COL3A1, FN1, ELN, ACTA2, MMP1, ETV1, and FGF2. It is contextual, not an unbiased gene set.

I used the deposited integer count matrix and DESeq2-style median-of-ratios size factors. I calculated each gene's mean normalized count by condition and the ratio of those means. This is descriptive only. I did not fit a statistical model, calculate p-values, or infer independent replication.

The authors' DESeq2 table omits COL5A1 and COL5A2. GEO describes that supplementary table as containing genes with adjusted p-values below 0.05. It cannot supply inferential results for the collagen V genes. As a normalization check, my mean-ratio log2 estimates closely match the authors' reported DESeq2 estimates for ETV1 and ACTA2.

| Gene | ECEV/control normalized mean ratio | Descriptive direction |
|---|---:|---|
| COL5A1 | 0.56 | Lower |
| COL5A2 | 0.77 | Lower |
| COL1A1 | 0.48 | Lower |
| COL1A2 | 0.46 | Lower |
| COL3A1 | 0.72 | Lower |
| FN1 | 0.49 | Lower |
| ELN | 0.05 | Lower |
| ACTA2 | 0.26 | Lower |
| MMP1 | 31.06 | Higher |
| ETV1 | 9.29 | Higher |
| FGF2 | 0.57 | Lower |

These ratios are exploratory contrasts from six GEO-labeled samples. They are not validated treatment effects or patient-level estimates.

## Interpretation

The descriptive COL5A1 and COL5A2 directions are not selective within this panel. Several other extracellular-matrix transcripts are also lower. No formal selectivity test was run. The result does not support collagen V restoration by ECEVs.

The primary article reports greater collagen I deposition and greater total collagen density in ECEV-treated fibroblast matrices. It also reports altered matrix organization and lower fibronectin deposition. Those matrix assays used repeated ECEV dosing through day 14. The RNA-seq used a separate 72-hour exposure. In wild-type mouse wounds, ECEVs increased collagen density and fibroblast quantity. These outcomes cannot be directly linked across experiments or timepoints. No type V collagen protein or fibril-specific outcome was measured.

This is adjacent regenerative evidence, not cEDS evidence. ECEVs may alter matrix and wound phenotypes without restoring COL5A1/2 RNA, but there is no evidence here of benefit in cEDS or of safety for cEDS matrix function. Do not advance ECEVs as a cEDS treatment candidate from this result.

## Limitations and resumption trigger

- Three samples per condition have no public donor or independent-culture crosswalk. This prevents a reliable estimate of biological replication.
- Only one 72-hour RNA-seq condition is represented. The separate matrix assay used repeated dosing through day 14. Dose-response and source-cell variation are not tested by this contrast.
- The study does not model COL5A1 haploinsufficiency or dominant-negative cEDS.
- RNA counts do not measure procollagen processing, chain assembly, secretion, deposition, fibril architecture, mechanics, or clinical function.
- No dataset-specific reuse license was located. The source matrix remains local and ignored.

The most decision-changing follow-up would be the same ECEV intervention tested in genotype-verified cEDS fibroblasts, with independent donors and prespecified deposited-matrix and function endpoints. This requires the cell and assay prerequisites tracked in #36 and #38. Keep both issues blocked until those prerequisites are met.

## Reproduction

Download the official GEO count matrix into the ignored issue data directory, then run `python scripts/analyze_issue_158_ecev.py` from the repository root. The script writes its aggregate JSON locally beside the source files. Source data and sample-level outputs must remain outside Git.

```sh
mkdir -p data/issue-158-ecev-collagen-v
curl -L 'https://ftp.ncbi.nlm.nih.gov/geo/series/GSE293nnn/GSE293186/suppl/GSE293186_gene_count.csv.gz' -o data/issue-158-ecev-collagen-v/GSE293186_gene_count.csv.gz
python scripts/analyze_issue_158_ecev.py
```

The script uses Python's standard library. Independent review reproduced the calculations and found no other material errors. Qualified specialist review remains pending. The analysis produced no p-values and no treatment recommendation.
