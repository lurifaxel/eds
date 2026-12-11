# Issue #168 analysis plan

## Question and decision

Estimate whether COL5A1 and COL5A2 RNA within source-labeled fibroblasts changes from intact skin to day 7 wounds in each of three healthy donors. Separately report how the fibroblast fraction changes. This is a timing reference only, not a cEDS or treatment model.

## Frozen scope and panel

- Primary comparison: donor-matched day 7 versus intact skin for each of the three GEO-described donors.
- Secondary: after the primary barcode, count-scale, and gene-panel checks passed, day 1 and day 30 were retained as descriptive paired contrasts using the same fixed panel and normalization.
- Primary targets: COL5A1 and COL5A2.
- Fixed context panel: COL1A1, COL3A1, FN1, POSTN, DCN, LUM, and PDGFRA. These provide limited matrix and fibroblast-context checks, not candidate-selection targets.
- No additional genes or gene sets will be selected after viewing target results.

## Units, labels, and filters

- Donor is the independent unit. The three donors are paired across time, but the sample size is descriptive and insufficient for reliable population inference.
- Cells are subsamples, not independent replicates.
- Use only public processed per-GSM count matrices and official GEO cell metadata. Do not access EGA raw reads, spatial data, or other controlled records.
- Map sample IDs by GEO GSM records and verify matrix barcode prefixes against the metadata `orig.ident` field. Map donor and time independently from both records.
- Use `newMainCellTypes == Fibroblast` and `Doublet == Singlet` for within-fibroblast summaries. Retain the source's cell-type labels without reclustering.
- For each sample, compute within-fibroblast library-size CPM from summed raw counts across all genes in the selected fibroblast cells. Report fibroblast sampling fraction separately as selected fibroblast cells divided by all singlet cells in that sample.

## Summaries and interpretation

- Report target and fixed-panel CPM by donor and stage, paired day-7/intact ratios, and secondary day-1/intact and day-30/intact ratios. Summarize ratios with the geometric mean and range across three donors. Add a pseudocount of 0.5 to gene counts before ratios; disclose it.
- Report cell counts and fibroblast fractions per sample. These fractions reflect cell recovery and annotation, not unbiased tissue composition.
- Do not calculate cell-level p-values, pooled significance, or a treatment score. No gene-expression change establishes collagen V protein, assembly, deposition, fibrillogenesis, or tissue function.
- The key comparison is within fibroblasts, distinct from sample-composition changes. Donor count, biopsy location, wound context, dissociation, capture, and annotation remain possible limitations.

## Validation and provenance

- Confirm each archive's listed byte size and ZIP CRC before parsing. Confirm feature identifiers, raw count scale, barcode uniqueness, metadata join completeness, and target-gene presence.
- Record source URLs, access date, file sizes, and SHA-256 values locally. Keep source files and sample/cell-level outputs under ignored `data/` paths. Commit only aggregate results and code.
- Stop if sample identities, annotation joins, count scale, or source-use conditions cannot be verified.

## Decision threshold

Retain day 7 as a useful normal reference only if the paired target estimates are reproducible from the verified counts and labels. Do not infer a cEDS wound stage, intervention, or expected direction of rescue from this healthy cohort.
