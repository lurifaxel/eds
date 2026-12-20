# miR-29 seed-site content of collagen 3' UTRs

Issues: #70, bearing on #39 and #75. Hypothesis H8.
Status: provisional. One round of independent critical review complete; its findings are incorporated below.
Date: 2026-12-20
Scope: human public reference sequence only. No patient data. No result here depends on the privately shared miR-CLIP workbook; two of its figures are named in one section solely to record that they cannot be reconciled with public sequence.

## Question and why it was asked

Issue #70 asks whether COL5A1 is a plausible miR-29 target in human dermal fibroblasts. The premise carried from #39 was an apparent asymmetry: COL5A2 a miR-29 target, COL5A1 not.

The miR-CLIP workbook obtained for #70 cannot settle it. Its re-analysis, summarised on the issue and held in local gitignored storage, found a single sequencing library per condition, an adjusted p-value that is essentially constant across the whole dataset, a very low input read count behind the COL5A1 row, and two defensible normalisations that rank COL5A1 and COL5A2 in opposite orders. Figures are deliberately not quoted: the workbook is unpublished, its permitted use is not agreed, and this repository is public.

This analysis answers a weaker question that public sequence can answer alone: **how does COL5A1's 3' UTR seed-site content compare with the other fibrillar collagens?** It does not establish targeting, which requires measurement.

## Relationship to existing work

