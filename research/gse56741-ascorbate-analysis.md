# GSE56741 ascorbate response in dermal fibroblasts

**Issue:** #135. **Status:** provisional pending independent review. **Scope:** processed public microarray data only; no cEDS cohort, raw CEL files, patient contact, or experimental work.

## Dataset and provenance

GSE56741 contains 23 human dermal-fibroblast arrays on GPL13667. GEO sample characteristics identify five healthy controls and six UCMD samples. The GEO sample supplementary filenames encode apparent within-line IDs and treatment labels, giving five healthy pairs (`C1`–`C4`, `C6`) and six UCMD pairs (`P1`–`P6`). GEO descriptions flag healthy untreated `C7` as not analyzed and both UCMD `P4` arrays as outliers excluded from the publication. GEO has no donor identifier field, so independence across line IDs cannot be verified. The remaining matrix is RMA processed, with 49,386 probes. The primary paper reports six control and six UCMD cell lines, creating a cohort-size discrepancy with GEO's five healthy pairs. No raw CEL archive was downloaded or reprocessed.

The deposited GPL13667 annotation directly maps four probes to COL5A1 and six to COL5A2. The fixed comparator panel maps COL1A1 (5), COL1A2 (6), COL3A1 (5), COL6A1 (6), COL6A2 (4), and COL6A3 (3) probes. All mapped probes are present in the expression matrix. Exact probe mappings and sample crosswalk are included in the output tables.

## Results

All COL5A1 and five of six COL5A2 probes have positive paired mean RNA differences in both groups. The UCMD COL5A2 probe `11752393_x_at` changes from +0.007 across all six pairs to -0.101 after excluding flagged P4. Healthy COL5A2 means range from +0.033 to +0.245; UCMD means range from +0.007 to +0.938 across all pairs.

Exploratory limma models use pair fixed effects and robust empirical Bayes moderation. They assume distinct line IDs represent independent biological units, which the public metadata does not verify. Conditional on that assumption, one COL5A1 probe (`11717273_at`) passes genome-wide correction in both groups using all pairs: UCMD +0.746 log2 units (95% CI +0.557 to +0.936; q=0.020) and healthy +0.455 (95% CI +0.248 to +0.663; q=0.037). No UCMD-versus-healthy treatment interaction passes genome-wide correction for any COL5A1 or COL5A2 probe. Excluding flagged P4, two COL5A1 probes pass correction in both groups: `11717273_at` (healthy +0.455, q=0.009; UCMD +0.679, q=0.012) and `11717274_s_at` (healthy +0.409, q=0.0065; UCMD +0.498, q=0.021). All four confidence intervals exclude zero. These probe-specific RNA findings do not establish altered collagen protein or function. Full target-panel estimates, intervals, raw p-values, and genome-wide adjusted values are in the results tables.

GEO-unflagged summaries exclude P4 and C7 as flagged. The unmatched C7 expression is reported separately. The model uses only complete pairs. These results are exploratory because target summaries were inspected before the inferential protocol update. The analysis does not reproduce the paper's full RankProd contrasts or validate its reported findings. The cohort-size discrepancy and lack of raw-array quality review further limit inference.

## Interpretation

GSE56741 is technically suitable for descriptive, paired gene-expression summaries in human dermal fibroblasts. COL5A1 and COL5A2 are directly measured rather than inferred. It cannot answer whether ascorbate restores collagen V protein, fibrillogenesis, matrix mechanics, wound healing, or cEDS outcomes. The disease group has COL6A1/2/3-related UCMD, not COL5A1 haploinsufficiency or dominant-negative cEDS. The positive RNA pattern is hypothesis-generating only and does not justify treatment recommendations or priority changes.

## Reproduction

Inputs are official NCBI GEO series matrix and GPL13667 annotation. SHA256 values and retrieval URLs are in `research/gse56741-results/manifest.json`; large source files remain ignored under `data/geo/GSE56741/`. The statistical run records R and limma versions plus model details in `limma_manifest.tsv`. Reproduce the analysis with:

```sh
python3 scripts/analyze_gse56741_ascorbate.py \
  --matrix data/geo/GSE56741/GSE56741_series_matrix.txt.gz \
  --gpl data/geo/GSE56741/GPL13667.txt \
  --out research/gse56741-results
Rscript scripts/analyze_gse56741_limma.R \
  data/geo/GSE56741/GSE56741_series_matrix.txt.gz \
  research/gse56741-results/sample_map.csv research/gse56741-results
python3 -m unittest tests/test_analyze_gse56741_ascorbate.py -v
```

The focused tests exercise sample counts, flags, probe maps, summaries, and inferential-output schema. The paper is open access under a Creative Commons Attribution license. The code only redistributes its own summaries and metadata-derived maps, not GEO source matrices or platform annotation. Registry sources S350–S352 and evidence E193 record provenance.

## Limitations and next work

- Filename pair IDs identify likely matched conditions, but independent biological donor status is not independently documented. The article does not explain ID format or reconcile five GEO healthy pairs with six reported control lines.
- GEO flags P4 as outlier; deposited RMA values cannot independently assess raw-array quality.
- Multiple probes may have different transcript coverage or cross-hybridization. The report retains all probes and does not choose a favored one.
- Transcript abundance does not establish type V collagen translation, secretion, heterotrimer assembly, fibril incorporation, or tissue function.
- A follow-up should consult the publication supplement and raw-array records only if resolving the sample-count mismatch would change interpretation. Any cEDS-relevant experiment requires a genetically characterized COL5A1 haploinsufficient fibroblast model and protein/matrix functional endpoints.

**Review:** independent review confirmed the design rank, reproduced both limma result tables, and passed all three focused tests. It identified an omitted P4-sensitivity probe result; the report now includes both significant COL5A1 probes. **Decision:** no advancement of T01 and no ascorbate candidate recommendation.
