# PXD010747: collagen V peak areas in fibroblasts

Checked 2026-12-02. This is an exploratory reanalysis, not a cEDS treatment study.

## Question and interpretation

Does PDGF-BB alone increase relative cell-lysate COL5A1 or COL5A2 peak-area signal in cultured dermal fibroblasts?

The testable prediction was higher protein signal under PDGF-BB than untreated controls. The competing explanation is no increase, or a cell-line-specific response that does not transfer to cEDS. The endpoint is cell-lysate peak area. It is not secreted, assembled, deposited, or functional collagen V.

## Verified dataset

[Carne et al.](https://doi.org/10.1074/mcp.RA118.001140) studied BJ human skin fibroblasts using DIA/SWATH mass spectrometry. The design included untreated control, PDGF-BB alone, DTT alone, and combined PDGF-BB plus DTT. Cells received PDGF-BB for 24 hours; DTT was added for the final six hours.

The publication reports three biological cultures and three technical LC-MS runs per condition. The deposited [PRIDE project PXD010747](https://www.ebi.ac.uk/pride/archive/projects/PXD010747) contains peak-area files. Both COL5A1 (P20908; three peptide matches) and COL5A2 (P05997; four matches) appear in `ProteinPeakareas.csv`. The publication's collagen table reports COL5A2 among DTT-responsive proteins, but does not list COL5A1 as meeting its stated threshold.

## Reproducible descriptive analysis

The reanalysis was exploratory and post hoc. It divided included peak areas by each sample's total, averaged technical runs within each biological culture, then calculated descriptive group means. Included-area totals range from 3,000,355,375.452 to 3,000,355,375.593. This suggests prior area normalization; the extra scaling is nearly a no-op. The denominator includes the `[ RT-Cal protein ]` calibration spike, which represents 0.96% to 10.72% of each total. These are relative peak-area fractions, not absolute or per-cell protein measurements. Replicate indices across conditions were not treated as matched pairs. No hypothesis tests or p-values were calculated.

| Protein | PDGF-BB only / untreated | log2 ratio | DTT / untreated | PDGF-BB plus DTT / PDGF-BB |
| --- | ---: | ---: | ---: | ---: |
| COL5A1 | 0.953 | -0.069 | 0.686 | 0.688 |
| COL5A2 | 0.834 | -0.262 | 0.638 | 0.758 |

The table gives ratios of group-mean peak-area fractions. Neither protein had a higher mean under PDGF-BB alone. Culture-level ranges show substantial variation: COL5A1 control 6.90×10⁻⁵–9.70×10⁻⁵ and PDGF 5.63×10⁻⁵–1.02×10⁻⁴; COL5A2 control 4.00×10⁻⁵–4.75×10⁻⁵ and PDGF 2.25×10⁻⁵–4.53×10⁻⁵. Three cultures from one line cannot exclude an increase or estimate between-donor effects.

The DTT ratios reproduce the publication's COL5A2 ratios after rounding: 0.64 for DTT versus untreated, and 0.76 for PDGF-BB plus DTT versus PDGF-BB alone. This is a calculation check, not independent biological replication.

The deposited file describes three biological cultures, but all cultures are from one fibroblast line. The publication describes biological and technical replicates but does not clearly state whether technical runs were aggregated before its t-tests. This reanalysis avoids that ambiguity by aggregating within culture and making no inferential claim.

## Decision relevance and limitations

This dataset directly measures cell-lysate protein peak areas and adds a protein-level check beyond transcript-only evidence. It does not show that PDGF-BB increases collagen V in normal fibroblasts. Its PDGF-only mean ratios were below one for both measured chains.

The result is not proof of suppression. It has only three biological cultures from one non-EDS line, and the report gives no inferential analysis for the PDGF-only contrast. It reports relative peak areas, not absolute or per-cell abundance. The dataset measured cell lysates. It did not quantify secreted heterotrimer, matrix deposition, fibril assembly, or mechanical function. DTT is a potent reductive stressor, not a candidate therapy.

Therefore, retain PDGF-BB only as a conditional research comparator. Do not rank it as a collagen V-restoration candidate based on RNA changes or wound endpoints alone. A donor-resolved cEDS assay remains necessary to assess cell-associated protein, secreted assembled collagen V, and matrix function.

## Provenance and reproduction

- PRIDE project: [PXD010747](https://www.ebi.ac.uk/pride/archive/projects/PXD010747).
- Input: `ProteinPeakareas.csv`, 2,089,058 bytes.
- PRIDE SHA-1: `4582a7bc836d8671b8aa72d880f8c95228c0c2dc`.
- Downloaded input SHA-256: `6e5ae75f83ba04a2d606f37e1523b5cf749963199adfa28b3a85e8ad04a73e49`.
- Download command: `curl -fsSL 'https://ftp.pride.ebi.ac.uk/pride/data/archive/2019/03/PXD010747/ProteinPeakareas.csv' -o ProteinPeakareas.csv`.
- Verify SHA-256 with `shasum -a 256 ProteinPeakareas.csv`.
- Reproduce with `python3 scripts/analyze_pxd010747.py /path/to/ProteinPeakareas.csv`.
- No raw data were committed. The PRIDE API response did not specify a reuse license; check terms before redistribution.

## Review

The configured AI reviewer independently checked the source, checksum, mapping, and calculations. Its requested clarifications on normalization and culture-level variation are incorporated. Instrument metadata and peptide chromatograms were not independently checked. Qualified human review remains pending.
