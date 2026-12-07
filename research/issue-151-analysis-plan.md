# Frozen analysis plan: GSE320602 tissue-origin comparison

## Question and interpretation

Does fibroblast tissue origin associate with baseline COL5A1 or COL5A2 RNA differences relative to other matrix transcripts?
This analysis tests context dependence in normal fibroblasts, not cEDS biology, intervention response, or functional collagen V.

## Sources and provenance

- GEO series: [GSE320602](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE320602).
- Deposited matrix: `GSE320602_fb_raw_counts_all_samples.txt.gz`; gene-level integer counts, GRCh38, Ensembl 85.
- Verified compressed matrix SHA-256: `68506284088fa89fc23bb9bfd78dddfedd918455689f41514d409d2d95fa903b`.
- Primary study: Budden et al., 2026, PMID 42045479, DOI [10.1038/s42255-026-01514-y](https://doi.org/10.1038/s42255-026-01514-y).
- GEO SOFT metadata map matrix columns to tissue, cell-line number, GSM, BioSample, and SRA records.
- Downloaded source files and sample-level data stay in ignored local storage.
- Public availability is verified. This analysis redistributes no raw or sample-level data.
- NCBI GEO permits public access but notes submitter rights may apply; no separate data license was identified.

## Sample units and exclusions

GEO describes three dermal, three oral, and three lung fibroblast cell lines, with two libraries per line.
The article describes three independent cell lines per tissue and serum-free culture for 72 hours before RNA extraction.
GEO calls the paired libraries replicates, but neither source establishes their technical or biological replicate type.
The tissue groups have no documented matched donors, donor identifiers, age, or sex.
Use each named cell line as one analysis unit, giving three units per tissue.
Normalize libraries separately, then average the two log-expression values within each cell line.
Do not treat the paired libraries or similarly numbered lines across tissues as independent matched samples.
No samples are excluded unless source mapping, counts, or target annotations fail validation.

## Fixed genes and contrasts

Primary targets are COL5A1 and COL5A2.
Fibrillar-collagen comparators are COL1A1, COL1A2, and COL3A1.
The fixed ECM context panel is DCN, LUM, and FN1.
Use only directly mapped Ensembl 85 gene rows; do not infer missing targets.
Primary contrasts are dermal minus oral and dermal minus lung, separately.
The sample labels do not establish matched donors, so contrasts are unpaired at cell-line level.

## Analysis and decision rules

Use edgeR TMM normalization, followed by log2 CPM with prior count 2.
Average normalized log2 CPM across the two libraries within each cell line.
For each fixed gene and contrast, report group means, the mean log2 difference, and a Welch 95% confidence interval.
Report all nine cell-line values locally; commit only aggregate summaries and omit sample-level values.
For each target and contrast, count the nine possible unpaired cell-line comparisons aligned with the group-mean direction.
Call line-level directions fully separated only when all nine comparisons agree; otherwise report the count without inference.
Do not use p-values or claim equivalence with three cell lines per group.
The prespecified 20% descriptive relevance threshold is absolute log2 fold change 0.263.
A collagen V shift is directionally consistent only when the target's point estimate crosses that threshold in the same direction for both contrasts.
Describe target selectivity against the median absolute effect of the three fibrillar-collagen comparators.
This comparator rule is descriptive and is not a statistical interaction test.
The pattern fails to support a consistent shift if either target reverses direction across contrasts or remains below threshold.
Threshold failure does not establish equivalence or exclude smaller differences.

## Validation and stop rules

Validate source checksum, dimensions, non-negative integer counts, unique gene rows, sample labels, and required target mappings.
The production run must match the pinned count-matrix SHA-256; synthetic tests explicitly bypass that source pin.
Test aggregation, contrast direction, Welch interval calculations, source-checksum rejection, and local-only sample output.
Stop if line mapping, target mapping, or independent cell-line units cannot be verified.
Do not extend the gene panel after viewing effects.
Record null, discordant, and technically unresolved results.
Require independent critical review before integrating scientific conclusions.