`research/col5a1-mir29-transcript-map.md` (issue #75, 2026-12-03) already mapped COL5A1's 3' UTR sites against Ensembl 108 and RefSeq, recorded as E127: five canonical sites at UTR positions 553, 1039, 1079, 1413 and 1794. This analysis lands on the same five positions and classes from a separate implementation, and the test suite pins that.

This is a re-implementation check, not independent confirmation: the input is the same RefSeq record, the seed definitions are the same (S214, S215), and the de-overlap convention is the same, so agreement rules out a coding error in the earlier script and nothing more. The COL5A1 site positions are not new here. What is new is the cross-gene comparison and the coding-sequence artefact in result 2.

## Method

`scripts/analyze_issue70_mir29_seed_sites.py` reads the complete RefSeq mRNA of each gene from `research/issue-70-mir29-seed-sites/refseq-mrna.fasta`, whose headers carry the CDS coordinates, so the 5' UTR / CDS / 3' UTR partition is reproducible from the committed file alone.

- Command: `python3 scripts/analyze_issue70_mir29_seed_sites.py`
- Python 3.13.18, standard library only
- Output: `research/issue-70-mir29-seed-sites.json`
- `refseq-mrna.fasta` sha256 `3d6160c5ca8e012433f2be34f6b71357bd7c93c556903d121362f2722b45b43f`
- `mir29a-precursor.fasta` sha256 `af4dc55067a7bd83311f982429c6b07a805d5e3cc23277c65e9be20671012b21`
- Tests: `tests/test_analyze_issue70_mir29_seed_sites.py`, 19 tests, including byte-identical regeneration of the JSON

Site classes follow the TargetScan canonical definitions (S215) for the miR-29 family. The mature miR-29a-3p sequence `UAGCACCAUCUGAAAUCGGUUA` (S214) is verified by the tests against the committed precursor NR_029503.1 (S534), so the site strings are derived from primary database sequence rather than asserted. Seed nucleotides 2-8 are `AGCACCA`; miR-29b-3p and miR-29c-3p share those nucleotides, so the strings apply to the whole family and this analysis does not distinguish between its members.

| Class | Target site | Pairing |
|---|---|---|
| 6mer | `GGTGCT` | miRNA positions 2-7 |
| 7mer-A1 | `GGTGCTA` | 2-7, plus an A opposite position 1 |
| 7mer-m8 | `TGGTGCT` | positions 2-8 |
| 8mer | `TGGTGCTA` | 2-8, plus an A opposite position 1 |

The t1 A is not a Watson-Crick pair. It is read by a pocket in the Argonaute MID domain and contributes regardless of the miRNA's own first nucleotide (S215); it is listed above for completeness, not as base pairing.

These classes nest: every 8mer is also a 7mer-m8 and a 6mer match. Counts below are **de-overlapped**, each position assigned to its strongest class, as in the #75 map. Raw per-motif counts are also in the JSON and must not be added together.

Accessions, retrieved 2026-12-20 via NCBI E-utilities: COL5A1 NM_000093.5 (S217), COL5A2 NM_000393.5 (S530), COL1A1 NM_000088.4 (S531), COL1A2 NM_000089.4 (S532), COL3A1 NM_000090.4 (S533).

## Result 1: COL5A1 carries more sites than COL5A2, and the difference is not significant

| Gene | 3' UTR (nt) | 8mer | 7mer-m8 | 7mer-A1 | 6mer | Total | 7mer-m8 or stronger | Sites per kb | Strong sites per kb |
|---|---|---|---|---|---|---|---|---|---|
| **COL5A1** | 2540 | 2 | 2 | 0 | 1 | **5** | **4** | 1.97 | 1.57 |
| COL5A2 | 2172 | 1 | 0 | 1 | 0 | 2 | 1 | 0.92 | 0.46 |
| COL1A1 | 1401 | 1 | 0 | 2 | 0 | 3 | 1 | 2.14 | 0.71 |
| COL1A2 | 834 | 1 | 0 | 1 | 1 | 3 | 1 | **3.60** | 1.20 |
| COL3A1 | 972 | 2 | 0 | 0 | 1 | 3 | 2 | 3.09 | **2.06** |

**COL5A1 is fourth of five on sites per kilobase. COL1A2, COL3A1 and COL1A1 are all denser.** Its 3' UTR is the longest of the five, which is most of why it leads on absolute count. The test suite pins that rank, and the composition of the list above it, so the prose cannot drift back toward claiming COL5A1 is exceptional. The metric choice does work in both directions: on strong sites per kilobase COL5A1 is second, behind COL3A1, and its five-site total includes a lone 6mer at position 553, a class of marginal efficacy.

**The COL5A1-versus-COL5A2 difference is not distinguishable from chance.** Conditional on the seven sites across the two UTRs, and taking a site as equally likely per nucleotide, COL5A1's expected share is 0.539 and P(X ≥ 5) = 0.295. The script computes this and a test requires it to stay above 0.05, so the comparison carries its own uncertainty wherever it is read. Five against two is a difference in a handful of events, and a handful of events is not a result.

What survives, stated at the strength the data allow:

> Reference sequence provides **no support** for the asserted COL5A2-over-COL5A1 asymmetry. COL5A1 carries canonical miR-29 sites in its 3' UTR, four of them 7mer-m8 or stronger. It does not establish the reverse asymmetry, and it does not distinguish COL5A1 from COL1A1, COL1A2 or COL3A1 on site density.

A crude null is in the JSON: how often each string would occur by chance in a window of that length and base composition. Every observed count exceeds its expectation, which says only that no gene here is depleted of the motif. It controls for nothing else and is not a test.

Two of COL5A1's sites lie 40 nucleotides apart, start to start, at positions 1039 and 1079, leaving a 33-nucleotide gap between them. This is noted as a positional fact only. Whether such spacing produces cooperative repression is a measured functional property that this analysis does not address and that no source is cited for here.

## Result 2: coding-sequence motif matches in collagens are a codon artefact

Counting the 7mer-m8 string across whole transcripts instead of 3' UTRs inflates the collagens, and most of the inflation is spurious. Raw overlapping counts, which exceed the de-overlapped 7mer-m8 counts of result 1:

| Gene | 5' UTR | CDS | 3' UTR | Full mRNA |
|---|---|---|---|---|
| COL5A1 | 0 | 0 | 4 | 4 |
| COL5A2 | **3** | 3 | 1 | 7 |
| COL1A1 | 0 | **24** | 1 | 25 |
| COL1A2 | 0 | **17** | 1 | 18 |
| COL3A1 | **1** | **12** | 2 | 15 |

Every row sums, and a test requires it to, for every site class.

**All 56 coding-sequence matches across these five transcripts are in frame with the `GGTGCT` core starting a codon**, spelling Gly-Ala, with none out of frame. Collagen triple-helical domains are Gly-X-Y repeats, so glycine followed by alanine produces `GGTGCT` as a matter of codon usage. A microRNA does not act through coding sequence in the canonical way, and these are not seed sites. Any motif tally whose window includes collagen CDS is measuring how often alanine follows glycine in the helix, and the error rewards exactly the genes with the longest helical domains, which are the ones a collagen study would most want to see enriched.

The claim is bounded to the coding sequence of these five RefSeq transcripts. It does not extend to every count anyone has reported for collagens, and in particular it does not explain the workbook's counts; see the next section. **It also does not cover the 5' UTR matches.** COL5A2 carries three in its 157-nucleotide 5' UTR, at positions 18, 58 and 91, and COL3A1 one at position 50; the match at COL5A2 position 91 and the one in COL3A1 are full 8mers. For COL5A2 fewer than half the transcript-wide matches are coding at all. 5' UTR matches are not explained by the codon artefact and are not canonical 3' UTR sites either; they are recorded here and not interpreted.

## A discrepancy we cannot resolve

The shared workbook's curated tab gives COL5A2 a count of 18 on the bare `TGGTGCT` string. That is reproducible from neither the COL5A2 3' UTR (1), nor its coding sequence (3), nor its full mRNA (7), so the counting window must be something else, plausibly genomic sequence including introns, or a pooled isoform set. We have not asked, and we do not guess. Until the window is known those columns and the counts here are not comparable, and the workbook's motif columns should not be read as 3' UTR site counts.

COL5A1 is absent from that curated tab, excluded by an abundance cutoff it falls below. That is a filter threshold, not a negative result, and should not be cited as evidence that COL5A1 lacks sites. These two figures are the only workbook values named in this report, and they are named in order to warn against using them.

## What this does and does not establish

Establishes, from reference sequence: COL5A1's 3' UTR carries five canonical miR-29 sites, four of them 7mer-m8 or stronger; COL5A2's carries two; the difference between them is not statistically distinguishable; COL5A1 is not denser than COL1A1, COL1A2 or COL3A1; and the coding-sequence motif matches in these five transcripts are, without exception, in-frame Gly-Ala codon pairs rather than seed sites. Re-implements the #75 COL5A1 site map without divergence.

Does not establish: that miR-29 binds COL5A1 in any cell, that any site is occupied, that occupancy represses, that repression changes collagen V output, or that COL5A1 is a preferentially regulated collagen. Sequence presence is a necessary condition, not evidence of function. It does not establish anything about the workbook's own motif counts, whose derivation is unknown.

Not assessed, each of which could remove a site from consideration: local AU content and site accessibility, position relative to the UTR ends, conservation across species, competing RNA-binding proteins, and whether the sites fall in the 3' UTR isoform actually expressed in dermal fibroblasts. Only canonical seed classes were counted; non-canonical and centred sites were not. The reference 3' UTR is not necessarily the expressed one, and a shorter dominant isoform would exclude the distal sites: #75 found candidate skin cleavage positions retaining between one and all five.

## Next steps

1. Species conservation of the five COL5A1 sites, from public alignments. Cheap, and non-conservation would materially weaken the finding.
2. The dominant COL5A1 3' UTR isoform in dermal fibroblasts specifically, which #75 could not resolve from PolyASite skin aggregates.
3. Widen the comparison beyond five genes. With seven sites across two UTRs no comparison of this kind can reach significance; a genome-wide or matched-control background would be needed to say anything stronger than "no support for the asserted asymmetry".
4. Unresolved and requiring measurement, not sequence: whether miR-29 inhibition changes COL5A1 or COL5A2 output in fibroblasts. No such data exist publicly or in the shared material.

## Limitations

The central comparison rests on counts of two to five and is not significant; everything comparative in this report should be read through that. Single reference transcript per gene; #75 showed the RefSeq variant-2 UTR is 15 nucleotides longer than the matching Ensembl model, so transcript-end detail is annotation-version sensitive. A zero-order composition null is a weak baseline. Only canonical seed classes counted. No conservation, accessibility, expression or isoform filter. No functional measurement of any kind. The de-overlap rule drops a weaker match overlapping a stronger one by even one nucleotide; for these inputs every dropped match is strictly contained, which the tests assert, but the rule would under-count genuinely adjacent sites on other sequence. The statements about the miR-CLIP workbook rest on a re-analysis held in local gitignored storage and are not reproducible from this repository.

## Sources

S214 miRBase mature miRNA sequences. S215 TargetScan canonical target-site definitions. S217 COL5A1 NM_000093.5. S530 COL5A2 NM_000393.5. S531 COL1A1 NM_000088.4. S532 COL1A2 NM_000089.4. S533 COL3A1 NM_000090.4. S534 MIR29A precursor NR_029503.1. Evidence rows E288, E289, E290. Prior site map E127 and `research/col5a1-mir29-transcript-map.md`.
