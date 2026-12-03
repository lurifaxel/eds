# Independent miR-29 fibroblast dataset cross-check

Issue [#41](https://github.com/lurifaxel/eds/issues/41). Analysis completed 2026-12-02. This descriptive comparison is not a cEDS efficacy assessment.

## Finding

COL5A1 and COL5A2 RNA changes were directionally consistent with miR-29-mediated repression across two public fibroblast perturbation datasets. A miR-29b mimic lowered both transcripts in primary neonatal dermal fibroblast lines. miR-29 LNA knockdown raised both in IMR-90 fetal lung fibroblasts. These measurements do not establish direct binding, cEDS rescue, assembled collagen V, or matrix function.

| Dataset and contrast | COL5A1 result | COL5A2 result | Interpretation |
| --- | --- | --- | --- |
| GSE42613, miR-29b mimic versus control, three dermal cell lines | Two probes averaged −0.175 and −0.288 log2 ratio across lines. Both probes decreased in each line. | Two available probes averaged −1.752 and −1.942. Both decreased in each line. A third platform probe was absent from processed tables. | Direction agrees with miR-29b repression. The line-level sample size is three. One line was represented by two technical hybridizations, which were averaged. |
| GSE18651, 50 nM and 100 nM miR-29 knockdown versus scrambled control | One probe increased by +0.351 and +0.363 log2 RMA units. | One probe increased by +0.593 and +0.636 log2 RMA units. | Direction agrees with derepression after knockdown. The 50 nM and 100 nM shifts were similar. The cultures came from one fetal lung fibroblast line, not independent donors. |

The values are descriptive probe-level summaries. They are not independent gene-level estimates, and no significance tests were performed. The exact sample values, probe mappings, and full target panel are in the [machine-readable results](mir29-dataset-crosscheck-results.json). Retrieval URLs, file sizes, and SHA-256 hashes are in the [input manifest](mir29-dataset-crosscheck-inputs.json).

## Context panel

In GSE42613, miR-29b mimic also lowered COL1A1, COL1A2, COL3A1, and COL4A2 probes. FN1 probes stayed near zero, while ACTA2 increased. COL4A1 and CTGF had platform annotations but no values in processed sample tables. Their absence is not evidence of no expression or no response.

In GSE18651, knockdown increased COL1A1, COL3A1, COL4A1, and COL4A2 signals. ACTA2 decreased; FN1 changed little; CTGF changes were small. GPL6244 did not provide an exact COL1A2 symbol mapping. These differences show context-dependent matrix and cell-state responses. They do not establish a uniform fibrosis phenotype.

The existing GSE45564 report describes exploratory higher COL5A1 and COL5A2 signals after a miR-29a-labelled inhibitor in normal dermal fibroblasts. Donor independence remains unknown. That inhibitor is not a donor-resolved replication. Together, the three perturbation observations are directionally compatible but differ in reagent, tissue, platform, and experimental unit.

## Dataset audit

**GSE42613** contains processed, two-color Agilent data for three human neonatal dermal fibroblast cell lines. Cy5 represents miR-29b mimic, and Cy3 represents negative control. GEO provides 10,963-probe log2 Cy5/Cy3 tables. Its design identifies one sample measured twice for labeling and hybridization consistency. We averaged these two arrays within their cell line and report three line-level values. The cell lines are not cEDS models.

**GSE18651** contains nine Affymetrix GPL6244 arrays from IMR-90 human fetal lung fibroblasts. GEO identifies three cultures each for scrambled control, 50 nM knockdown, and 100 nM knockdown. GEO reports Expression Console RMA log2 processing. The dataset is not a dermal or cEDS model. Repeated cultures of one cell line do not establish donor-level reproducibility.

Platform annotations directly map GSE42613 probes `A_23_P158593` and `A_23_P83818` to COL5A1, and `A_23_P10391` and `A_23_P33196` to COL5A2. The third annotated COL5A2 probe, `A_32_P218734`, has no processed value. GSE18651 maps one transcript cluster each to COL5A1 (`8159142`) and COL5A2 (`8057620`). These are direct array measurements, not inferred L1000 landmarks.

No expression matrices were pooled across studies. The pre-analysis [plan](mir29-dataset-crosscheck-plan.md) fixed targets, context genes, contrasts, aggregation, and decision limits before target values were inspected. The [analysis script](../scripts/analyze_mir29_datasets.py) uses Python standard-library modules only.

## Impact on hypotheses and priorities

- **H6:** The results support a testable RNA-level miR-29 repression mechanism in non-cEDS fibroblasts. They do not show intact-allele output, assembled secretion, or functional restoration. H6 remains untested.
- **H7:** GSE42613 provides opposite-perturbation directional support in dermal fibroblasts, not an independent inhibitor replication. The donor-resolved inhibitor question remains unresolved. H7 remains exploratory.
- **H8:** These results do not identify an endogenous COL5A1 binding site or test site protection. H8 remains conditional and untested.
- No drug shortlist or candidate ranking follows. No track scores change. Issue #36 remains blocked on cells, assays, laboratory resources, and expert review.

## Reproducibility

Run from the repository root:

```sh
python3 scripts/analyze_mir29_datasets.py
python3 -m unittest discover -s tests -p 'test_analyze_mir29_datasets.py' -v
```

The script downloads missing GEO sample records, the GSE18651 series matrix, and GPL6480/GPL6244 annotations to ignored `data/geo/`. It records URLs, retrieval times, sizes, and checksums. Existing files are reused. The analysis outputs do not redistribute source data.

Inputs were retrieved from NCBI GEO on 2026-12-02. Sources: [GSE42613](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE42613), [GSE18651](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE18651), [GPL6480](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL6480), [GPL6244](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL6244), and the primary [Suh et al. study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3924601/). The datasets and primary study were checked directly. No public raw data were needed for this descriptive analysis.

## Review and limitations

An independent AI reviewer re-parsed the GEO sample tables and annotations, reproduced probe mappings and values, and confirmed the technical-duplicate handling. No material scientific or computational errors were found. The reviewer did not validate raw arrays or assay performance. This review is not qualified specialist assessment. The reviewer also noted that file modification times do not prove retrieval dates. The script now preserves prior retrieval times only when input hashes match.

The analysis uses submitted processed values and current GEO platform annotations. Probe specificity and underlying raw arrays were not independently validated. Sample numbers are small, and culture or cell-line replication does not substitute for donor replication. Neither dataset includes cEDS cells or functional collagen V endpoints. Specialist review remains necessary before experimental protocol adoption or efficacy claims.

The inputs are public GEO records and annotations. They are not redistributed. The project's broader data-use policy notes that submitters may assert rights; verify those terms before redistribution. See the [NCBI policy](https://www.ncbi.nlm.nih.gov/home/about/policies/).
