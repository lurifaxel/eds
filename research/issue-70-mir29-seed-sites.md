# miR-29 seed-site content of collagen 3' UTRs

Issues: #70, bearing on #39 and #75. Hypothesis H8.
Status: provisional. Two rounds of independent critical review complete; their findings are incorporated below.
Date: 2026-12-20
Scope: human public reference sequence only. No patient data. No result here depends on the privately shared miR-CLIP workbook, and no figure from it is reproduced: this repository is public and that workbook's reuse terms are not agreed.

## Question and why it was asked

Issue #70 asks whether COL5A1 is a plausible miR-29 target in human dermal fibroblasts. The premise carried from #39 was an apparent asymmetry: COL5A2 a miR-29 target, COL5A1 not.

The miR-CLIP workbook obtained for #70 cannot settle it. Its re-analysis, summarised on the issue and held in local gitignored storage, found a single sequencing library per condition, an adjusted p-value that is essentially constant across the whole dataset, a very low input read count behind the COL5A1 row, and two defensible normalisations that rank COL5A1 and COL5A2 in opposite orders.

This analysis answers a weaker question that public sequence can answer alone: **how does COL5A1's 3' UTR seed-site content compare with the other fibrillar collagens?** It does not establish targeting, which requires measurement.

## Relationship to existing work

