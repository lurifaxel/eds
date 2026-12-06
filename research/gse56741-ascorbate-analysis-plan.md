# GSE56741 ascorbate analysis protocol

Issue #135. The first protocol version was committed before probe summaries and treated pairing as unresolved. GEO filenames then revealed within-line pairing. This update was committed before fitting the inferential model. The RNA summaries had already been inspected, so inferential results are exploratory rather than a fully preregistered confirmatory analysis. Source data are public processed RMA expression values from human dermal fibroblasts, including healthy controls and Ullrich congenital muscular dystrophy (UCMD). This is not cEDS.

## Questions

1. Are COL5A1 and COL5A2 directly represented on GPL13667?
2. What are the probe-level ascorbate-associated expression patterns in each disease group?
3. Are patterns consistent across documented within-line pairs and the prespecified collagen comparator panel?

## Sample identity and design

Use GEO sample metadata and the CEL filenames in each sample's supplementary-file URL. These filenames explicitly encode apparent within-line pairs (`C1`–`C6`; `P1`–`P6`) and treatments (`AA`, `CTROL`). They support pairing independently of title suffixes. GEO provides no donor identifier field, so independence across line IDs cannot be verified. Verify treatment and disease against `Sample_characteristics_ch1` before analysis. The matrix contains 23 arrays: healthy C1–C4 and C6 pairs, unmatched healthy C7 untreated, and UCMD P1–P6 pairs. GEO descriptions flag both P4 arrays as excluded outliers and C7 as not analyzed in the publication. The paired model includes all 11 complete pairs; a sensitivity model excludes P4. Descriptive summaries report all samples and the unflagged subset, and report C7 separately. Do not silently drop or impute C7.

## Analysis

Map all exact gene-symbol probes from official GPL13667 annotation; verify presence in the matrix. Retain every mapped probe. For each probe and group, report each paired AA-minus-control expression difference, its mean, median, standard deviation, and range. Also report unpaired group summaries for all arrays and the publication-flagged subset. Report the unmatched healthy C7 separately. The inferential model uses limma robust empirical Bayes on complete pairs, with pair fixed effects and contrasts for healthy treatment, UCMD treatment, and UCMD-minus-healthy treatment interaction. Apply Benjamini-Hochberg correction across all matrix probes separately for each contrast and report moderated 95% confidence intervals. Repeat after excluding GEO-flagged P4. The fixed comparator panel is COL1A1, COL1A2, COL3A1, COL6A1, COL6A2, and COL6A3.

## Interpretation limits

The deposited values are already RMA processed; no raw CEL files are used. Expression is RNA abundance, not collagen secretion, assembly, fibril architecture, wound repair, or clinical benefit. UCMD is caused by COL6A gene defects and cannot establish cEDS response. Probe discordance is retained and described. The original paper reports six control and six UCMD lines, while the deposited GEO metadata exposes five healthy pairs plus unmatched C7, and six UCMD pairs with P4 flagged as excluded. This discrepancy limits correspondence to the paper's analyzed cohort.
