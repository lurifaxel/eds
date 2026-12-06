# ZNF469 perturbation and collagen V selectivity

Generated 2026-12-06 19:10:12 UTC. R 4.2.2; DESeq2 1.38.3.
Analysis script SHA-256: `1a703e455ebd0e8eddc46e91a7df63941ca9d047798c0b0051dc5fbb6eb028eb`. Input hashes are in [source-manifest.tsv](source-manifest.tsv).
Analysis is descriptive. No differential-expression model or p-value was calculated.

## Sample design

GSE290035 has three technical libraries per group in CCD-1064Sk dermal fibroblasts. Its RNA-seq comparison is sh1-ZNF469 after doxycycline induction versus corresponding cells without induction. The dataset does not identify a doxycycline-treated scramble RNA-seq control, so knockdown and doxycycline are confounded. These values are descriptive only.

GSE266939 has three hNTO and three ZNF469 CRISPR libraries, all labeled HSC001 and collected 12 days after RNP electroporation. Donor and replicate-unit mapping are not provided. We report within-source normalized summaries, not donor-generalizable or inferential conclusions.

## Selectivity results

| Dataset | Gene | Control mean | ZNF469-loss mean | Log2 ratio | Median absolute fibrillar-comparator change | Rank among six collagen genes (1=largest) | ECM broad flag | Proliferation flag |
|---|---|---|---|---:|---:|---:|---|---|
| GSE290035 | COL5A1 | 52353.071 | 36705.601 | -0.512 | 0.840 | 6 | FALSE | TRUE |
| GSE266939 | COL5A1 | 83852.157 | 72838.628 | -0.203 | 0.539 | 6 | FALSE | FALSE |
| GSE290035 | COL5A2 | 36507.768 | 22848.653 | -0.676 | 0.840 | 4 | FALSE | TRUE |
| GSE266939 | COL5A2 | 31414.816 | 26909.006 | -0.223 | 0.539 | 5 | FALSE | FALSE |

## Independent critical review

Independent review verified all five source hashes, both GEO sample crosswalks, all 21 gene mappings, and the normalized panel values. The reviewer reproduced the selectivity summaries and confirmed that neither dataset supports a selective COL5A1/COL5A2 response. Review also identified a rank-label issue: the original ranks omitted the other collagen V target. The ranks now include all six collagen genes. The reviewer did not rerun DESeq2 or establish independent HSC biological replication.

## Interpretation gate

In both contexts, COL5A1 and COL5A2 decrease, but each changes less than the median absolute fibrillar-collagen comparator response. In the hepatic samples, COL1A1, COL1A2, and COL3A1 decrease more strongly than either collagen V chain. The skin group also shows the prespecified proliferation/cell-cycle suppression flag, which complicates transcript-specific interpretation.

The skin dataset fails the matched-control and independent-replicate gates. The HSC data are one cell source with unresolved replicate provenance. Therefore, the cross-context hypothesis is not established, even though both targets move downward descriptively. A decrease after ZNF469 loss would not show that increasing ZNF469 restores functional collagen V. Neither dataset measures assembled or deposited collagen V or cEDS function.

Complete fixed-panel estimates are in [gene-summary.tsv](gene-summary.tsv), and per-sample normalized values are in [sample-normalized-counts.tsv](sample-normalized-counts.tsv). The verified sample crosswalks are in [GSE290035-sample-map.tsv](GSE290035-sample-map.tsv) and [GSE266939-sample-map.tsv](GSE266939-sample-map.tsv).

Broad suppression flags are descriptive: at least half of measured ECM/collagen-processing markers or proliferation markers have log2 ratios ≤ −0.5. They are not statistical tests.

## Sources and limitations

- [GSE290035 GEO record](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE290035). Processed counts were used locally; no raw reads were downloaded.
- [GSE266939 GEO record](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE266939). Ensembl IDs were mapped using official GRCh38 release 98 annotation.
- [NCBI GEO data-use disclaimer](https://www.ncbi.nlm.nih.gov/geo/info/disclaimer.html): NCBI places no restrictions, but submitters may claim rights. Source count files and GTF remain ignored and are not redistributed.
- Primary sources: [Charoenthanakitkul et al. 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12457930/) and [Steinhauser et al. 2025](https://insight.jci.org/articles/view/182232/version/3) (CC BY 4.0).
- Input hashes, sizes, sample maps, gene IDs, and normalized values are in adjacent TSVs. No raw count matrix is included.
