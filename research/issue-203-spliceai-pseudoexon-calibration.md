# SpliceAI recovers the confirmed COL5A1 c.1774-95C>T pseudoexon

**Issue:** [#203](https://github.com/lurifaxel/eds/issues/203) · **Track:** T04 · **Status:** provisional, independent AI review completed, qualified review still required
**Model:** SpliceAI 1.3.1, mean of the five released models · **Accessed:** 2026-12-25

## Question

[#37](https://github.com/lurifaxel/eds/issues/37) asks whether COL5A1 `NM_000093.5:c.1774-95C>T` causes actionable pseudoexon inclusion and whether it can be corrected. Its primary source is now a 2026 open-access report with a minigene assay in HEK293T cells: the mutant construct produced both a normal transcript and one carrying a **139-bp insertion from intron 15**, predicting p.Gly592CysfsTer2, in a family where the proband and her father carry the variant and show classical EDS features ([PMC13181039](https://pmc.ncbi.nlm.nih.gov/articles/PMC13181039/), recorded in this repository as source S63 on 2026-12-02 and re-read here). That paper reports **no in-silico splice prediction of any kind**, and no patient RNA or protein was available to it.

This report therefore asks the reverse and answerable question: does a standard predictor recover the cryptic sites that the experiment demonstrated? The answer decides whether a predictor-driven scan of the rest of the gene is defensible.

## Method

The variant position was derived from the transcript's own exon structure rather than taken from the paper: c.1774 is the first base of exon 16 at chr9:134,754,273 (GRCh38), so c.1774-95 is chr9:134,754,178, inside intron 15 which spans 134,753,904 to 134,754,272. A 10,401-base reference window centred on the variant was taken from the Ensembl REST API and the reference base confirmed as C before scoring. Reference and variant sequences were scored with the five released SpliceAI models and averaged, giving acceptor and donor probabilities for the central 401 positions. Script: [`scripts/predict_col5a1_intronic_splicing.py`](../scripts/predict_col5a1_intronic_splicing.py); tests: [`tests/test_issue203_splice_prediction.py`](../tests/test_issue203_splice_prediction.py).

## Result

The variant produces two changes, and nothing else above 0.05:

| Change | position (GRCh38) | distance from variant | delta score |
| --- | --- | ---: | ---: |
| Donor gain | 134,754,176 | −2 | **+0.87** |
| Acceptor gain | 134,754,038 | −140 | **+0.43** |
| Acceptor gain | 134,754,005 | −173 | +0.05 |
| Donor loss | 134,754,155 | −23 | −0.04 |

Within intron 15, the maximum donor probability rises from 0.043 in the reference to 0.875 in the variant, while the acceptor probability of the genuine exon 16 site is unchanged (0.997 against 0.996), so the model predicts a new internal exon rather than loss of the normal one.

**The predicted pseudoexon is exactly the one that was measured.** SpliceAI reports an acceptor at the first base of an exon and a donor at its last, so the predicted internal exon runs from 134,754,038 to 134,754,176 inclusive: **139 bases**, matching the 139-bp insertion the minigene assay produced. The donor gain of 0.87 is above SpliceAI's high-precision threshold of 0.8; the acceptor gain of 0.43 is above the 0.2 high-recall threshold and below the 0.5 recommended one.

The mechanism the scores imply is specific and checkable: the variant sits at the +2 position of the new donor, so the C>T substitution completes a GT dinucleotide and creates the pseudoexon's 5′ splice site, while the acceptor 140 bases upstream already exists in the reference at a low score and is recruited once a downstream donor appears. That is consistent with the paper's observation that both normal and pseudoexon-containing transcripts are produced, since the competing authentic acceptor is untouched.

## Interpretation

- **The calibration succeeded.** A predictor with no knowledge of this experiment reproduced both boundaries of an experimentally confirmed pseudoexon and its exact length. For this locus and this class of variant, SpliceAI's output can be taken seriously.
- **A gene-wide intronic scan is now defensible**, which it was not before, and that is the main decision this report changes. It was not run here: scoring every possible substitution across COL5A1's roughly 200 kb would be some 600,000 model evaluations, which is beyond what this session's CPU allocation supports. It is a bounded, fully computational follow-up with no access dependency.
- **An ASO target window can be prespecified from sequence**, namely the new donor at 134,754,176–178 and the recruited acceptor at 134,754,038. This is recorded as a target window for a future authorised experiment. No oligonucleotide is designed or recommended, and none should be ordered on the strength of a prediction.

## What this does not establish

- **A prediction is not splicing, and a minigene is not a patient.** HEK293T cells transfected with a construct do not show what the endogenous allele does in patient fibroblasts, which is precisely what #37's completion criteria require and what the source paper itself lists as its own main limitation. **#37 remains blocked on patient material.**
- **One true positive is not a validated screen.** Recovering one confirmed pseudoexon shows the model is not blind here; it does not give a false-positive rate for a gene-wide scan, which would need a set of intronic variants with known negative results.
- Nothing here establishes that the variant is pathogenic in any individual beyond the family reported, nor that correcting the splicing would restore collagen V function, nor that the truncated product behaves as a null rather than a dominant negative — a distinction this repository is required to keep, and which the frameshift at p.Gly592 does not settle on its own.
- A single family and a single assay underlie the experimental anchor, and only the GRCh38 reference sequence and one predictor were used.

## Reproduction

```
python3 scripts/predict_col5a1_intronic_splicing.py \
  --fasta data/issue-203-splice/col5a1_intron15_window.fa \
  --window-start 134748978 --variant-position 134754178 --ref C --alt T \
  --report-start 134753904 --report-end 134754272 \
  --json-out data/issue-203-splice/spliceai.json
```

Software: Python 3.13.18, TensorFlow 2.22.1 (CPU), Keras 3.16.0, spliceai 1.3.1. Sequence from the Ensembl REST API, GRCh38, accessed 2026-12-25.
