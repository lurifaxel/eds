# SpliceAI recovers the reported COL5A1 c.1774-95C>T pseudoexon

**Issue:** [#203](https://github.com/lurifaxel/eds/issues/203) · **Track:** T04 · **Status:** provisional; independent AI review completed and its findings applied; qualified review still required
**Model:** SpliceAI 1.3.1, mean of the five released models · **Accessed:** 2026-12-25

## Question

[#37](https://github.com/lurifaxel/eds/issues/37) asks whether COL5A1 `NM_000093.5:c.1774-95C>T` causes actionable pseudoexon inclusion and whether it can be corrected. Its primary source is a 2026 open-access report with a minigene assay in HEK293T cells: the mutant construct produced both a normal transcript and one carrying a **139-bp insertion from intron 15**, predicting p.Gly592CysfsTer2, in a family where the proband and her father carry the variant and show classical EDS features and the mother does not (S63, [PMC13181039](https://pmc.ncbi.nlm.nih.gov/articles/PMC13181039/), recorded in this repository on 2026-12-02 and re-read here). Patient RNA and protein were unavailable, which the paper lists as its own main limitation.

**What the paper does and does not report about prediction.** It states that the variant was initially classified as a variant of uncertain significance and that "bioinformatic prediction indicated a possible splicing alteration, which prompted further functional investigation". It names no tool, gives no scores and publishes no predicted coordinates, and it reports only the length of the insertion and the intron it came from, not the pseudoexon's boundaries. An earlier version of this report said the paper used no in-silico prediction at all; that was wrong and is corrected here, in the registry rows and in the decision log. The calibration below is still independent of the experiment, but it is not filling a gap the authors left untouched.

## Method

The variant position was derived from the transcript's own exon structure rather than taken from the paper: c.1774 is the first base of exon 16 at chr9:134,754,273 (GRCh38), so c.1774-95 is chr9:134,754,178, inside intron 15 which spans 134,753,904 to 134,754,272. A 10,401-base reference window was taken from the Ensembl REST API and the reference base confirmed as C before scoring. Reference and variant sequences were scored with the five released SpliceAI models and averaged, giving acceptor and donor probabilities for the central 401 positions. The prespecified method named NCBI as the sequence source; Ensembl was used instead, and the transcript is identical to NM_000093.5 over all 8,442 bases.

**Delta scores here are per-position differences over the scored window.** SpliceAI's published 0.2, 0.5 and 0.8 thresholds are defined on its own delta score, the maximum probability change within 50 nucleotides of the variant (S584). The acceptor change discussed below lies 140 nucleotides away, outside the window those thresholds were calibrated on, so comparing it with them is indicative only.

Script: [`scripts/predict_col5a1_intronic_splicing.py`](../scripts/predict_col5a1_intronic_splicing.py); tests: [`tests/test_issue203_splice_prediction.py`](../tests/test_issue203_splice_prediction.py).

## Result

### Internal positive controls, in the same window and the same run

The whole 139-base arithmetic rests on SpliceAI's position convention, that an acceptor is scored at an exon's first base and a donor at its last. Both authentic exon-16 sites confirm it: the acceptor at 134,754,273, the first base of exon 16, scores 0.9969 in the reference, and the donor at 134,754,326, its last base, scores 0.9948, with near-zero values at neighbouring positions. Both are unchanged by the variant (0.9961 and 0.9958).

### What the variant changes

| Change | position (GRCh38) | distance | reference | variant | delta |
| --- | --- | ---: | ---: | ---: | ---: |
| Donor gain | 134,754,176 | −2 | 0.007 | 0.875 | **+0.868** |
| Acceptor gain | 134,754,038 | −140 | 0.003 | 0.428 | **+0.425** |
| Acceptor gain | 134,754,005 | −173 | — | — | +0.046 |
| Donor loss | 134,754,155 | −23 | — | — | −0.039 |

Two changes exceed 0.05 and nothing else does. The acceptor probability of the authentic exon-16 site is essentially unchanged, so the model predicts a new internal exon rather than loss of the normal one, consistent with the paper's observation that both normal and pseudoexon-containing transcripts are produced.

### Agreement with the experiment, and the frame check that closes the gap

On SpliceAI's position convention the predicted internal exon runs from 134,754,038 to 134,754,176 inclusive: **139 bases**, matching the length the minigene produced. Because the paper publishes no boundaries, the agreement of the boundaries themselves cannot be checked directly against it — but the reading frame can, and it is independent evidence for the acceptor position. The CDS places c.1774 at the first base of codon 592, so an insertion after c.1773 begins exactly at a codon boundary. The predicted pseudoexon's first six bases are `TGC TGA`: codon 592 becomes TGC, cysteine in place of the wild-type glycine, and codon 593 is TGA, a stop. That is precisely the paper's p.Gly592CysfsTer2, with the terminator at the second codon. An acceptor even one base away would not produce it.

### Mechanism

The variant sits at the +2 position of the new donor. The reference reads `CAG|GCATGG` at 134,754,174–182, a weak GC donor; the C>T makes `CAG|GTATGG`, a near-consensus GT donor. The acceptor 140 bases upstream pre-exists as a genuine AG with a pyrimidine tract, `CTTTACGCAG|TGCT`, but the model gives it essentially no acceptor probability in the reference, 0.003, until a downstream donor appears.

The variant is present in the gnomAD v4.1 exomes as an `AC0`-filtered record at this position with zero observed carriers, so it is not a common allele.

## Interpretation

- **The calibration succeeded for this variant.** A predictor with no knowledge of this experiment places an internal exon of exactly the reported length, and its predicted acceptor is the only one consistent with the reported protein change. The informative half of that is the acceptor: a C>T that completes a GT dinucleotide two bases away is the most detectable class of splice-creating variant, so the donor call is close to trivial. The claim is that the model recovers this pseudoexon, not that it is validated for this class of variant in general.
- **A gene-wide intronic scan is now defensible**, which it was not before, and that is the main decision this report changes. It was not run here: roughly 600,000 possible substitutions across COL5A1's 203 kb, at five model passes each, is about 3 million forward passes, beyond this session's CPU allocation. It is a bounded, fully computational follow-up with no access dependency.
- **An ASO target window can be prespecified from sequence**, namely the new donor at 134,754,176–178 and the recruited acceptor at 134,754,038. It is recorded as a target window for a future authorised experiment. No oligonucleotide is designed or recommended, and none should be ordered on the strength of a prediction.

## What this does not establish

- **A prediction is not splicing, and a minigene is not a patient.** HEK293T cells transfected with a construct do not show what the endogenous allele does in patient fibroblasts, which is what #37's completion criteria require. **#37 remains blocked on patient material.**
- **One true positive gives no false-positive rate.** A gene-wide scan would need a set of intronic variants with known negative results before its output could be trusted.
- Nothing here establishes that the variant is pathogenic in any individual beyond the family reported, nor that correcting the splicing would restore collagen V function, nor whether a transcript truncated at codon 593 acts as a null or a dominant negative — a distinction this repository is required to keep, and which a frameshift at p.Gly592 does not settle.
- A single family and a single assay underlie the experimental anchor, and only the GRCh38 reference and one predictor were used.

## Independent review

One independent AI reviewer (Opus 5, 2026-12-25) re-ran the prediction and reproduced every delta exactly, independently verified the exon-16 coordinates and the 139-base arithmetic from Ensembl, confirmed the transcript's identity to NM_000093.5 over its full length, checked the reference bases around the new donor, and read the source paper's full text. Three material findings are applied here: the claim that the paper reported no in-silico prediction was false and is corrected wherever it appeared; the paper publishes only a length and an intron, so boundary agreement is inferred rather than checked, and the reading-frame check the reviewer supplied is now the evidence for the acceptor; and the delta scores were compared with thresholds defined on a different quantity and distance window. Findings on the absolute scores at the cryptic positions, the internal positive controls, the over-general calibration claim, the compute estimate, provenance and a test that exercised no code are also applied. The reviewer judged the variant derivation, the mechanism and the 139-base arithmetic correct. Qualified review remains necessary.

## Reproduction

```
curl -s "https://rest.ensembl.org/sequence/region/human/9:134748978..134759378:1?content-type=text/x-fasta" \
  -o data/issue-203-splice/col5a1_intron15_window.fa

python3 scripts/predict_col5a1_intronic_splicing.py \
  --fasta data/issue-203-splice/col5a1_intron15_window.fa \
  --window-start 134748978 --variant-position 134754178 --ref C --alt T \
  --report-start 134753904 --report-end 134754272 \
  --positions 134754038 134754176 134754273 134754326 \
  --json-out data/issue-203-splice/spliceai.json
```

Sequence: GRCh38 chr9:134,748,978–134,759,378 from the Ensembl REST API, SHA-256 `b65f0566260dcacd339aba4bb8f78a9b2d755a3146fb257ca34139b71b34cfac`. Software: Python 3.13.18, TensorFlow 2.22.1 (CPU), Keras 3.16.0, spliceai 1.3.1 (S579), model and thresholds from Jaganathan et al. (S584).
