# GSE56741 ascorbate response in dermal fibroblasts

**Issue:** #135. **Status:** provisional pending independent review. **Scope:** processed public microarray data only; no cEDS cohort, raw CEL files, patient contact, or experimental work.

## Dataset and provenance

GSE56741 contains 23 human dermal-fibroblast arrays on GPL13667. GEO sample characteristics identify five healthy controls and six UCMD samples. The GEO sample supplementary filenames encode within-line IDs and treatment labels, giving five healthy pairs (`C1`–`C4`, `C6`) and six UCMD pairs (`P1`–`P6`). GEO descriptions flag healthy untreated `C7` as not analyzed and both UCMD `P4` arrays as outliers excluded from the publication. The remaining matrix is RMA processed, with 49,386 probes. The primary paper reports six control and six UCMD cell lines, creating a cohort-size discrepancy with GEO's five healthy labels. No raw CEL archive was downloaded or reprocessed.

The deposited GPL13667 annotation directly maps four probes to COL5A1 and six to COL5A2. The fixed comparator panel maps COL1A1 (5), COL1A2 (6), COL3A1 (5), COL6A1 (6), COL6A2 (4), and COL6A3 (3) probes. All mapped probes are present in the expression matrix. Exact probe mappings and sample crosswalk are included in the output tables.

## Results

The descriptive paired ascorbate-minus-control differences are positive for every COL5A1 probe in both healthy and UCMD fibroblasts. They are also positive for five of six COL5A2 probes in both groups. The remaining UCMD COL5A2 probe (`11752393_x_at`) has a small positive mean across all six pairs (+0.007 log2 units) but a negative mean after excluding GEO-flagged P4 (-0.101). Healthy paired means range from +0.033 to +0.245 across COL5A2 probes. UCMD means range from +0.007 to +0.938 across all six pairs. These are probe-level RNA measurements, not estimates of secreted or functional collagen.

The analysis does not reproduce the paper's full RankProd contrasts or test a disease-by-treatment interaction. It reports no p-values or adjusted values. The P4 sensitivity illustrates how a small cohort and probe differences can alter apparent direction. The GEO-to-publication cohort discrepancy and lack of raw-array quality review further limit inference.

## Interpretation

GSE56741 is technically suitable for descriptive, paired gene-expression summaries in human dermal fibroblasts. COL5A1 and COL5A2 are directly measured rather than inferred. It cannot answer whether ascorbate restores collagen V protein, fibrillogenesis, matrix mechanics, wound healing, or cEDS outcomes. The disease group has COL6A1/2/3-related UCMD, not COL5A1 haploinsufficiency or dominant-negative cEDS. The positive RNA pattern is hypothesis-generating only and does not justify treatment recommendations or priority changes.

## Reproduction

Inputs are official NCBI GEO series matrix and GPL13667 annotation. SHA256 values and retrieval URLs are in `research/gse56741-results/manifest.json`; large source files remain ignored under `data/geo/GSE56741/`. The focused test exercises sample counts, flags, probe maps, and descriptive-only output. The paper is open access under a Creative Commons Attribution license. The code only redistributes its own summaries and metadata-derived maps, not GEO source matrices or platform annotation. Registry sources S350–S352 and evidence E193 record provenance.

## Limitations and next work

- Filename pair IDs are explicit GEO metadata, but the article does not explain the ID format or reconcile five GEO healthy pairs with six reported control lines.
- GEO flags P4 as outlier; deposited RMA values cannot independently assess raw-array quality.
- Multiple probes may have different transcript coverage or cross-hybridization. The report retains all probes and does not choose a favored one.
- Transcript abundance does not establish type V collagen translation, secretion, heterotrimer assembly, fibril incorporation, or tissue function.
- A follow-up should consult the publication supplement and raw-array records only if resolving the sample-count mismatch would change interpretation. Any cEDS-relevant experiment requires a genetically characterized COL5A1 haploinsufficient fibroblast model and protein/matrix functional endpoints.

**Review:** pending independent critical review. **Decision:** no advancement of T01 and no ascorbate candidate recommendation.