`research/col5a1-mir29-transcript-map.md` (issue #75, 2026-12-03) mapped COL5A1's 3' UTR sites against Ensembl 108 and RefSeq, recorded as E127: five canonical sites at UTR positions 553, 1039, 1079, 1413 and 1794. This analysis lands on the same five positions and classes from a separate implementation, and the test suite pins that.

This is a re-implementation check, not independent confirmation. The input is the same RefSeq record, the seed definitions are the same (S214, S215), and the de-overlap convention is the same, so agreement rules out a coding error in the earlier script and nothing more. It also covers only half of E127: that row spans two RefSeq variants, NM_000093.5 and NM_001278074.1, and only the first is scanned here.

The COL5A1 site positions are not new. What is new is the cross-gene comparison, the composition analysis in result 1, and the coding-sequence artefact in result 2.

## Method

`scripts/analyze_issue70_mir29_seed_sites.py` reads the complete RefSeq mRNA of each gene from `research/issue-70-mir29-seed-sites/refseq-mrna.fasta`, whose headers carry the CDS coordinates, so the 5' UTR / CDS / 3' UTR partition is reproducible from the committed file alone.

- Command: `python3 scripts/analyze_issue70_mir29_seed_sites.py`
- Python 3.13.18, standard library only
- Output: `research/issue-70-mir29-seed-sites.json`
- `refseq-mrna.fasta` sha256 `3d6160c5ca8e012433f2be34f6b71357bd7c93c556903d121362f2722b45b43f`
- `mir29a-precursor.fasta` sha256 `680c3d10130035c50d1b8078cbcf08398ed75f1cf9f6e409bb294867fb31b558`, stored in the RNA alphabet with T replaced by U, since the nuccore record serves DNA; the transformation is recorded in the file's own header
- Tests: `tests/test_analyze_issue70_mir29_seed_sites.py`, 22 tests

Site classes follow the TargetScan canonical definitions (S215) for the miR-29 family. The mature miR-29a-3p sequence `UAGCACCAUCUGAAAUCGGUUA` (S214) is verified by the tests against the committed precursor NR_029503.1 (S534), so the site strings are derived from primary database sequence rather than asserted. Seed nucleotides 2-8 are `AGCACCA`; miR-29b-3p and miR-29c-3p share those nucleotides, so the strings apply to the whole family and this analysis does not distinguish between its members.

| Class | Target site | Match |
|---|---|---|
| 6mer | `GGTGCT` | miRNA positions 2-7 |
| 7mer-A1 | `GGTGCTA` | 2-7, with an A at the position opposite miRNA nucleotide 1 |
| 7mer-m8 | `TGGTGCT` | positions 2-8 |
| 8mer | `TGGTGCTA` | 2-8, with an A at the position opposite miRNA nucleotide 1 |

The t1 A is a site requirement in these class definitions, not Watson-Crick pairing with the miRNA's first nucleotide. The structural basis for that is not cited here and is outside what this analysis examined.

These classes nest: every 8mer is also a 7mer-m8 and a 6mer match. Counts below are **de-overlapped**, each position assigned to its strongest class, as in the #75 map. Raw per-motif counts are also in the JSON and must not be added together.

Accessions, retrieved 2026-12-20 via NCBI E-utilities: COL5A1 NM_000093.5 (S217), COL5A2 NM_000393.5 (S530), COL1A1 NM_000088.4 (S531), COL1A2 NM_000089.4 (S532), COL3A1 NM_000090.4 (S533).

## Result 1: COL5A1's higher site count is what its 3' UTR's length and base composition predict

| Gene | 3' UTR (nt) | GC | 8mer | 7mer-m8 | 7mer-A1 | 6mer | Total | Strong sites | Sites per kb | Observed / expected |
|---|---|---|---|---|---|---|---|---|---|---|
| **COL5A1** | 2540 | 48.7% | 2 | 2 | 0 | 1 | **5** | **4** | 1.97 | **8.6** |
| COL5A2 | 2172 | 32.4% | 1 | 0 | 1 | 0 | 2 | 1 | 0.92 | 12.4 |
| COL1A1 | 1401 | 50.5% | 1 | 0 | 2 | 0 | 3 | 1 | 2.14 | 10.9 |
| COL1A2 | 834 | 32.3% | 1 | 0 | 1 | 1 | 3 | 1 | **3.60** | 50.9 |
| COL3A1 | 972 | 31.9% | 2 | 0 | 0 | 1 | 3 | 2 | 3.09 | **54.5** |

"Strong sites" are 7mer-m8 or 8mer. "Observed / expected" divides the de-overlapped total by the expected count of the 6mer core under a zero-order model of that UTR's own base composition.

Three measures, pointing three ways, and the report states all three:

- **Absolute count: COL5A1 leads**, five to COL5A2's two, and four strong sites to one.
- **Sites per kilobase: COL5A1 is fourth of five.** COL1A2, COL3A1 and COL1A1 are denser. Its 3' UTR is the longest of the five. On strong sites per kilobase it is second, behind COL3A1.
- **Observed over expected: COL5A1 is last of five, below COL5A2.** Every gene here carries far more matches than composition predicts, so none is depleted; but COL5A1 is the least enriched relative to its own sequence. For the COL5A1-versus-COL5A2 pair this is the same fact as the composition-matched null below, not a second line of evidence: an observed share below its expected share is algebraically the same statement as the lower of the two observed-over-expected ratios.

The test suite pins the density rank, the composition of the set above it, and COL5A1's last place on observed over expected, so the prose cannot drift back toward treating COL5A1 as exceptional.

### The comparison is not distinguishable from chance

The site string is four-sixths G+C, and **the COL5A1 3' UTR is markedly GC-richer than the COL5A2 3' UTR**, 48.7% against 32.4%. A null based on length alone therefore favours COL5A1, and the first draft of this report used exactly that null. Both are reported; the composition-matched one is the one to read.

| Null | COL5A1 expected share | Observed share | P(X ≥ 5) |
|---|---|---|---|
| Length only | 0.539 | 0.714 | 0.295 |
| **Composition matched** | **0.784** | 0.714 | **0.823** |

Under the composition-matched null the observed share is **below** expectation. Under either null the difference is not distinguishable from chance at any conventional threshold, and the test suite requires both p-values to stay above 0.05. Five against two is a difference in a handful of events, and a handful of events is not a result.

What survives, stated at the strength the data allow:

> Reference sequence provides **no support** for the asserted COL5A2-over-COL5A1 asymmetry. It provides **no support for the reverse asymmetry either**: COL5A1 carries canonical miR-29 sites in its 3' UTR, four of them 7mer-m8 or stronger, and that higher raw count is what its longer, GC-richer 3' UTR predicts. On the measure that corrects for composition, COL5A1 is the least enriched of the five.

Two of COL5A1's sites lie 40 nucleotides apart, start to start, at positions 1039 and 1079, leaving a 33-nucleotide gap. This is a positional fact only. Whether such spacing produces cooperative repression is a measured functional property that this analysis does not address and that no source is cited for here.

## Result 2: in these five transcripts, coding-sequence motif matches are a codon artefact

Counting the 7mer-m8 string across whole transcripts instead of 3' UTRs inflates the collagens, and most of the inflation is spurious. Raw overlapping counts, which exceed the de-overlapped 7mer-m8 counts of result 1:

| Gene | 5' UTR | CDS | 3' UTR | Full mRNA |
|---|---|---|---|---|
| COL5A1 | 0 | 0 | 4 | 4 |
| COL5A2 | **3** | 3 | 1 | 7 |
| COL1A1 | 0 | **24** | 1 | 25 |
| COL1A2 | 0 | **17** | 1 | 18 |
| COL3A1 | **1** | **12** | 2 | 15 |

Every row sums, and a test requires it to, for every site class.

**All 56 coding-sequence matches across these five transcripts are in frame with the `GGTGCT` core starting a codon**, spelling Gly-Ala, with none out of frame. Collagen triple-helical domains are Gly-X-Y repeats, so glycine followed by alanine produces `GGTGCT` as a matter of codon usage. Canonical seed-mediated repression is a 3' UTR phenomenon in the TargetScan framework used here (S215), and coding-region effects, which are reported in other systems, are outside it; so a motif tally over collagen coding sequence is measuring how often alanine follows glycine in the helix, and the error rewards exactly the genes with the longest helical domains, which are the ones a collagen study would most want to see enriched.

The claim is bounded to the coding sequence of these five RefSeq transcripts. It does not extend to every count anyone has reported for collagens, and it does not explain motif counts whose counting window is unknown. **It also does not cover the 5' UTR matches.** COL5A2 carries three in its 157-nucleotide 5' UTR, at positions 18, 58 and 91, and COL3A1 one at position 50; the match at COL5A2 position 91 and the one in COL3A1 are full 8mers. For COL5A2 fewer than half the transcript-wide matches are coding at all. 5' UTR matches are neither explained by the codon artefact nor canonical 3' UTR sites; they are recorded here and not interpreted.

## The shared workbook's motif columns count a different window

The workbook's curated motif columns cannot be reconciled with public sequence: its count for COL5A2 on the bare `TGGTGCT` string exceeds the 3' UTR count reproducible from the reference transcript more than tenfold, and the largest count reproducible from any window of that transcript, the full mRNA included, severalfold.

A separate local check indicates the window is **the whole gene locus including introns**, not a transcript: counts for the longer motif strings reproduce exactly on genomic sequence for three of the tab's genes, COL5A2 among them. That is an inference from three genes and has not been confirmed with the data owner, but it is a sufficient explanation and it means the columns are not comparable with anything here. **The workbook's motif columns must not be read as 3' UTR site counts**, and a count over intronic sequence carries no implication for canonical seed-mediated repression.

COL5A1 is absent from that curated tab, excluded by an abundance cutoff it falls below. That is a filter threshold, not a negative result, and must not be cited as evidence that COL5A1 lacks sites.

No figure from the workbook is given here or anywhere else in this repository.

A further local analysis of the workbook, also held in gitignored storage, tested whether its own data show any family-level seed signal and where the collagens fall on it. Its results are not reproduced here in any form: they are derived from unpublished material whose reuse terms are unagreed, and a rank ordering of named genes is as much that material's content as a figure would be. Whether any of it may be published is the data owner's decision, and she has not been asked. Nothing above depends on it; result 1 and result 2 rest on public sequence alone.

## Contrary evidence

#75 recorded an Ensembl release-116 translated COL5A1 transcript with a **99-nucleotide 3' UTR and no canonical miR-29 match at all**. If that short-UTR isoform is what dermal fibroblasts predominantly express, every site counted in this report is absent from the transcript that matters, and the question this analysis addresses does not arise. Isoform usage in fibroblasts is unresolved; see next steps. **This caveat is partly downgraded by [#192](issue-192-col5a1-short-utr-transcript.md)** (the model is `ENST00001122498.1`, not MANE Select, with a CDS that leaves the long reading frame inside the triple-helical region after 762 of 1,838 residues, into an alternative terminal exon, and encodes none of the C-terminal region, and with no counterpart among the RefSeq RNAs linked to the COL5A1 gene record; it therefore cannot supply a trimerisation-competent chain, so this caveat is partly downgraded on structural grounds; its transcript support level and independent 3′-end evidence could not be established and nothing in #192 is an expression result, D117).

#75 also found eight candidate skin cleavage positions within the long UTRs, of which **one precedes every match and so retains none**, five retain between one and three, and two retain all five (E125). The range is zero to five, not one to five. In fairness to the finding, that zero-retention position is the lowest-stringency of the eight and drops out at the stringency filter #75 applied.

## What this does and does not establish

Establishes, from reference sequence: COL5A1's 3' UTR as annotated in NM_000093.5 carries five canonical miR-29 sites, four of them 7mer-m8 or stronger, and COL5A2's carries two; the difference between them is not statistically distinguishable under either null, and is below expectation once base composition is matched; COL5A1 is neither the densest of the five nor the most enriched relative to its own composition; and the coding-sequence motif matches in these five transcripts are, without exception, in-frame Gly-Ala codon pairs rather than seed sites. Re-implements half of the #75 COL5A1 site map without divergence.

Does not establish: that miR-29 binds COL5A1 in any cell, that any site is occupied, that occupancy represses, that repression changes collagen V output, or that COL5A1 is a preferentially regulated collagen. Sequence presence is a necessary condition, not evidence of function. It does not establish anything about the workbook's own motif counts, whose derivation is unknown. It does not establish that the annotated long 3' UTR is the one fibroblasts use.

Not assessed, each of which could remove a site from consideration: local AU content and site accessibility, position relative to the UTR ends, conservation across species, competing RNA-binding proteins, and 3' UTR isoform usage in dermal fibroblasts. Only canonical seed classes were counted; non-canonical and centred sites were not.

## Next steps

1. The dominant COL5A1 3' UTR isoform in dermal fibroblasts specifically, which #75 could not resolve from PolyASite skin aggregates. This is the highest-value step: the 99-nucleotide annotated transcript would void the whole comparison.
2. Species conservation of the five COL5A1 sites, from public alignments. Cheap, and non-conservation would materially weaken the finding.
3. Widen the comparison beyond five genes. With seven sites across two UTRs nothing reaches significance under the composition-matched null, not even a 7-0 split (P = 0.182); under the length-only null only a 7-0 split would. A genome-wide or composition-matched control background would be needed to say anything stronger than "no support for the asserted asymmetry".
4. Unresolved and requiring measurement, not sequence: whether miR-29 inhibition changes COL5A1 or COL5A2 output in fibroblasts. No such data exist publicly or in the shared material.

## Limitations

The central comparison rests on counts of two to five and is not significant under either null; everything comparative in this report should be read through that. Base composition, not site density, explains most of COL5A1's apparent lead. Single reference transcript per gene, and the annotated long 3' UTR may not be the expressed one. #75 showed the RefSeq variant-2 UTR is 15 nucleotides longer than the matching Ensembl model, so transcript-end detail is annotation-version sensitive. A zero-order composition model is a weak baseline, and the reason is visible in the table: observed over expected runs from 8.6 to 54.5 across the five UTRs, a sixfold spread, so the assumption that the expected-count ratio tracks the true relative propensity is itself untested, and with five genes, two of them resting on expectations below 0.06, it cannot be told whether that spread is composition-driven. It is used here for a depletion check and the matched null, neither of which is a test of site function. Only canonical seed classes counted. No conservation, accessibility, expression or isoform filter. No functional measurement of any kind. The de-overlap rule drops a weaker match overlapping a stronger one by even one nucleotide; for these inputs every dropped match is strictly contained in a kept one, which a test now checks directly, but the rule would under-count genuinely adjacent sites on other sequence. No test reads this document, so its prose is not guarded by the suite; the figures in both tables were checked against the JSON by hand and by two reviewers. The statements about the miR-CLIP workbook rest on a re-analysis held in local gitignored storage and are not reproducible from this repository.

## Sources

S214 miRBase mature miRNA sequences. S215 TargetScan canonical target-site definitions. S217 COL5A1 NM_000093.5. S530 COL5A2 NM_000393.5. S531 COL1A1 NM_000088.4. S532 COL1A2 NM_000089.4. S533 COL3A1 NM_000090.4. S534 MIR29A precursor NR_029503.1. Evidence rows E288 (site counts and the comparison), E289 (the codon artefact), E290 (the re-implementation check) and E291 (the shared material's counting window; no genomic source row is registered for the sequence that inference was checked against, which is a gap). Prior site map E127 and cleavage positions E125, in `research/col5a1-mir29-transcript-map.md`.
