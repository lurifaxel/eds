# Issue 205 — A gene-wide pseudoexon scan of COL5A1

**Issue:** [#205](https://github.com/lurifaxel/eds/issues/205). **Date:** 2026-12-25.
**Status:** provisional. Independent review pending. Qualified genetics review pending.

## Question

`#203` showed that SpliceAI recovers the one COL5A1 pseudoexon with experimental support —
NM_000093.5:c.1774-95C>T, which a minigene assay showed inserts a 139-bp pseudoexon from intron 15 —
and argued that a gene-wide intronic scan was therefore defensible. It also recorded why it was not
run: roughly 600,000 possible substitutions at five model passes each. Measured here, that is about
55 hours of CPU.

This issue asks what can be learned for about an hour instead, and states before looking what would
count as an answer.

## Method

**Throughput, measured first.** Five models, batch of 32, 10,101-nt window, four CPUs: **0.33 to
0.39 s per variant**. Full saturation is out of reach. But SpliceAI scores every position of a
window in a single pass, so the *reference* landscape is cheap in a way the variant landscape is not.

**Stage 1, exhaustive.** All 203,120 positions of chr9:134,641,724-134,844,843 were scored with full
10 kb context, in 41 windowed passes, in 51 seconds. The sequence came from Ensembl as
chr9:134,636,724-134,849,843 — the gene plus exactly 5 kb of flank each side, so that every gene
position has real context rather than padding — SHA-256
`b229a1b532b97bb2130f2f82df69210dbe6dd0547a036fc12f204e832a5aae66`, no ambiguous bases.

Positions were split into intronic and exonic by MANE `ENST00000371817`: **194,678 intronic**, 8,442
exonic. Note that "intronic" here means intronic *with respect to MANE*, so an exon used only by
another transcript counts as intronic. That is deliberate — such an exon is a pseudoexon from MANE's
point of view — and it matters for reading the candidate list below.

**Pairing.** A pseudoexon needs an acceptor and, 50 to 250 bases downstream, a donor. Each intronic
position was paired with the best intronic donor in that range and the pair ranked by the product of
the two reference scores.

**Stage 2, targeted.** All three substitutions at every position of five chosen windows were scored,
**4,005 variants in total**, against the stage-1 reference. Reusing the stored reference halves the
work, and the reuse is checked rather than assumed: the first batch of every run recomputes the
reference inside the variant window and compares. Agreement was **4.1e-08**, which is what it should
be, since a SpliceAI score depends only on the 5,000 bases either side of its position.

## Result

### The technical control reproduced exactly

The two authentic splice sites `#203` used as internal positive controls returned bit-identical
values: acceptor **0.9969072341918945** at chr9:134,754,273 and donor **0.9948114156723022** at
chr9:134,754,326, scored here inside 5 kb gene chunks rather than a variant window. The scan fails
closed: it refuses to report anything if these drift by more than 0.01.

### The calibration landed between the two readings the issue prespecified

The known pseudoexon's own sites score **0.00296** (acceptor) and **0.00708** (donor) in the
reference, reproduced exactly. Against the intronic background those are the **99.76th and 99.77th
percentiles**.

The issue fixed two readings in advance: above the 99.9th percentile for both would make the
reference map a usable prior; below the 99th for either would make it useless. The result is in
neither band, and **the prespecification was incomplete** — that is a flaw in the criteria, recorded
rather than resolved by picking whichever reading flatters the method.

What the number means on its face: the sites of this one pseudoexon sit in the top quarter-percent of intronic
positions, but about 470 intronic
positions score higher on each axis, and **390 acceptor-donor pairs in the gene have a higher
product than the real one**. On this one example the reference map did not isolate the pseudoexon.
Whether the map is useful for ranking at all is **unvalidated**: a single confirmed pseudoexon cannot
establish detector performance, and these percentile statements are post hoc descriptions of one case,
not a performance estimate. The pairing also chose the wrong partner for the true acceptor,
preferring a donor at chr9:134,754,155 over the real one at 134,754,176, 21 bases away.

| intronic reference distribution | acceptor | donor |
|---|---|---|
| median | 6.0e-08 | 9.2e-08 |
| 99th percentile | 1.4e-04 | 1.7e-04 |
| 99.9th percentile | 0.0163 | 0.0340 |
| maximum | 0.694 | 0.760 |
| positions above 0.1 | 49 | 85 |
| positions above 0.5 | 3 | 2 |

### The top-ranked candidates include real exons, which is the scan's own validation

Of the top 50 ranked pairs, **six overlap an exon annotated on some COL5A1 transcript** by 20 bases
or more, out of 82 distinct annotated exons across the gene's 10 transcripts. One is an **exact
match**:

- **Rank 3, chr9:134,830,108-134,830,176, 69 bases.** This is `ENST00000371820`'s exon 64 — the
  second member of the mutually exclusive exon-64 pair that the GTEx dose-anchor work identified
  independently, from junction data rather than from sequence. A real, protein-coding, MANE-absent
  exon, recovered at rank 3 of 194,678 intronic positions.
- Ranks 17, 49 and 50 overlap exons carried by four protein-coding transcripts each but not by MANE.
- Ranks 15 and 18 overlap a long `protein_coding_CDS_not_defined` exon.

That the ranking surfaces exons which are genuinely used, without being told anything about
annotation, is the strongest evidence here that it is measuring something real. It also explains why
the known pseudoexon ranks only 391st without explaining it away: a pseudoexon that needs a
substitution to work is, by definition, *not* a good site in the reference. The map ranks real exons
first and latent ones lower, which is the behaviour one would want, and it means the map is better
at finding unannotated real exons than at finding activatable ones.

### The known pathogenic variant ranks first in its own region

All 303 substitutions in chr9:134,754,120-134,754,220 were scored. The variant the minigene assay
tested, **chr9:134,754,178 C>T, ranks first**, with a donor gain of **+0.868** at 134,754,176 — the
site the experiment demonstrated.

| rank | substitution | gain | new site |
|---|---|---|---|
| **1** | **134,754,178 C>T** (the reported variant) | **donor +0.868** | 134,754,176 |
| 2 | 134,754,126 A>G | donor +0.725 | 134,754,125 |
| 3 | 134,754,155 T>G | donor +0.708 | 134,754,155 |
| 4 | 134,754,158 T>A | donor +0.557 | 134,754,155 |

This is the sharpest calibration the available evidence allows, and it was prespecified as reportable
whatever it showed. It also carries its own warning: **three other substitutions in the same 101
bases score above 0.5**, and none of them has been reported in anyone. A high score is not a
pathogenic variant.

### Four novel windows, and single bases that would complete them

The top novel candidates were saturated. In each, one or more single substitutions push a latent site
past SpliceAI's 0.8 threshold:

| candidate | interval | length | in frame | strongest substitution | gain |
|---|---|---|---|---|---|
| 1 | chr9:134,801,084-134,801,314 | 231 | yes | 134,801,183 C>G | donor **+0.850** |
| | | | | 134,801,083 G>A | acceptor +0.792 |
| 2 | chr9:134,747,178-134,747,406 | 229 | no | 134,747,257 G>T | donor **+0.968** |
| 4 | chr9:134,689,164-134,689,291 | 128 | no | 134,689,159 G>T | acceptor +0.583 |
| 5 | chr9:134,811,688-134,811,933 | 246 | yes | 134,811,846 A>T | donor **+0.947** |
| | | | | 134,811,686 A>G | acceptor **+0.905** |

Candidate 5 is the most striking: separate single substitutions would create an acceptor at +0.905
and a donor at +0.947, at either end of a 246-base in-frame interval.

Across all 4,005 variants scored, **8 exceed a gain of 0.8 (0.2%), 32 exceed 0.5 (0.8%) and 88
exceed 0.2 (2.2%)**. These windows were chosen for already carrying strong latent sites, so that
rate is enriched by construction and is **not** a gene-wide or genome-wide rate.

### Two of the predicted activators exist in people, as singletons

All 32 substitutions with a gain above 0.5 were looked up in gnomAD v4.1 genomes (76,215 genomes,
aggregate counts only). **Two are observed, both as single heterozygous alleles:**

| variant | predicted effect | gnomAD v4.1 genomes |
|---|---|---|
| chr9:134,801,083 G>A | acceptor gain +0.792 at 134,801,085 | AC 1 / AN 152,252, PASS |
| chr9:134,747,229 G>A | acceptor gain +0.612 at 134,747,231 | AC 1 / AN 152,158, PASS |

The other 30 are absent, **including the known pathogenic variant**, which is the control one would
want: a variant that causes disease in a reported family is not in a population reference.

A prediction plus a singleton is a hypothesis and nothing more. Neither of these variants has been
connected to any phenotype, in anyone, by anything in this repository.

## Interpretation

- **Descriptive observation, not validated performance.** The one pseudoexon with experimental
  support sits at the 99.76th percentile with 390 better-looking pairs ahead of it, while a used
  alternative exon ranks third. Read post hoc, that suggests the map reflects site quality more than
  whether a site is activated. It rests on one pseudoexon and one exon match, and neither detector
  performance nor ranking usefulness has been validated.
- **Saturation inside a chosen window ranked the known variant first.** It ranks first of 303 in its
  own region, and the method finds plausible single-base activators elsewhere at similar scores.
  That is one example, not a performance estimate.
- **A shortlist from the reference map would have missed the one case with experimental support.**
  This section originally proposed ranking intervals cheaply and then saturating only those. The
  later full scan undercuts that: only 394 positions in the gene exceed a reference score of 0.05,
  while that pseudoexon's own sites score 0.003 and 0.007. The combination is therefore not
  supported by this case, and full saturation was run instead (see the finished-scan sections).

## The full scan: set up, measured, and not finished here

The targeted stage leaves the obvious question open, and the reference map's own calibration says
why it cannot be dodged: **the confirmed pseudoexon's sites score 0.0030 and 0.0071, while only 394
positions in the whole gene exceed 0.05.** Any shortlist built from latent score would have missed
the one case known to be real. Prioritising cannot substitute for saturating.

**Throughput was measured at every batch size**, five models, 10,101-nt window, four CPUs:

| batch | seconds per variant | hours for the gene |
|---|---|---|
| 32 | 0.441 | 73 |
| 64 | 0.358 | 60 |
| **96** | **0.318** | **53** |

`scripts/run_full_col5a1_saturation.py` walks the gene in 2,000-position blocks, one shard cache per
block, and stops cleanly when a time budget runs out; re-running continues from the cache, on this
machine or another. `--report-only` prints progress without scoring anything. Planning intronic
positions only against MANE gives **584,034 variants**.

Running it end to end found two faults that estimating never would have:

- **The gene's first and last 50 bases could not be scored at all.** A variant needs 5,000 bases of
  context either side *plus* the 50-base report radius, so a sequence fetched with 5,000-base flanks
  cannot saturate the edges of what it covers. The run died on the gene's first position. The fix is
  a sequence fetched with flanks of 5,050 (SHA-256
  `1e6e2c52e3bac1df57d01d2a2b436be4bb6d5e976e6f9f4ef7adb15daf6d61dd`, verified to contain the
  original window as its inner slice), and the driver now states and excludes any position its
  sequence cannot support rather than failing part-way.
- **The stored-reference reuse could silently slice out of range.** The stored scan begins at the
  gene's first position, so a variant near that edge asks it for scores it never computed. The
  reference is now recomputed for any batch the stored array cannot cover, instead of comparing a
  delta against the wrong positions.

With those fixed the driver runs clean: **1,344 variants scored, 0 positions excluded, stored
reference agreeing with recomputation to 3.73e-09, about 51.5 hours remaining.**

**Running it on Modal: about 30 minutes and about $6.** The driver already cuts the gene into 102
independent blocks with one cache shard each, and nothing in a block depends on another, so one
container per block turns 52 serial hours into roughly half an hour of wall time.
`scripts/modal_full_saturation.py` maps the blocks over containers and commits each shard to a
volume. At Modal's published Functions rates — $0.0000131 per physical core-second and $0.00000222
per GiB-second, read 2026-12-25 — the whole scan is **$4.87 of CPU and $1.65 of memory, about
$6.52**, or roughly $11 if the measured throughput came from four physical cores rather than two.
Modal's Starter plan includes $30 of compute a month, so the scan should fall inside it. The
step-by-step runbook, including what happens when a container dies, is in
[issue-205-modal-runbook.md](issue-205-modal-runbook.md). **That file
has not been run**: this container cannot reach modal.com, so its API calls are written from Modal's
documented interface and are unverified. The arithmetic and the block plan are tested offline; the
decorators are what to expect to debug.

**What did not happen: the scan was not finished.** This container cannot hold a 53-hour job — a
background command here is stopped shortly after each reply, and the container is reclaimed when the
session goes idle — so the cache holds 0.2% of the gene. Finishing it needs a machine that can run
unattended for a couple of days; the script, the cache format and the inputs are all that requires.
Whether to spend that time is an owner decision and is not taken here.

## The ClinVar cross-reference

A scan output alone says what *would* happen to a hypothetical allele. ClinVar says which letters
have actually been seen in patients and what laboratories made of them, so crossing the two is what
turns the list into statements about real reported variants. It was built and tested ahead of the
scan finishing, and run the moment the results landed.

**What ClinVar holds for this gene.** 4,543 records, 4,040 of them single substitutions with a
canonical SPDI, 4,038 inside the gene (S627). Positions were taken from ClinVar's normalised SPDI
rather than parsed out of HGVS titles, and **every one matched the GRCh38 reference base this
project scored against — zero mismatches**, which is the check that the two datasets describe the
same coordinates.

Sorted by distance from the nearest *annotated* exon of any of the gene's ten transcripts — not
merely the nearest MANE exon — they divide into three groups that answer different questions:

| group | deeper than 50 bases | within 50 bases | what it is for |
|---|---|---|---|
| unresolved — uncertain, conflicting, unclassified | **26** | 155 | the targets |
| benign or likely benign | **330** | 828 | the control this work has lacked |
| pathogenic or likely pathogenic | **1** | 66 | pipeline checks |

Depth matters because a variant two bases from an exon disrupts the splice site that is already
there — a different and far easier mechanism than creating a new one in the middle of an intron.
The 66 pathogenic variants near exon boundaries are mostly canonical sites that any predictor
should catch; they are reported separately so they cannot flatter the headline.

**The 330 benign deep-intronic variants are the important half.** Until now this work had one
minigene-supported pseudoexon and therefore, as `#203` recorded and this report repeated, no
measure of how often the predictor calls variants that are probably harmless. Several hundred
deep-intronic variants that laboratories have labelled benign give one rough measure: the share of
them that scores above a threshold. That share is a **positive-call rate among benign-labelled
variants**, not a validated false-positive rate, for reasons given where it is reported below.

### A second reference point, found by looking rather than by choosing

Crossing the two sets before the scan finished turned up something the scan had not been pointed at.
Exactly **one** ClinVar variant is both deep-intronic and pathogenic once depth is measured from any
annotated exon, and it is
`NM_000093.5(COL5A1):c.4555-791G>A` — chr9:134,821,306 G>A, **Likely pathogenic, 791 bases from any
MANE exon**. It was found by crossing the databases, not by being picked after its score was seen.

Scored here, it gives a **donor gain of +0.696** at chr9:134,821,307, above the 0.5 threshold. The
other two possible substitutions at that same position score **+0.032 and +0.009**, so the
prediction is specific to the base change that was actually reported rather than to the
neighbourhood (E354).

That is a second reference point, from a different source and a genuinely deep position, to set beside
the minigene variant ranking first of 303 in its own window. It is **weaker evidence than it first
looked**. ClinVar's review status for this record is *no assertion criteria provided*, the lowest
level, the listed condition is "Syndromes with major joint hypermobility", not classic EDS, and no
functional splicing evidence for it was identified in this work. A ClinVar *Likely pathogenic* label
is a submitter's classification, and it is not known whether it rests on splicing at all. So it is
**not an independent true positive**. A prediction that agrees with an unexplained label is
consistent with the method working, and cannot be counted as a test of it. It says nothing about
specificity.

One further variant, chr9:134,830,117 G>A, is deep inside a MANE intron but is not deep by the
measure used here. It carries conflicting classifications and scores **+0.008** — nothing. It is
worth one note and no more: it sits inside chr9:134,830,108-134,830,176,
the MANE-absent alternative exon 64 that this scan ranked third in the whole gene and that the GTEx
junction work identified independently. A variant that laboratories disagree about, inside an exon
that MANE does not list, is a coincidence worth recording and not a finding.

## The scan finished, and what it found

The full saturation scan ran to completion on Modal on 2026-12-25: **584,034 variants, 102 blocks,
about 45 minutes wall-clock** across a pool that autoscaled past the 28 containers visible mid-run.
Every block committed to the volume; nothing was lost and nothing had to be recomputed.

### Two reference points reproduced exactly

The cloud scan was not told where the answers were. Queried afterwards at the two positions that
have some outside support, it returns:

| position | change | donor gain | expected | source of the expectation |
|---|---|---|---|---|
| chr9:134,754,178 | C>T | **0.868** | 0.868 | HEK293T minigene assay, the one COL5A1 pseudoexon with experimental support |
| chr9:134,821,306 | G>A | **0.696** | 0.696 | ClinVar *Likely pathogenic*, no assertion criteria, no functional evidence found; reference point only |

Identical to the figures obtained here by two different routes on different hardware. At both
positions the other two possible substitutions are dead — 0.001 and 0.028 at the first, 0.009 and
0.032 at the second — so the signal attaches to the base change that was actually reported, not to
the neighbourhood.

### The positive-call rate among benign-labelled variants

`#203` and the earlier sections of this report said no such measure existed. From the **330
deep-intronic ClinVar variants that laboratories have labelled benign or likely benign**, all of
them now scored, the share that the predictor calls positive is:

| threshold | benign deep-intronic variants above it | rate |
|---|---|---|
| 0.2 | 2 of 330 | 0.61% |
| 0.5 | **0 of 330** | **0%** |
| 0.8 | 0 of 330 | 0% |

Zero of 330 at the 0.5 threshold, against two reference points scoring 0.696 and 0.868. Every one of
the 4,038 in-gene ClinVar substitutions was scored, and **zero were excluded for a reference-base
mismatch**.

**This is not a validated false-positive rate.** It is the proportion of positive calls among
variants that ClinVar submitters labelled benign. A benign label is not proof that a variant creates
no pseudoexon: most such labels rest on population frequency or on absence of evidence, and a
variant common enough to be called benign on frequency grounds is unlikely to be a strong
activator in the first place. The control set is therefore favourable to the predictor by an unknown
amount, was not selected to be a representative sample of deep-intronic substitutions, and has only
one confirmed positive and one weak reference point to set against it. It is a rough
consistency check that is better than nothing, and nothing more.

### One deep-intronic variant of unknown significance scores close to the two reference points

Of the **26 unresolved deep-intronic variants** — the actual targets, variants found in patients and
filed as uncertain, conflicting or unclassified — exactly one appears anywhere in the top 40
unresolved variants gene-wide:

**`NM_000093.5(COL5A1):c.2088+188G>A` — chr9:134,765,922 G>A, Uncertain significance,
188 bases from the nearest annotated exon, donor gain +0.641** at the position that would become the
new donor. Mechanism corrected below: an extension of an authentic exon, not a new pseudoexon.

The other two substitutions at that same position score **0.002 and 0.001**: the prediction is
specific to the reported change. At 0.641 it scores **below both reference points** (0.696 and
0.868), not within their range, and above every one of the 330 benign-labelled controls. That makes
it the highest-scoring unresolved deep-intronic variant, and nothing stronger than that.

The other 25 unresolved deep-intronic variants scored low enough not to reach the top 40 at all.
This is one candidate, not a list.

### Checked afterwards: it is an exon extension, not a pseudoexon

The paragraph above was written before looking at what surrounds the position, and the framing
needs correcting. chr9:134,765,922 lies 188 bases past the end of an authentic exon,
chr9:134,765,681-134,765,734, whose acceptor scores **0.9965** and donor **0.9937** in the
reference. The only strong acceptor in range is that authentic one, 242 bases upstream. So the
mechanism the score describes is a **second, competing donor 188 bases downstream of a near-perfect
authentic donor**, which would retain intronic sequence at the end of an existing exon (a
frameshift, since 188 is not a multiple of 3), and not a free-standing pseudoexon like c.1774-95C>T,
which created both of its own sites in the middle of an intron.

That is a weaker proposition. A donor gained at +0.641 has to outcompete one already at 0.994 on the
same acceptor, and the score does not say how often it would. The variant is absent from gnomAD v4.1
genomes (checked), which fits a rare variant and says nothing about effect. The benign-labelled
control result is unaffected, since the 330 benign controls were scored by the same gain statistic, but the
confirmed-pseudoexon comparison (0.868) is less close a precedent for this variant than it first
looked. It remains the one unresolved deep-intronic variant that scores above every benign-labelled control;
it is a weaker hypothesis than "creates a pseudoexon" implied.

### What that one candidate is and is not

It is a hypothesis with a rough positive-call rate among benign-labelled variants behind it, which is
more than this project could say about anything in deep intronic COL5A1 yesterday. A laboratory could test it in a minigene assay
of the kind that settled c.1774-95C>T, and that assay is the only thing that would make it a finding;
the assay would need to read out donor competition at the end of the authentic exon.

It is not a diagnosis, a reclassification, or a statement about whoever carries it. ClinVar's
aggregate record gives no identifiable person, and none is the subject of this work. Nothing here
should be communicated to any patient or clinician as evidence about this variant, and this project
is not in a position to do so.

## What is prespecified and what is exploratory

**Prespecified in the issue:** the technical controls (the two authentic splice sites reproduced to
within 0.01), the calibration of the reference map against the one pseudoexon with experimental
support, and the saturation of its own window. The calibration landed between the two prespecified
bands and **stays inconclusive**; nothing below resolves it.

**Exploratory, chosen or defined after the scan or while it ran:** the ClinVar cross-reference and
every number derived from it (the depth cut of 50 bases, the benign-labelled positive-call rate, the
reference-point comparison, the single unresolved candidate), the gnomAD lookups, the exon-extension
reading of that candidate, and the annotated-exon overlap check. These are descriptive. None of them
had a decision threshold fixed before the data were seen, and none should be cited as a tested
prediction.

**Verification.** The scan outputs, ClinVar inputs and cross-reference JSON are in a private Hugging
Face dataset and not in this repository, so a reviewer without access cannot recount them. Every
count in this report is regenerated by the committed scripts from those files: the cross-reference
runbook gives the three commands, and the scan can be recomputed from the Ensembl sequence by the
Modal app at roughly $9. Until someone independent has done that, the reported counts rest on the
author's run.

## What this does not establish

- **A prediction is not splicing.** One scored variant, `c.1774-95C>T`, has experimental support: a
  HEK293T minigene assay showed it inserts a 139-bp pseudoexon, with no patient RNA or protein.
  No splicing assay for any other scored variant was identified in the sources consulted here, and
  ClinVar submitter evidence was not reviewed, so the absence of one found is not evidence that none
  exists. This work shows no variant to alter splicing in a person.
- **This work establishes no disease link for any variant.** Links that exist come from their own
  sources and were not evaluated here: `c.1774-95C>T` is reported with a minigene assay in a published
  report, and ClinVar records carry submitters' classifications of varying review status. The two
  gnomAD singletons are predictions with a population observation attached, not findings about those
  individuals, who are not identifiable from aggregate counts and are not the subject of this work.
  No clinical inference follows and none should be drawn.
- **The positive-call rate among benign-labelled variants rests on labels, not experiments, and is not a validated false-positive rate.** The 0 of 330 figure is measured
  against ClinVar's benign calls, many of which rest on population frequency rather than on any
  splicing assay. A frequency-based benign label is weak evidence that a variant creates no
  pseudoexon, so the control flatters the predictor to an unknown degree.
- **The prespecified criteria did not cover the result**, as recorded above. The 99.76th percentile
  falls between the two readings fixed in advance.
- **MANE is the only reference frame for "intronic"**, so several candidates are exons of other
  transcripts rather than pseudoexons, and the candidate list must be read with that in mind.
- **Plus strand only, GRCh38 only, one predictor only.** COL5A1 is on the plus strand, so no reverse
  complement was needed, but no second predictor was run and no conservation or branchpoint evidence
  was brought to bear.
- **A 50-to-250-base length window and a 20-base annotation-overlap threshold are conventions.**
  Neither was tuned, but neither is derived from anything either.

## Reproduction

```
python3 scripts/scan_col5a1_pseudoexon_sites.py \
    --fasta data/issue-205-pseudoexon-scan/col5a1_gene_window.fa \
    --window-start 134636724 --gene-start 134641724 --gene-end 134844843 \
    --transcript ENST00000371817 \
    --npy-out data/issue-205-pseudoexon-scan/reference_scores.npz \
    --json-out data/issue-205-pseudoexon-scan/reference_scan.json

python3 scripts/saturate_col5a1_candidate_windows.py \
    --fasta data/issue-205-pseudoexon-scan/col5a1_gene_window.fa \
    --window-start 134636724 --from 134754120 --to 134754220 \
    --cache data/issue-205-pseudoexon-scan/saturation_known.jsonl \
    --reference-scores data/issue-205-pseudoexon-scan/reference_scores.npz \
    --budget 304 --json-out data/issue-205-pseudoexon-scan/saturation_known.json
```

The four candidate windows use the same command with `--from`/`--to` of 134801034-134801364,
134747128-134747456, 134689114-134689341 and 134811638-134811983, a shared cache, and `--budget`
large enough to finish each. A run stops at its budget and the next resumes from the cache, which is
how the scan fits inside a time limit.

Inputs are gitignored: the 213 kb FASTA, a 1.6 MB compressed score array, 4,005 cached variant
records, and the annotated-exon set. The gnomAD lookup streams the public chromosome 9 genomes VCF by
tabix index; it takes a few minutes and downloads nothing to keep.

Offline tests: `tests/test_issue205_pseudoexon_scan.py` (23) and
`tests/test_issue205_saturation.py` (16). No test loads a model or touches the network.

## Authorisation, and what has and has not been reviewed

**Authorisation for the work that left the repository.** Each of these was requested or approved by the
repository owner in the project thread, in the owner's own words, on 2026-12-25 unless stated:

- *The cloud run.* The owner asked for "a modal run with pricing info", was given the estimate
  (about $6.50 to $11.40, and about $9 at the measured rate), and answered "Go for it". The run used
  the owner's Modal account and the owner's own machine to launch it. The owner confirmed that it
  should survive a closed laptop and not lose work.
- *The external backup.* The owner wrote: "ensure the data we need is backed up to hugging face".
- *The destination and its visibility.* The owner named the dataset repository, `lurifaxel/eds`, and
  chose **private**, and ran the upload from their own machine with their own login. Nothing was
  uploaded by an automated agent, and no credential was handled by one.

These are statements of what was asked and approved, taken from the thread; they are not independent
records, and a reviewer who needs more should ask the owner.

**What review has covered.** Two independent reviews of the pull request contents (code, reports,
registry rows, tests, the backup script) and an automated code review on a related change. Corrections
from them are made. **No reviewer has verified the private outputs or any count derived from them**:
the scan blocks, the ClinVar inputs and the cross-reference JSON sit in a private dataset and on the
owner's machine. Every reported count is regenerated by the committed scripts from those files, but
has been run only by the author. The calibration result, a percentile that fell outside both
prespecified bands, remains unresolved and should be checked by someone who did not write the
criteria.
