# Renal fibroblast single-cell signal: animal-level audit

**Issue:** [#110](https://github.com/lurifaxel/eds/issues/110)  
**Date checked:** 2026-12-05  
**Primary study:** Su et al., *Science Translational Medicine* (2025), [doi:10.1126/scitranslmed.ads7714](https://doi.org/10.1126/scitranslmed.ads7714), [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC13281825/) [S303].  
**Dataset:** [GSE290664](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE290664) [S305].

## Task and rationale

The article reports that cilengitide reduced ECM-gene expression in day-14 kidney fibroblasts from adenine-injured adult fibroblast-specific `Col5a1` conditional-knockout mice. Figure 7E scores an 18-gene set from Figure 7D and reports *n*=3–4, with a Wilcoxon rank-sum test. The paper's statistical section says *n* denotes biological replicates [S303]. This follow-up asked whether the molecular response persists when raw counts are summarized by the biological animal, rather than treating cells as replicates.

**Feasibility decision:** No-go for the prespecified animal-level replication. GEO provides 11 separately titled filtered matrices with group labels, but its sample metadata do not provide an explicit one-matrix-to-one-animal crosswalk. The public matrix archive also contains no cell annotations. The paper's linked supplementary-methods and figure files could not be retrieved through the available PMC/Europe PMC routes, and the accessible article text does not enumerate the 18 Figure 7D genes. The stop criterion in #110 therefore applies. Approximate, per-GEO-sample summaries are retained below as exploratory context; they are not animal-level evidence and do not reproduce the authors' Figure 7E score.

## Source records and provenance

- The article identifies the GSE290664 series and describes the Figure 7D–E result. Figure 7D compares fibroblast ECM genes in CKO vehicle versus CKO plus cilengitide at day 14; Figure 7E scores 18 genes from panel D. The legend reports *n*=3–4 and a Wilcoxon rank-sum test. The full-text statistical section defines *n* as biological replicates [S303].
- The official GEO series has 11 mouse-kidney samples: four titled `AD14CKO-1` through `AD14CKO-4`; four titled `AD14CKO-Cilengitide-1` through `-4`; and three titled `AD14CWT-1` through `-3`. The sample characteristics encode tissue, genotype, and treatment, but do not name individual animals or say whether a library contains one animal or pooled tissue [S305, S309].
- Downloaded the official archive `GSE290664_RAW.tar` from NCBI GEO FTP (286,945,280 bytes; SHA-256 `7d864e88dd7083b53f88be55a4e2fa23991aa5d627373944adb02789aaccbaef`). `tar -tf` confirmed one `filtered_feature_bc_matrix.h5` per GSM. The GEO family SOFT record was also downloaded for the sample titles and characteristics (SHA-256 `850ba9962e833faeb8463106c1d7477fd69279c59c9b778c681472024beeb26e`). Inputs remain in `~/.cache/eds-gse290664/`; no source matrices are committed. The GEO records do not state a reuse license in the inspected metadata, so licensing remains unverified [S309, S310].
- GEO links the paper's raw reads in SRA, but those were not acquired. The available filtered matrices have 33,696 features each. The 11 libraries contain 87,468 filtered-matrix barcodes before applying the paper-described thresholds.
- The article links a 40.5 KB supplementary-methods DOCX and a 5.5 MB supplementary-figures DOCX. Direct PMC download returned an HTML interstitial. The documented Europe PMC `getSupplementaryFiles` SOAP request returned an empty response for this article. The linked items and failed access path are recorded in [the source registry](../registries/sources.csv) [S308]. This is an access limitation, not evidence that the files do not exist.

## Analysis

The analysis script is [analyze_issue110_renal_scrna.py](../scripts/analyze_issue110_renal_scrna.py). Its pinned environment is [requirements-issue110-renal-scrna.txt](../requirements-issue110-renal-scrna.txt); executed with Python 3.12.14, Scanpy 1.11.5, AnnData 0.12.19, NumPy 2.1.3, SciPy 1.14.1, and seed 20261205. The run manifest and compact results are in [`research/gse290664-results/issue110/`](gse290664-results/issue110/).

1. Reapplied the paper-described cell filters (>100 detected genes, >500 UMIs, <10% mitochondrial counts) to the supplied filtered matrices. This retained 57,260 of 87,468 barcodes. Per-sample counts are in `cell-qc-by-sample.tsv`.
2. Normalized each retained cell to 10,000 counts, log-transformed, selected 2,000 highly variable genes, scaled, computed 30 PCs, built a 15-neighbor graph, then clustered with Leiden at resolutions 0.4, 0.6, and 0.8. The candidate population at each resolution was defined transparently as the cluster with the highest mean log-normalized expression across a fixed kidney stromal/fibroblast marker panel (`Col1a1`, `Col1a2`, `Col3a1`, `Dcn`, `Lum`, `Pdgfra`, `Pdpn`, `Pi16`, `Dpt`, `Col15a1`). Competing myofibroblast, pericyte, immune, endothelial, and epithelial marker summaries are retained in `cluster-marker-summary.tsv`.
3. Summed raw counts only within that candidate cluster and each GEO sample. Reported CPM is descriptive and uses all raw UMIs in the selected cells as its denominator. Per-sample raw UMI counts, detection fractions, CPM, and cell counts are in `per-sample-target-pseudobulk.tsv`. No cell-level test, genome-wide DE, or formal *p*-value was calculated.

This reconstruction is not the authors' cell annotation. At resolution 0.4 the marker-high cluster had 266 cells, with 15–30 cells in the four CKO vehicle libraries and 15–57 cells in the four CKO-plus-cilengitide libraries. The stricter resolution-0.8 cluster had 166 cells and 8–17 CKO vehicle or 10–43 treatment cells per library. The candidate comprised about 0.25–0.81% of QC-retained cells in CKO samples at resolution 0.4. Its fibroblast markers were strong, but it also expressed `Acta2`/other myofibroblast markers; this remains an approximate stromal population, not proof of equivalence to the author's annotation. Cluster membership was highly similar at resolutions 0.4 and 0.6; at 0.8 it was narrower.

## Per-GEO-sample target summaries

The table gives the mean CPM across four GEO samples per group at the primary resolution (0.4), with between-sample SD and the sample-level difference (cilengitide minus vehicle). Because the animal crosswalk is unresolved, these values are not interpreted as estimates from verified independent animals.

| Gene | CKO vehicle mean ± SD | CKO + cilengitide mean ± SD | Difference | Sensitivity at resolution 0.8 |
|---|---:|---:|---:|---|
| `Itgav` | 497.54 ± 103.07 | 392.34 ± 119.62 | −105.20 | Lower in treatment (519.80 vs 412.22 CPM) |
| `Itgb3` | 4.69 ± 7.25 | 12.99 ± 10.53 | +8.30 | Higher in treatment (7.17 vs 14.35 CPM), but sparse detection |
| `Itgb5` | 166.18 ± 44.83 | 223.74 ± 66.85 | +57.56 | Similar (258.22 vs 249.78 CPM); direction not stable |
| `Col5a1` | 62.08 ± 11.36 | 88.23 ± 25.07 | +26.15 | Similar (104.08 vs 101.62 CPM); direction not stable |

These are exploratory per-library summaries only. `Itgb3` was detected in few candidate cells and ranged from 0–15.29 CPM across vehicle libraries and 4.42–26.82 CPM in treatment libraries. `Itgav` was lower in the treatment samples across the tested clustering resolutions, but its sample values varied. `Itgb5` and `Col5a1` did not show a stable direction across candidate-cluster resolutions. None of these genes demonstrates receptor engagement or functional rescue.

## Conclusion and limitations

- The authors' 18-gene module score could not be reconstructed. No approximate ECM score was substituted for it.
- The sample labels establish 4/4/3 GEO libraries and their nominal conditions, but not a verified library-to-animal map. The issue's stopping rule prohibits claiming an animal-level result under this uncertainty.
- The approximate fibroblast candidate is small and mixes fibroblast and myofibroblast features. Cell counts differ across libraries, and sample composition could affect CPM. The resolution check does not fix missing author annotations or biological-unit provenance.
- The per-sample `Itgav` decrease is a weak directional observation within the same study dataset. Sparse `Itgb3` and resolution-sensitive `Itgb5`/`Col5a1` values do not provide a coherent independent validation of the published 18-gene module.
- No treatment ranking, H17 status, or T03 score changes. This mouse injury study is not cEDS validation and does not establish αvβ3-specific action, target engagement, treatment efficacy, or clinical benefit.

**Independent review:** Not requested. The analysis stops at a documented feasibility no-go and makes no material mechanistic inference.  
**Decision:** D061. Revisit only if a verified sample-to-animal crosswalk, author cell annotations, and the exact Figure 7D gene list become accessible.
