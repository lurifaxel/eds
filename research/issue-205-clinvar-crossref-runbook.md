# Running the ClinVar cross-reference once the scan finishes

Three commands on the Mac. None of them needs TensorFlow — the scoring is already done — so this
runs in seconds on any machine with Python and the repository.

```
# 1. Bring the scan's results down from Modal (about 160 MB)
modal volume get col5a1-saturation / ./data/issue-205-pseudoexon-scan/volume

# 2. Rebuild the two lookup inputs, which are gitignored as raw data
python3 scripts/fetch_clinvar_variants.py --gene COL5A1 \
    --out data/issue-205-pseudoexon-scan/clinvar_col5a1.jsonl
python3 scripts/fetch_gene_annotated_exons.py --gene ENSG00000130635 \
    --out data/issue-205-pseudoexon-scan/all_annotated_exons.json

# 3. Cross them
python3 scripts/crossref_clinvar_splice_candidates.py \
    --clinvar data/issue-205-pseudoexon-scan/clinvar_col5a1.jsonl \
    --scores data/issue-205-pseudoexon-scan/volume \
    --exons data/issue-205-pseudoexon-scan/all_annotated_exons.json \
    --fasta data/issue-205-pseudoexon-scan/volume/inputs/col5a1_gene_window_wide.fa \
    --window-start 134636674 \
    --json-out data/issue-205-pseudoexon-scan/clinvar_crossref.json
```

Step 2 needs only internet access; step 3 needs only the files from steps 1 and 2.

## What to look at in the output

**`reference_mismatches_excluded` should be 0.** It counts ClinVar records whose reference base
disagrees with the sequence everything was scored against. Anything above zero means the two are
not describing the same coordinates, and the rest of the output should not be trusted until that is
understood.

**`positive_call_rate_among_benign_labelled_deep_intronic`** is the rough measure this exercise had been
missing: not a validated false-positive rate, because a benign label is not an experiment. It reports, for thresholds of 0.2, 0.5 and 0.8, what share of the 330 deep-intronic
variants that laboratories classified benign the method would have flagged. A low rate is mild reassurance that the
candidate list is not noise; a high one would mean it is.

**`top_unresolved`** is the point of the exercise: reported variants, in real patients, that nobody
could classify, ranked by how strongly a new splice site is predicted.

**`pathogenic_for_comparison`** is the sanity check, kept separate so it cannot flatter the
headline. The deep one, `c.4555-791G>A`, should appear with a donor gain near +0.696; its ClinVar record has no assertion criteria, so it is a reference point and not a true positive.

## How to read a hit

A high-scoring unresolved variant is a **hypothesis about a reported variant**, and that is all. It
is not a reclassification, it is not a diagnosis, and it does not change anyone's clinical status.
Confirming one takes laboratory work — building the sequence and watching what the cell does with
it. What the cross-reference buys is knowing which of the 26 to spend that work on, instead of
none of them.
