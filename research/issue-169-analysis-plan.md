# Issue #169 analysis plan

## Question and decision

Determine whether the public PXD052154 processed proteomics data provide direct, interpretable COL5A1 and COL5A2 chain measurements for day 7 versus baseline in healthy human wound tissue. Retain the protein reference only if sample mapping, channel design, batch handling, and chain-specific quantification support a reproducible donor-level descriptive comparison.

This plan is frozen before inspecting target or comparator effects. It does not test cEDS, treatment, collagen V assembly, or tissue function.

## Fixed proteins and comparisons

- Primary targets: COL5A1 and COL5A2.
- Fixed fibrillar-collagen context panel: COL1A1, COL1A2, and COL3A1.
- No proteins will be added after target results are inspected.
- Primary contrast: day 7 versus day 0, paired by donor where the processed measurement scale and TMT reference design permit.
- Secondary contrast: day 1 versus day 0, under the same rules.
- Report target detection, peptide/protein-group evidence, missingness, and donor-level ratios only when the input values and normalization support them.
- Do not infer selectivity from a small context panel or treat this panel as a normalization set.

## Sample units and study design

- Donor is the independent unit. The paper describes 14 donors with D0, D1, and D7 biopsies.
- The D1 and D7 biopsies are from different wounds created on the same donor; matching is by donor, not by lesion.
- TMT channels, fractions, peptide observations, and technical repeats are not independent biological replicates.
- Verify donor, time, channel, batch, and reference-channel maps from the processed workbook, source article/supplement, and SDRF before calculating any contrast.
- Stop if channel-to-sample identities or the scaling/reference strategy cannot be independently established.

## Quantification and interpretation gates

1. Verify official PRIDE project identity, declared license, file names, byte sizes, and SHA-256 checksums. Download only the processed workbook, SDRF, and checksum file; do not download raw spectra.
2. Verify workbook sheets and fields, sample/channel mapping, TMT batch layout, reference-channel handling, and whether values are reporter intensities, normalized abundance, or derived fold changes.
3. Freeze and inspect the reported accession/sequence/protein-group mapping for the five proteins. Classify COL5A1 or COL5A2 as chain-specific only when peptide evidence distinguishes the chain; shared or ambiguous groups do not count as direct chain-specific detection.
4. If donor-matched comparable values exist, calculate per-donor log2 D7/D0 and D1/D0 ratios using the documented reference and batch correction. Report individual donor ratios, geometric mean, range, and detection/missingness. Do not treat technical channels, fractions, or repeated table entries as independent donors.
5. If the necessary sample-level inputs are absent, reproduce only the published table summaries and label them as table-read rather than recalculated. Do not reconstruct unavailable values from plots.
6. Do not add inferential tests unless the verified design and sample-level data support them; this is a bounded reference audit, not a population-effect claim.

## Interpretation limits

This is full-thickness skin containing multiple cell types from aged healthy donors. Bulk abundance cannot identify fibroblast-specific production, secretion, deposition, mature fibril assembly, fibril architecture, mechanical function, or response in cEDS. Day 0 skin and day 1/day 7 wound-edge biopsies also differ in tissue composition. The separate-wound design permits donor-level but not lesion-level pairing. TMT batch correction and reference-channel details may constrain absolute comparability.

Enrichment or protein abundance alone does not establish a collagen V binding, assembly, or functional mechanism. No therapeutic candidate or experiment priority will advance from this dataset alone.

## Provenance and reproducibility

Record official URLs, access date, declared license, file sizes, source checksums, software versions, and all transformations. Keep source files and sample-level values under ignored `data/issue-169-human-wound-proteomics/`. Commit only code and aggregate findings. Preserve unavailable or ambiguous evidence as a negative feasibility result.

## Decision threshold

Retain PXD052154 as a useful healthy protein-timing comparator only if both target chains have interpretable chain-specific evidence and a verified donor/time/channel comparison. Otherwise report exactly what is detected or published and identify the single missing metadata or quantification item most likely to change the decision. No candidate advances.
