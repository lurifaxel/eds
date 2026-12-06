# Issue #144 analysis plan: ZNF469 and collagen V selectivity

**Issue:** [#144](https://github.com/lurifaxel/eds/issues/144)  
**Status:** Prespecified before inspecting count values.  
**Checked:** 2026-12-06

## Question and hypotheses

Does ZNF469 loss reduce COL5A1 and COL5A2 more than other directly measured fibrillar collagens in human dermal fibroblast and hepatic stellate cell perturbation datasets?

**Primary hypothesis:** both collagen V chains decrease, and their absolute log2 fold changes exceed the median absolute change of the comparator fibrillar collagen panel in both contexts.

**Alternatives:** ZNF469 loss causes broad extracellular-matrix suppression, cell-state or proliferation changes, or a perturbation-design artifact. Dermal comparisons may confound doxycycline with knockdown. Hepatic stellate-cell results may reflect a single cell line rather than a donor-general effect.

## Datasets and design gates

1. **GSE290035, dermal fibroblasts.** GEO lists CCD-1064Sk fibroblasts, three control and three ZNF469-knockdown samples. The series describes these as technical replicates. The article describes RNA-seq from sh1-ZNF469 cells and corresponding cells without doxycycline induction. Do not treat the three libraries as independent donors. The relevant comparison may confound doxycycline and knockdown because a doxycycline-treated non-targeting control is not identified for the RNA-seq contrast. Verify sample accessions and condition labels before analysis. Use descriptive estimates only unless the source clearly documents independent biological units and an unconfounded comparator.
2. **GSE266939, hepatic stellate cells.** GEO describes human HSC001 cells, CRISPR RNP perturbations, 12-day recovery, and three replicates per condition. Compare ZNF469-targeting RNP with non-targeting control only. Verify each sample ID, count-table column, replicate meaning, and the paper's sample preparation. Replicates from one HSC line are not independent donors. Inference, if supported by independent culture preparations, applies only to this line and perturbation context.

If the skin processed count table is unavailable or its design is not interpretable, preserve this as a negative feasibility result and proceed with the hepatic table only. Do not retrieve raw sequencing reads.

## Prespecified gene panels

- **Target genes:** `COL5A1`, `COL5A2`.
- **Fibrillar-collagen comparators:** `COL1A1`, `COL1A2`, `COL3A1`, `COL11A1`.
- **ECM and collagen-processing context:** `FN1`, `DCN`, `LUM`, `POSTN`, `SPARC`, `FBN2`, `PLOD2`, `P4HA2`, `LOXL2`, `COMP`, `COL15A1`.
- **Proliferation or cell-cycle context:** `MKI67`, `PCNA`, `MCM2`, `TOP2A`.

Assess all prespecified genes if directly present in the submitted matrix. Do not substitute genes based on observed effects. Report missing genes explicitly.

## Processing and summaries

- Preserve original count tables, sample maps, acquisition dates, URLs, file sizes, and SHA-256 hashes outside Git under ignored `data/geo/`.
- Confirm counts are nonnegative integers, unique gene identifiers, unique sample columns, and match the official GEO sample records one-to-one. Resolve gene symbols using the matrix's annotation; do not infer missing symbols.
- Normalize each dataset separately using DESeq2 median-ratio size factors if its counts meet the design requirements. Report each sample's normalized values and group means. For each target and comparator, report the ZNF469-loss versus matched-control log2 ratio of group means, with zero-count handling stated. Do not combine datasets or cell types into one model.
- Use a fitted differential-expression model only when replicate provenance and comparator structure support it. If fitted, identify the biological unit, design formula, package version, dispersion method, and multiple-testing correction. Do not use technical libraries as biological replicates.
- Report target rank among the comparator collagen genes by absolute log2 change. Report all individual values; do not select samples or genes based on effect size.

## Selectivity decision rule

Evidence supports **descriptive selective transcript response** only if both COL5A1 and COL5A2 decrease in both datasets, each target's absolute log2 change exceeds the median absolute change among directly measured comparator fibrillar collagen genes in each dataset, and the pattern is not explained by broad ECM or proliferation suppression. The design must have an interpretable matched control in each context.

If either chain is missing, directions disagree, effects are no larger than the comparator median, control matching fails, or the apparent change tracks broad ECM or proliferation suppression, do not claim selectivity. Even a passing result is RNA-only, loss-of-function evidence. It does not show that increasing ZNF469 will restore functional collagen V, and it cannot establish cEDS benefit.

## Reproducibility and limits

Record software versions, exact commands, hashes, sample-to-condition mapping, transformations, and result files. Do not commit raw count matrices unless their redistribution rights are clear; report only derived summaries and public provenance. Preserve failed access attempts and negative results. No cloud, spending, outreach, experiments, patient access, or treatment recommendations are included.


## Source audit addendum, before inspecting target effects

Checked the official GEO family records and both primary articles before analyzing any target or comparator effects. For GSE290035, GSM8804203–8804205 are the three `HDF_shControl` count columns, and GSM8804206–8804208 are the three `HDF_shZNF469` columns. GEO explicitly calls these technical replicates. The article's RNA-seq comparison is sh1-ZNF469 cells after doxycycline induction versus corresponding cells without induction. The available RNA-seq pair therefore does not separate knockdown from doxycycline; the paper's separate scramble controls were not identified as sequenced RNA-seq libraries.

For GSE266939, the count columns are labeled `HSC001_hNTO_12day_R1–R3` and `HSC001_ZNF469_12day_R1–R3`. GEO maps them to GSM8257189–7191 and GSM8257201–7203, respectively. All six samples are one HSC001 source, harvested 12 days after RNP electroporation. GEO reports N=3 per CRISPR group, but the record does not identify donors or explicitly define R1–R3 as independent donor preparations. We will treat these as three submitted sample libraries within one cell source and report descriptively. No donor-level inference will be made.

The official NCBI GEO disclaimer says NCBI places no restrictions on GEO data use, while submitters may assert rights. The input files remain ignored and will not be committed.

To make the pre-existing broad-suppression gate reproducible, flag broad ECM suppression descriptively if at least half of directly measured ECM/collagen-processing context genes have log2 ratios ≤ −0.5. Flag proliferation/cell-cycle suppression if at least half of the four prespecified markers meet the same threshold. These are exploratory diagnostics, not significance thresholds. No substitutions to either frozen panel are permitted.
