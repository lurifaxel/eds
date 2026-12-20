# miR-29 seed-site content of collagen 3' UTRs

Issues: #70, bearing on #39 and #75
Status: provisional, pending independent review
Date: 2026-12-20
Scope: human reference sequence only. No patient data, no restricted material, no dependence on the privately shared miR-CLIP workbook.

## Question and why it was asked

Issue #70 asks whether COL5A1 is a plausible miR-29 target in human dermal fibroblasts. The premise carried from #39 was an apparent asymmetry: COL5A2 a miR-29 target, COL5A1 not.

The miR-CLIP workbook obtained for #70 cannot settle it. Its re-analysis (summarised on the issue; held in local gitignored storage) shows one sequencing library per condition, an adjusted p-value near 0.96 on essentially all 14,133 rows, 13 input reads behind the COL5A1 row, and two defensible normalisations that rank COL5A1 and COL5A2 in opposite orders.

This analysis answers a weaker question that public sequence can answer alone: **how does COL5A1's 3' UTR seed-site content compare with the other fibrillar collagens?** It does not establish targeting, which requires measurement.

## Relationship to existing work

`research/col5a1-mir29-transcript-map.md` (issue #75, 2026-12-03) already mapped COL5A1's 3' UTR sites against Ensembl 108 and RefSeq, recorded as E127: five canonical sites at UTR positions 553, 1039, 1079, 1413 and 1794. **This analysis reproduces that map exactly, position for position and class for class, from a separate code path**, and the test suite asserts it. The COL5A1 site positions are therefore not new here; they are independently confirmed.

What is new is the cross-gene comparison, and the coding-sequence artefact in result 2.

## Method

`scripts/analyze_issue70_mir29_seed_sites.py` reads the complete RefSeq mRNA of each gene from `research/issue-70-mir29-seed-sites/refseq-mrna.fasta`, whose headers carry the CDS coordinates, so the 5' UTR / CDS / 3' UTR partition is reproducible from the committed file alone. Output: `research/issue-70-mir29-seed-sites.json`. Tests: `tests/test_analyze_issue70_mir29_seed_sites.py`, 14 tests, including byte-identical regeneration.

Seed classes follow the standard definitions for hsa-miR-29a-3p, whose mature sequence `UAGCACCAUCUGAAAUCGGUUA` the tests verify against the committed precursor NR_029503.1, so the site strings are derived from primary sequence rather than asserted. Seed nucleotides 2-8 are `AGCACCA`:

| Class | Target site | Pairs |
|---|---|---|
| 6mer | `GGTGCT` | miRNA positions 2-7 |
| 7mer-A1 | `GGTGCTA` | 2-7 plus the A opposite position 1 |
| 7mer-m8 | `TGGTGCT` | positions 2-8 |
| 8mer | `TGGTGCTA` | 2-8 plus the A opposite position 1 |

These classes nest: every 8mer is also a 7mer-m8 and a 6mer match. Counts below are **de-overlapped**, each position assigned to its strongest class, as in the #75 map. Raw per-motif counts are also in the JSON and should not be added together.

Accessions, retrieved 2026-12-20 via NCBI E-utilities: COL5A1 NM_000093.5, COL5A2 NM_000393.5, COL1A1 NM_000088.4, COL1A2 NM_000089.4, COL3A1 NM_000090.4.

## Result 1: COL5A1 outranks COL5A2, but is unremarkable against the other collagens

| Gene | 3' UTR (nt) | 8mer | 7mer-m8 | 7mer-A1 | 6mer | Total | 7mer-m8 or stronger | Sites per kb |
|---|---|---|---|---|---|---|---|---|
| **COL5A1** | 2540 | 2 | 2 | 0 | 1 | **5** | **4** | 1.97 |
| COL5A2 | 2172 | 1 | 0 | 1 | 0 | 2 | 1 | 0.92 |
| COL1A1 | 1401 | 1 | 0 | 2 | 0 | 3 | 1 | 2.14 |
| COL1A2 | 834 | 1 | 0 | 1 | 1 | 3 | 1 | **3.60** |
| COL3A1 | 972 | 2 | 0 | 0 | 1 | 3 | 2 | 3.09 |

COL5A1 has the most sites in absolute terms and the most of the strong classes: four sites of 7mer-m8 or better, against one each for COL5A2, COL1A1 and COL1A2 and two for COL3A1. Two of its sites lie 40 nucleotides apart (1039 and 1079), within the spacing at which neighbouring sites are generally reported to act cooperatively.

**But COL5A1's 3' UTR is also the longest, and per kilobase it is only third of five.** COL1A2 and COL3A1 are denser. The test suite asserts this, so the report cannot drift into claiming COL5A1 is exceptional. The defensible statement is narrower than the absolute counts suggest:

> On reference sequence, COL5A1 carries more and stronger canonical miR-29 sites than COL5A2, on both count and density. It is not distinguished from COL1A1, COL1A2 or COL3A1 once UTR length is taken into account.

The asymmetry this issue was founded on — COL5A2 a target, COL5A1 not — has no support in the reference sequence either. If anything the sequence points the other way, and COL5A2 is the weakest of the five on both measures.

A crude null is in the JSON: how often each string would occur by chance in a window of that length and base composition. Every observed count exceeds its expectation, which says only that no gene here is depleted of the motif. It controls for nothing else and is not a test.

## Result 2: transcript-wide motif counts are a codon artefact, not evidence

Counting the 7mer-m8 string across whole transcripts instead of 3' UTRs inflates the collagens dramatically, and the inflation is spurious.

| Gene | 7mer-m8 in 3' UTR | in CDS | in full mRNA |
|---|---|---|---|
| COL5A1 | 4 | 0 | 4 |
| COL5A2 | 1 | 3 | 7 |
| COL1A1 | 1 | **24** | 25 |
| COL1A2 | 1 | **17** | 18 |
| COL3A1 | 2 | **12** | 15 |

(Raw overlapping counts, so the 3' UTR column exceeds the de-overlapped totals above.)

**All 56 coding-sequence matches across the five genes are in frame with the `GGTGCT` core starting a codon**, which spells Gly-Ala. Collagen triple-helical domains are Gly-X-Y repeats, so glycine followed by alanine produces `GGTGCT` as a matter of codon usage. The tests assert this with no out-of-frame match permitted, so the claim breaks if the input changes.

A microRNA does not act through coding sequence in the canonical way, and these are not seed sites. Any motif tally whose window includes collagen CDS is measuring how often alanine follows glycine in the helix. Note the direction of the error: it rewards exactly the genes with the longest helical domains, which are the ones a collagen study would most want to see enriched. It also explains why COL5A1 looks poor on transcript-wide counts and strong on 3' UTR counts; its coding sequence contributes none.

## A discrepancy we cannot resolve

The shared workbook's curated tab reports motif columns for fifteen genes and gives COL5A2 a count of 18 on the bare `TGGTGCT` string. That is reproducible from neither the COL5A2 3' UTR (1) nor the full mRNA (7), so the counting window must be something else, plausibly genomic sequence including introns, or a pooled isoform set. We have not asked, and we do not guess. Until the window is known those columns and the counts here are not comparable, and the workbook's motif columns should not be read as 3' UTR site counts.

COL5A1 is absent from that curated tab altogether, on an input-abundance cutoff of 50 normalised reads that COL5A1 falls below. That is a filter threshold, not a negative result, and should not be cited as evidence that COL5A1 lacks sites.

## What this does and does not establish

Establishes, from reference sequence: COL5A1's 3' UTR carries five canonical miR-29 sites, four of them 7mer-m8 or stronger, more and stronger than COL5A2's two; and the large transcript-wide motif counts reported for collagens are a Gly-Ala codon artefact. Independently confirms the #75 site map.

Does not establish: that miR-29 binds COL5A1 in any cell, that any site is occupied, that occupancy represses, or that repression changes collagen V output. Sequence presence is a necessary condition, not evidence of function. It also does not establish that COL5A1 is a preferentially regulated collagen; per kilobase it is not.

Not assessed, and each could remove a site from consideration: local AU content and site accessibility, position relative to the UTR ends, conservation across species, competing RNA-binding proteins, and whether the sites fall in the 3' UTR isoform actually expressed in dermal fibroblasts. Only canonical seed classes were counted; non-canonical and centred sites were not. The reference 3' UTR is not necessarily the expressed one, and a shorter dominant isoform would exclude the distal sites — #75 already found candidate skin cleavage positions that retain between one and all five.

## Next steps

1. Species conservation of the five COL5A1 sites, from public alignments. Cheap, and non-conservation would materially weaken the finding.
2. The dominant COL5A1 3' UTR isoform in dermal fibroblasts specifically, which #75 could not resolve from PolyASite skin aggregates.
3. Unresolved and requiring measurement, not sequence: whether miR-29 inhibition changes COL5A1 or COL5A2 output in fibroblasts. No such data exist publicly or in the shared material.

## Limitations

Single reference transcript per gene; #75 showed that the RefSeq variant-2 UTR is 15 nucleotides longer than the matching Ensembl model, so transcript-end detail is annotation-version sensitive. A zero-order composition null is a weak baseline. Only canonical seed classes counted. No conservation, accessibility, expression or isoform filter. No functional measurement of any kind. The claim that the fibroblast miR-CLIP data cannot separate COL5A1 from COL5A2 rests on a re-analysis held in local gitignored storage and summarised on the issue, not reproduced here.
