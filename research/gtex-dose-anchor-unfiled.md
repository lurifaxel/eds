# COL5A1 has no common-variant expression dose handle in dermal tissue, but a strong splicing one

**Issue:** this analysis was carried out under a plan that was written but never filed as an issue. **The issue itself could not be
filed:** three attempts to open it on GitHub were refused by the session's automated policy classifier.
The plan and its criteria are reproduced verbatim in the appendix below so the prespecification is on
the record, and the honesty note about criteria ordering is kept with it.

**Status:** provisional. Independent review pending. Qualified genetics review necessary and not obtained.

## Question

`#191` concluded that no human dose-to-function anchor exists for COL5A1: carriers of a premature
termination allele lose roughly half their transcript, but no human measurement connects a *graded*
change in COL5A1 expression to a *graded* soft-tissue phenotype. `#201` closed by restating the same
gap in its own words — sequence conservation at a regulatory site is not a dose effect.

GTEx v10 publishes, for every gene and tissue, cis-QTL effect sizes on interpretable scales, plus SuSiE
fine-mapped credible sets. Pan-UK Biobank, already queried in `#202`, gives soft-tissue phenotype
associations for common variants. The question is whether those two together supply the missing anchor.

## Method

Three public release archives were streamed from `storage.googleapis.com/adult-gtex` and filtered for
`ENSG00000130635` without being stored whole: the eQTL and sQTL per-tissue `eGenes`/`sGenes` tables, and
the SuSiE fine-mapping summaries for both. Median expression came from the v10 gene median TPM table.
Phenotype association used the same thirteen-phenotype Pan-UKB panel and the same script as `#202`.
Splice prediction used the SpliceAI pipeline calibrated in `#203`, unchanged. Reading-frame consequences
were computed from the Ensembl MANE transcript.

**One release-format trap is recorded because it cost a run.** GTEx names every archive `.tar`, but the
`single-tissue-cis-qtl/` archives are gzip streams while the `susie-qtl/` ones are plain tars. Opening
either in the other's mode fails, with `not a gzip file` or `invalid header` respectively. The harvest
script now sniffs the first two bytes rather than assuming, and a test exercises both.

**A coordinate convention is verified rather than assumed.** GTEx sQTL phenotypes are LeafCutter
intron-excision ratios named `chr:start:end:cluster:gene`, where `start` is the last base of the upstream
exon and `end` the first base of the downstream exon. That reading was confirmed by checking that each
implied intron begins `GT` and ends `AG`, and that one junction's downstream anchor coincides exactly with
an annotated exon start. Under the alternative reading the dinucleotides do not resolve. The check runs
inside `scripts/analyze_col5a1_cassette_exon_frame.py` and is reported with every result.

## Result

### COL5A1 expression is not a common-variant trait in the tissues that matter

COL5A1 reaches eGene significance (`qval < 0.05`) in **14 of 50 tissues**. It does so in **neither
cultured fibroblasts nor either skin tissue**, and in those three it has no significant variant-gene
pair at all.

| Tissue | Median TPM | eGene q | Top-variant aFC (log2) | Fold change |
|---|---:|---:|---:|---|
| Cells — cultured fibroblasts | 188.7 | 0.140 | −0.078 ± 0.107 | ×0.95 (95% CI ×0.82–×1.10) |
| Skin — sun exposed | 16.9 | 0.094 | +0.184 ± 0.120 | ×1.14 (×0.97–×1.34) |
| Skin — not sun exposed | 16.1 | 0.146 | −0.125 ± 0.319 | ×0.92 (×0.59–×1.42) |

Cultured fibroblasts are the **third-highest COL5A1-expressing tissue in GTEx** at 188.7 TPM, behind only
endocervix and uterus, so this is not a detection floor. Nor is it a sample-size floor: in the same
fibroblast data, COL5A2 is an eGene at `qval = 4.4 × 10⁻²⁰` with 576 significant pairs, and COL1A2 at
`qval = 0.041`. The absence is specific to COL5A1.

The fourteen tissues where COL5A1 *is* an eGene are mostly tissues where it is barely expressed. Eight of
them sit below 3 TPM — seven brain regions and skeletal muscle — so criterion 6, which was fixed in
advance, applies to eight of the fourteen. Reading them in turn:

- **Nerve — tibial**, 66.8 TPM, is the best-powered connective-tissue-bearing tissue with a significant
  eGene, and its effect is small and in the *upward* direction: aFC +0.152 ± 0.069, that is ×1.11 with a
  95% interval of ×1.01 to ×1.22, for rs13294483. The interval excludes 1, consistent with
  q = 4.2 × 10⁻⁷; it is a real effect of about a tenth.
- **Three further well-expressed tissues** reach eGene significance and are listed here for completeness
  rather than selected: oesophageal gastro-oesophageal junction, 79.8 TPM, q = 0.017, ×1.02
  (×0.88–×1.19); lung, 45.0 TPM, q = 0.0087, ×0.74 (×0.38–×1.45) on a variant at 1.2% minor-allele
  frequency; and skeletal muscle, which is on criterion 1's tissue list, q = 0.011, ×0.71 (×0.53–×0.94)
  — but at 2.3 TPM, so criterion 6 applies to it as it does to the brain regions.
- **Cells — EBV-transformed lymphocytes** carries the largest aFC among the significant eGenes, −1.615 ± 0.324,
  ×0.33, for rs74400012 — and it is the only credible set in the eQTL fine-mapping that reaches
  `pip ≥ 0.5` on a single variant (`pip = 0.98`, credible set of one). At 5.58 TPM this is a fold change
  on a near-floor denominator in a transformed cell line, which is exactly the case criterion 6 was
  written to catch. It is reported and not carried forward.
- **Colon — sigmoid** at 108.8 TPM has aFC +0.657, ×1.58 (×0.93–×2.67), but on a variant carried by ten
  donors at 1.2% minor-allele frequency, so it bounds nothing.

**Criterion 1 is not met.** No connective-tissue-bearing tissue has a COL5A1 eQTL credible set with a lead
variant at `pip ≥ 0.5`. Nerve tibial, the only such tissue with any credible set, leads at `pip = 0.170`
within a set of eleven variants. The remaining `pip ≥ 0.5` sets are in brain and in lymphoblastoid cells.

**This answers the question that was asked, in the negative — but the honest version of the answer is
about point estimates, not about bounds.** The largest common-variant *point estimate* anywhere in GTEx
dermal tissue is ×1.14, a seventh of the halving that haploinsufficiency represents, and in fibroblasts it
is ×0.95. The 95% *bounds* are looser and do not exclude much: the fibroblast lower bound is ×0.82, about
a third of the haploinsufficiency step, and the non-sun-exposed skin interval runs ×0.59 to ×1.42, which
excludes almost nothing — it rests on a variant carried by 24 donors.

So two things are true at once and only the first supports the conclusion. **No common variant in GTEx
dermal tissue is estimated to move COL5A1 expression by anything like the haploinsufficiency step, and
none reaches significance there at all** — which means there is no variant to carry into a phenotype test
as a graded dose, which is what the anchor required. But these data do not *exclude* a common dermal
variant of, say, a third of that step; they have not found one. **GTEx cannot supply the anchor `#191`
asked for, and the gap stays open.**

### COL5A1's common-variant regulation is at the level of splicing

The same gene behaves entirely differently for splicing. COL5A1 is a significant **sGene in 18 of 48
tissues**, and this time the list includes the tissues that matter: cultured fibroblasts
(`q = 5.0 × 10⁻⁶`), both skin tissues (`q = 0.028` and `q = 0.042`), both arteries, subcutaneous and
visceral adipose, tibial nerve, oesophageal muscle, atrial appendage, thyroid and colon.

One variant dominates. **rs7871741, chr9:134,832,803 A>G (GRCh38)**, is the single member of a credible
set with `pip ≥ 0.95` in **14 tissues**, and in **six** of those it is also the gene-level top sQTL
variant. (It is the top variant in a seventh, adrenal gland, which is not a significant sGene and is left
out of the count. It is *not* the top variant in skin, where the lead is rs61566377 at a different
intron.) The six:

| Tissue | Median TPM | sGene q | Slope per G allele | In-sample AF |
|---|---:|---:|---:|---:|
| Nerve — tibial | 66.8 | 2.0 × 10⁻²¹ | −0.926 ± 0.066 | 0.085 |
| Artery — tibial | 59.1 | 4.0 × 10⁻⁹ | −0.682 ± 0.074 | 0.090 |
| Artery — aorta | 83.3 | 1.2 × 10⁻⁵ | −0.769 ± 0.100 | 0.081 |
| Adipose — subcutaneous | 33.5 | 1.5 × 10⁻⁵ | −0.623 ± 0.077 | 0.086 |
| Spleen | 22.3 | 7.4 × 10⁻³ | −1.070 ± 0.145 | 0.092 |
| Thyroid | 16.4 | 0.049 | −0.540 ± 0.094 | 0.079 |

Skin — not sun exposed is the fourteenth credible-set tissue most relevant here. COL5A1 is a significant
sGene there (q = 0.028) on a different lead variant, rs61566377, and rs7871741 holds a separate credible
set of one at `pip = 0.984` with in-sample allele frequency 0.081.

Credible sets of size one at `pip ≈ 1` mean the data single out this variant rather than a linkage block.
Of the 18 tissues with any COL5A1 splice-QTL credible set, no other variant appears in more than two.

### What rs7871741 does to the transcript

The variant is **deep intronic on the MANE transcript**: `ENST00000371817.8:c.5137-2168A>G`, in intron 64
of 65. The two junctions it controls, chr9:134,830,176→134,832,742 and chr9:134,832,891→134,834,971, are
both canonical `GT…AG` and describe a splicing path that MANE does not take. Reconstructing that path
requires care, because COL5A1 carries a **mutually exclusive exon-64 pair** and the first reading of these
coordinates is the wrong one.

- MANE `ENST00000371817` uses exon 64 at chr9:134,829,976–134,830,044.
- `ENST00000371820`, a second full-length protein-coding transcript of the same 1,838 residues, uses exon
  64 at chr9:134,830,108–134,830,176 — also 69 bases, **ending exactly at the upstream junction's donor**.
- GTEx's own phenotype list for this gene contains junctions into *both* (`134825904:134829976` and
  `134825904:134830108`), so both exons are used and quantified.

So the upstream donor is an annotated exon end — of the sibling transcript, not of MANE. The path is
exon 63 → **alternative exon 64** → the cassette exon at chr9:134,832,742–134,832,891 → the annotated
start of exon 65. Because the two exon-64 variants are both 69 bases, the swap is length- and
frame-neutral, and **the insertion relative to either transcript is the 150-base cassette alone.**

An earlier version of this report read the same coordinates as a 132-base *extension* of MANE exon 64,
giving a 282-base insertion. That reading requires retaining the 63-nucleotide intron between the two
exon-64 variants, which produces no junction and so cannot be what junction data show. It is recorded here
because the analysis script originally anchored on MANE alone and manufactured the extension by
construction. The extension branch has since been removed outright. The script now places the donor on an
annotated structure before it translates anything: on the exon end of this transcript or of any
protein-coding sibling, or, failing that, inside an annotated exon as an alternative donor, in which case
the coding offset runs through the partial exon and nothing upstream of the cassette is inserted. A donor
that falls in an intron of every annotated transcript is reported unresolved rather than reconstructed,
because the only way to bridge it is to assume the intervening intron is retained — which, again, produces
no junction. Reaching back to the previous exon end would also translate intronic bases and could call a
path unproductive on a stop the spliced transcript never sees. Tests cover all four outcomes. The COL5A1
junction reported here is unaffected: the donor is the sibling's exon end, the insertion is 150 bases, and
the first stop is at codon 4.

The cassette exon is **partly annotated**, not novel: chr9:134,832,742–134,832,876 is ENSE00001950555,
exon 4 of the retained-intron transcript `ENST00000465877`, so 135 of its 150 bases and its acceptor are
annotated, and only the donor 15 bases further 3′ is not. That is the same exon in which VEP places
rs7871741 as `n.510A>G`. rs7871741 sits at base 62 of it.

The insertion begins after coding base 5,136, an exact codon boundary — consistent with the HGVS
`c.5137-2168` — and is a multiple of three. But **it carries an in-frame stop at its fourth codon**,
`GTT TGC CCG TAA`:

```
V C P * G S R G C V * K R G V R R * P W D C S V F P R P W E G P G P R P A A H F G L F L V A S V E K
```

So the alternative path is **unproductive**: transcripts taking it terminate three residues past Leu1712
and are premature-termination substrates, not protein. (The preceding residue is Leu, not Gly; the
nearest glycine is p.1710.) This conclusion held under the wrong structural reading too — that one
terminated at codon 13 — so it does not depend on which exon 64 is used, and the corrected reading makes
it stronger, not weaker.

The slope is negative in every tissue where rs7871741 leads, for whichever of the path's two junctions
leads there (the aorta row reports the upstream junction, the other five the downstream one; the per-gene
table carries only one row per tissue, so both junctions are never seen side by side). **The G allele
therefore reduces use of the unproductive path**, and the common A allele promotes it.

### SpliceAI does not see it, and the contrast is informative

Run on the same pipeline that recovered the `#203` pseudoexon with a donor gain of +0.868, rs7871741
produces **no change at all**: the largest delta anywhere in a 10 kb scored window is 0.0038, against a
published calling threshold of 0.2. The internal positive control in the same run is clean — the
authentic exon 65 acceptor scores 0.986 in both reference and variant — so the run is valid.

The cassette exon's own splice sites score very low in the reference: acceptor 0.0052 at 134,832,742 and
donor 0.0052 at 134,832,891. SpliceAI barely recognises this exon exists.

Several readings are consistent with that and this analysis separates none of them. An exonic splicing
enhancer or silencer is one; a change in RNA secondary structure around a weakly defined exon is another;
an effect on a branchpoint or polypyrimidine tract is a third. What they have in common is that SpliceAI
scores splice-site definition from sequence and is not trained to score regulatory-element binding, so a
near-zero delta is uninformative about them. That characterisation is a statement about the model's
objective, not a cited benchmark: no published evaluation of SpliceAI on exonic splicing regulators is
registered in this repository's sources, and one should be before the claim is leaned on.

The exonic-regulator reading is the most economical given that the variant sits inside the regulated exon
and that fourteen tissues agree on a credible set of one. **Fourteen tissues is not fourteen independent
replications**, though: GTEx tissues come from a largely overlapping donor set, so this is one donor set
measured fourteen times. One unreported detail cuts in the report's favour and is recorded for balance —
the largest acceptor loss anywhere in the scored window, 0.0033, falls exactly on the cassette acceptor at
134,832,742, which is direction-consistent with the sQTL at a magnitude far too small to call.

### How much transcript the unproductive path actually carries: a few percent

This measurement was added after the rest of the report, once an automated reviewer forced the
access question above to be answered properly. It is the quantity the dose argument turns on, and
it is **not** flattering to the earlier framing in this report.

GTEx's open per-sample junction counts give the share of spliced reads at the exon-64 region that
enter the cassette. Across 65 tissues and 14,078 samples with at least 20 spliced reads over the
region, the median tissue sits at **1.8%**. In the tissues that matter:

| Tissue | Samples | Median share | Mean | Highest sample | Samples above 5% |
|---|---:|---:|---:|---:|---:|
| Spleen | 274 | 8.9% | 9.4% | 29.2% | 213 |
| Nerve — tibial | 670 | 3.9% | 4.4% | 26.8% | 226 |
| Thyroid | 607 | 3.4% | 4.4% | 33.3% | 195 |
| Adipose — subcutaneous | 713 | 3.3% | 4.3% | 28.6% | 229 |
| Artery — aorta | 472 | 2.7% | 3.2% | 33.6% | 63 |
| Artery — tibial | 691 | 2.5% | 2.9% | 19.4% | 107 |
| Skin — sun exposed | 679 | 1.3% | 2.7% | 27.3% | 122 |
| Skin — not sun exposed | 583 | 0.6% | 1.8% | 14.3% | 46 |
| **Cells — cultured fibroblasts** | **652** | **0.6%** | **0.7%** | **5.8%** | **1** |

**The tissue that matters most for cEDS carries the least of it.** Cultured fibroblasts have by far
the deepest coverage over the region, a median of 556 spliced reads against 49 to 229 elsewhere, and
the lowest inclusion share of any well-sampled tissue: a median of 0.6%, with exactly one sample out
of 652 above 5%.

**These are steady-state shares, and the path they describe is an NMD substrate.** The structural
section puts the first stop at codon 4 of the reconstructed path, which makes the isoform a textbook
nonsense-mediated decay target, and NMD substrates are under-represented in RNA-seq in proportion to
how fast they are destroyed. So 0.6% is how much of the *surviving* RNA takes the unproductive path,
not how much newly made transcript was diverted into it. Kovalak and colleagues make exactly this
point and measure the gap directly, by sequencing post-splicing, pre-translational mRNPs: the flux
through known AS-NMD pathways is substantially higher than RNA-seq captures, and for many known
targets the decay-linked pathway in fact predominates (S594). An automated reviewer raised this, and
it is right.

**So the measurement is a floor on the diverted flux, not a ceiling.** What it does settle is how
much differential decay would have to be hiding for the flux to matter. With steady-state abundances
`u` and `p`, synthesis rates `U` and `P` and decay rates `d_u` and `d_p`, steady state gives
`share / (1 - share) = (U / P) · (d_p / d_u)`, so a flux fraction `F` requires
`r = d_u / d_p` equal to `[F / (1 - F)] / [share / (1 - share)]`. Reaching a halving of functional
transcript would require the unproductive isoform to decay roughly **25-fold** faster than the
productive one in tibial nerve, **75-fold** in sun-exposed skin and **180-fold** in cultured
fibroblasts; reaching a 20% diversion requires about 6-fold, 19-fold and 45-fold. The script reports
these per tissue. They are not measurements — they state what the steady-state number cannot settle
on its own.

**What that leaves.** A halving looks unlikely: the fibroblast ratio it would need is far beyond
reported NMD efficiencies, which are usually single-digit to low-double-digit fold. A diversion of a
few percent to a few tens of percent in nerve, artery, adipose and spleen is **not** excluded by
anything measured here. The earlier reading — that rs7871741 "is, in principle, a dose variant" worth
pursuing as an anchor — is therefore weakened in fibroblasts, where it matters most for cEDS, and
left open elsewhere. The honest statement is that **steady-state RNA-seq cannot close this question
in either direction**, and the previous version of this section, which called the route "closed on
the measurement", overstated what the junction counts can carry.

Three caveats. The first two work against the measurement, the third, above, works for it:

- **The entry junction is shared.** chr9:134,830,177–134,832,741 is annotated on the retained-intron
  transcript ENST00000465877, so some reads on it belong to that transcript rather than to a path
  that reaches exon 65. Those reads inflate the share.
- **The exit junction cannot be measured at all.** The junction matrix holds annotated junctions
  only, and chr9:134,832,892–134,834,970 is in no annotated transcript, so it is absent. The share
  is therefore one-sided: it counts transcripts entering the cassette and assumes they leave it. The
  absence is consistent with the donor being unannotated, which is what the structural section found;
  it is not evidence the junction is unused.
- **Nonsense-mediated decay works the other way.** As above, the isoform is destroyed faster than the
  productive one by an unknown factor, which deflates the share. The net direction of the three is
  therefore not known, which is why no figure here is offered as a bound in either direction.

One observation that is suggestive and is deliberately not pressed: the spread across samples is
wide, with individual samples reaching 19% to 34% in six tissues. rs7871741 is at roughly 8% in
GTEx, so about 16% of donors carry it, while 34% of tibial-nerve samples exceed a 5% share — more
than genotype alone would explain. Whatever drives the spread, this measurement cannot attribute it,
which is exactly the gap the dbGaP-restricted analysis would fill.

### The biobank test is a clean null, at low power

In Pan-UK Biobank at the lifted GRCh37 position 9:137,724,649 — verified against dbSNP's recorded
previous-assembly position, independently of the Ensembl assembly mapper — rs7871741 is present, not
flagged low confidence, and returns in 7 of the 13 prespecified traits:

Case counts and allele frequencies below are European-ancestry; **the odds ratios and p-values are the
all-ancestry meta-analysis estimates**, which is what Pan-UKB's `beta_meta` and `se_meta` carry. The
European-only p-values are similar and no closer to significance: N81 0.035, I83 0.069, M75 0.063.

| Trait | EUR cases | AF in EUR controls | OR (95% CI), meta | p, meta |
|---|---:|---:|---|---:|
| K40 inguinal hernia | 18,291 | 2.11% | 0.987 (0.915–1.066) | 0.74 |
| N81 female genital prolapse | 13,114 | 2.11% | 1.107 (1.012–1.211) | 0.027 |
| I83 varicose veins | 12,059 | 2.12% | 0.941 (0.858–1.033) | 0.20 |
| M75 shoulder lesions | 10,863 | 2.11% | 1.050 (0.961–1.147) | 0.28 |
| K42 umbilical hernia | 4,511 | 2.11% | 0.922 (0.804–1.057) | 0.25 |
| M67 synovium and tendon | 4,371 | 2.11% | 1.023 (0.890–1.176) | 0.75 |
| K43 ventral hernia | 4,097 | 2.11% | 0.912 (0.787–1.056) | 0.22 |

Nothing reaches the Bonferroni threshold of 0.0071 over the seven tests returned. Female genital prolapse
is nominally positive at p = 0.027 and does not survive correction.

**The frequency is the limit here, and it is a severe one.** The allele is at 2.1% in UK Biobank
Europeans and 2.4% in 1000 Genomes Europeans, against 25.9% in East Asians and **51% in Africans**. GTEx's
in-sample 8–9% is not a population frequency: it is what that cohort's roughly 85% European and 13%
African composition predicts (0.85 × 0.024 + 0.13 × 0.51 ≈ 0.086), which also means **the GTEx splice-QTL
estimates are driven disproportionately by the African-ancestry donors**. Two consequences follow. The
molecular effect may not be equally estimated across ancestries, and a far better-powered phenotype test
exists in any African-ancestry biobank — which this repository cannot reach but which is the obvious place
to repeat this. Six of thirteen prespecified traits returned no rows at all and are missing data, not
nulls.

## Interpretation

- **The dose anchor does not exist in GTEx, and this closes that route rather than advancing it.** No
  common variant reaches significance for COL5A1 expression in fibroblasts or either skin tissue, and the
  largest point estimate anywhere in dermal tissue is a seventh of the haploinsufficiency step. There is
  therefore no graded dermal dose variant to carry into a phenotype test, which is what the anchor
  required. The 95% bounds are looser than the point estimates and do not exclude a common dermal effect
  of roughly a third of that step; they have simply not found one. `#191`'s finding stands, now with
  numbers attached. No further eQTL-based attempt on this gene is worth running.
- **The interesting regulation is splicing, but it is also too small to be the anchor.** A common
  variant that shifts COL5A1 between a productive and an unproductive isoform is in principle a dose
  variant, invisible to eQTL analysis by construction because the locus's total output does not change.
  That was the hopeful reading, and the follow-up measurement weakens it without closing it: the
  unproductive path carries a median 0.6% of *surviving* spliced reads in cultured fibroblasts and
  1.3% to 3.9% in skin, artery, nerve and adipose. Because the path's first stop is at codon 4, the
  isoform is an NMD substrate, and a steady-state share is a floor on diverted flux rather than a
  ceiling. A halving would need the unproductive isoform to decay about 180-fold faster than the
  productive one in fibroblasts, which is far beyond reported NMD efficiencies; a diversion of a few
  tens of percent in nerve, artery or adipose would need only about 6-fold, and is not excluded.
  **So the expression handle is closed and the splicing handle is undecided, and steady-state
  RNA-seq is the wrong instrument to decide it with.** Settling it needs flux, not abundance:
  exon-junction-complex RIPiT-Seq, or RNA-seq under NMD inhibition, in a fibroblast or skin model.
- **The `#203` pseudoexon result now has company.** That issue established that COL5A1 has at least one
  intronic position where a single base creates an exon; this one shows that COL5A1 carries exons absent
  from MANE — one of them annotated only on a retained-intron transcript, and used here with an
  unannotated donor — that are spliced in across fourteen normal tissues and are under common-variant
  control. The gene's intronic sequence is doing more than MANE suggests, which strengthens the case for the
  gene-wide intronic scan `#203` argued for and supplies it with a second class of target: not only
  variants that create splice sites, which SpliceAI finds, but variants inside weak existing exons, which
  it does not.
- **The quantitative follow-up splits in two, and only the first half is executable here.** GTEx
  publishes per-sample junction read counts openly, at
  `bulk-gex/v10/rna-seq/GTEx_Analysis_v10_STARv2.7.10a_junctions.gct.gz`, so the **pooled** fraction of
  COL5A1 transcript taking the unproductive path can be computed per sample and per tissue with no
  outside access. That is the more important number for the dose argument, because it says how much
  transcript the path diverts at all. **Stratifying it by rs7871741 genotype cannot be done here**:
  GTEx publishes no genotypes in the open bucket, and individual-level genotypes are controlled-access
  through dbGaP, which needs an application by the repository owner. A mixture model over the per-sample
  distribution, anchored on the known allele frequency, could *infer* genotype groups without them, but
  that is an inference rather than a measurement and would not be an anchor. So the step that could make
  this variant the anchor does need outside access after all, and this corrects the first version of
  this report, which claimed it needed none.

## What this does not establish

- **No isoform was measured.** The unproductive path is inferred from junction-ratio statistics and a
  reading-frame computation on the reference sequence, not from reads spanning it in a genotyped sample.
  Nonsense-mediated decay of that isoform is assumed from its stop position, not shown.
- **No splicing flux was measured, only steady-state abundance.** The inclusion shares count surviving
  RNA. Because the unproductive isoform is an NMD substrate, the share is a floor on the fraction of
  transcript diverted into it, with an unknown multiplier between the two. Nothing here bounds that
  multiplier; the per-tissue ratios reported alongside the shares say only what it would have to be for
  the diversion to reach a given size. Measuring the flux requires pre-translational mRNP sequencing or
  NMD inhibition, neither of which exists for this gene in open data.
- **That flux measurement was scoped and is not currently reachable from here.** Three targeted GEO
  queries were run through the NCBI eutils endpoint on 2026-12-25: UPF1 knockdown in fibroblasts
  (0 series), NMD inhibition in skin or keratinocyte models (2 series, both unrelated — neurons and
  lung-fibroblast coronavirus infection), and NMD-pathway terms crossed with fibroblast, dermal,
  mesenchymal, smooth-muscle or endothelial cells (22 series, whose titles show the matches to be
  incidental keyword hits, none an NMD-inhibition experiment). A search for exon-junction-complex
  RIPiT series returns 34, none of them in a connective-tissue cell type. Separately, GEO
  supplementary files are served from a host this session's network settings do not allow, so even a
  suitable series could not be downloaded here without that host being added.
- **A fine-mapped sQTL is not a causal variant.** SuSiE assigns responsibility within a locus for the
  measured molecular trait. A credible set of one means no other genotyped variant explains the data as
  well; it does not exclude an ungenotyped one, and it says nothing about anything downstream.
- **Bulk tissue is not fibroblasts.** Every GTEx estimate here is over mixed cell composition. The skin
  samples in particular are mostly keratinocyte, not dermal fibroblast.
- **Agreement across fourteen tissues is not fourteen replications.** GTEx tissues come from a largely
  overlapping set of post-mortem donors, so the cross-tissue consistency is one donor set measured
  fourteen times. It argues that the signal is not a single tissue's artefact; it does not multiply the
  evidence.
- **The sQTL effect sizes are weighted towards African-ancestry donors** by the allele's frequency
  distribution, and no per-ancestry breakdown of the molecular effect was obtained.
- **The biobank null is weak.** At 2.1% allele frequency and ICD-10 hospital-coded phenotypes, with no
  skin elasticity, Beighton score or histology, these intervals do not exclude an effect that matters
  clinically. They exclude a large effect on coded hospital diagnoses in a healthy-volunteer cohort.
- **Nothing here bears on whether rs7871741 modifies cEDS.** It was tested in a general population, not in
  COL5A1 pathogenic-variant carriers, and this repository holds no cohort in which that test could be run.
- **The direction is not a benefit claim.** That the G allele reduces an unproductive isoform does not
  make it protective; no phenotype moved, and the effect on total functional protein was not measured.
- One assembly, one predictor, one release. The phenotype estimates are all-ancestry meta-analyses,
  not a single ancestry group, but European-ancestry donors dominate UK Biobank and the allele is rarest
  in exactly that group.

## Independent review

One independent AI reviewer (Opus 5, 2026-12-25) re-derived every number from the raw files and from fresh
Ensembl and dbSNP fetches. Ten material findings were returned and **all ten are applied here**:

1. Three of the four fold-change intervals in the expression table were computed with the wrong
   multiplier and were too wide; the tibial-nerve correction changes a qualitative statement, because the
   correct interval ×1.01–×1.22 excludes 1.
2. The claim of "±10% at the 95% bound" described point estimates, not bounds, and the "fifth to a tenth"
   framing was a point-estimate statement presented as a bound. Rewritten throughout, here and in D124,
   STATUS.md, TRACKS.md and E336.
3. **The structural reading of the cassette path was wrong.** The reviewer found `ENST00000371820`, a
   second full-length protein-coding transcript whose exon 64 ends exactly at the junction's donor, making
   the path an exon swap rather than a 132-base extension, and the insertion 150 bases rather than 282
   with its first stop at codon 4 rather than 13. The analysis script had forced the wrong reading by
   consulting only MANE; it now searches every protein-coding transcript of the gene. The conclusion that
   the path is unproductive survives both readings.
4. The cassette exon is not unannotated: 135 of its 150 bases are ENSE00001950555 of `ENST00000465877`.
5. Residue 1712 is leucine, not glycine.
6. rs7871741 is the top sQTL variant in six significant-sGene tissues, not seven, and not in skin.
7. Criterion 6 had been applied to three tissues rather than all eight below 3 TPM, and three
   well-expressed eGene tissues were omitted from the discussion.
8. Cross-tissue agreement was presented as replication; GTEx tissues share donors.
9. Colon sigmoid's minor-allele frequency is 1.2%, not 0.4%.
10. The "576 significant pairs" figure could not be verified from the retained files; its provenance is
    now stated in the Reproduction section.

An automated reviewer (Codex, on commit `511acdc`) returned two further findings, both applied.
It made the same point as finding 2 above about the ±10% bound, independently, which is some
corroboration that the error was real and not a reviewer's misreading. Its second finding is a
genuine hole in the analysis script that this gene's numbers do not expose: for an insertion
whose length is not a multiple of three, translating the insertion alone can report a
productive path while the first stop is the codon straddling the downstream junction. The
script now reads on into the downstream exon before calling a path productive, and returns
`productive: null` when it cannot resolve the downstream frame at all. COL5A1's insertion is
150 bases, so its result is unchanged, but the function could have given a wrong answer on
another gene.

A third Codex finding, on commit `a5b1633`, caught the fix for the second one going too far: the
downstream read translated the whole downstream exon, so a terminal exon's own termination codon
at the annotated CDS end would be scored as a premature stop and an intact path called
unproductive. The read is now clipped to the annotated CDS end, a final stop that reaches it is
reported as normal termination, and a shifted frame with no stop before the end of the exon read
returns `productive: null` rather than a guess. A fourth finding, on `8a21d27`, closed the
remaining hole in the same place: reaching the annotated CDS end does not settle a shifted
frame either, because the shift destroys the native termination codon and translation runs on
into the 3' UTR. Only an unshifted frame is now settled by a stop-free read. COL5A1's result is
unchanged through all four rounds: the stop is at codon 4, inside the insertion, so the
downstream check is never reached for this gene. A fifth finding then generalised all of them: the frame at the
downstream acceptor is not determined by insertion length, because a path may also *skip*
annotated coding exons, and skipped bases shift the frame exactly as inserted ones do. The
script now computes the shift by comparing the coding offset the reconstructed path arrives at
the acceptor with the offset the reference transcript has there, which covers insertions,
extensions, exon swaps and skips in one expression instead of a list of patched cases.

COL5A1's path skips nothing — MANE has no exon between the donor and exon 65 — so its numbers
are the same through all five rounds.

A sixth finding is the one that changed a conclusion rather than a utility, and it was right:
this report's single authorised follow-up was described as needing no outside access, but
stratifying percent-spliced-in by rs7871741 genotype needs individual-level genotypes, which
GTEx places under dbGaP controlled access (S591). Checked directly: the open bucket carries
per-sample junction counts but no genotype object of any kind. The follow-up is now split — the
pooled transcript fraction is executable here, the genotype-stratified version is an owner
access decision — in this report, in D124 and in STATUS.md. The corrections are to a utility that would otherwise
mislead on the next gene it is pointed at, not to anything this report concludes.

Twelve minor findings are also applied, including the African-ancestry allele frequency of 51% and what
it implies about who the GTEx estimates are weighted towards; the distinction between the European case
counts and the all-ancestry meta-analysis odds ratios; the largest aFC in the gene being in vagina, not
lymphocytes; the 18-tissue rather than 48-tissue scope of the credible-set comparison; and the fact that
the per-gene table carries one junction per tissue. Three tests the reviewer judged weak have been
replaced, including one that was circular — it built its synthetic genome using the very convention it
claimed to test — and four previously uncovered code paths now have tests.

The reviewer independently confirmed: all 14-of-50 and 18-of-48 counts; the 14 credible-set tissues; every
q-value, aFC, slope and allele frequency against the raw files; all seven odds ratios and p-values; every
median TPM; the GRCh37 lift by two routes; the junction convention, including that the alternative reading
fails on the dinucleotides; all four SpliceAI figures and the window checksum. Qualified genetics review
remains necessary and is not replaced by AI review.

## Reproduction

```
python3 scripts/fetch_gtex_qtl_for_gene.py \
  --url https://storage.googleapis.com/adult-gtex/bulk-qtl/v10/susie-qtl/GTEx_v10_SuSiE_sQTL.tar \
  --gene ENSG00000130635 --member-filter SuSiE_summary \
  --out data/gtex-dose-anchor-qtl/susie_sqtl_col5a1.tsv

python3 scripts/fetch_gtex_qtl_for_gene.py \
  --url https://storage.googleapis.com/adult-gtex/bulk-qtl/v10/single-tissue-cis-qtl/GTEx_Analysis_v10_sQTL.tar \
  --gene ENSG00000130635 --member-filter sGenes \
  --out data/gtex-dose-anchor-qtl/sgenes_col5a1.tsv

python3 scripts/summarise_gtex_credible_sets.py \
  --table data/gtex-dose-anchor-qtl/susie_sqtl_col5a1.tsv --pip-threshold 0.5 \
  --json-out data/gtex-dose-anchor-qtl/susie_sqtl_summary.json

python3 scripts/analyze_col5a1_cassette_exon_frame.py \
  --upstream-junction 134830176:134832742 \
  --downstream-junction 134832891:134834971 \
  --json-out data/gtex-dose-anchor-qtl/cassette_frame.json

curl -s "https://rest.ensembl.org/sequence/region/human/9:134822803-134842803?content-type=text/x-fasta" \
  -o data/gtex-dose-anchor-qtl/rs7871741_window.fa
python3 scripts/predict_col5a1_intronic_splicing.py \
  --fasta data/gtex-dose-anchor-qtl/rs7871741_window.fa \
  --window-start 134822803 --variant-position 134832803 --ref A --alt G \
  --report-start 134832600 --report-end 134833000 \
  --positions 134832742 134832891 134830177 134834971 134830045 134830044 \
  --json-out data/gtex-dose-anchor-qtl/spliceai_rs7871741.json

python3 scripts/query_panukb_region.py \
  --manifest data/issue-202-biobank/phenotype_manifest.tsv.bgz \
  --phenotypes icd10:M66 icd10:M75 icd10:M67 icd10:M65 icd10:M76 icd10:M77 icd10:M24 \
               icd10:L90 icd10:I83 icd10:K40 icd10:K42 icd10:K43 icd10:N81 \
  --chrom 9 --start 137724549 --end 137724749 \
  --json-out data/gtex-dose-anchor-qtl/panukb_rs7871741.json
```

The pooled inclusion share:

```
curl -s https://storage.googleapis.com/adult-gtex/bulk-gex/v10/rna-seq/GTEx_Analysis_v10_STARv2.7.10a_junctions.gct.gz \
  | zcat | awk -F'\t' '
      NR==3 {print > "data/gtex-dose-anchor-psi/header.tsv"; next}
      $1=="chr9:134830177-134832741:+" || $1=="chr9:134830177-134834970:+" \
        || $1=="chr9:134830045-134834970:+" {print >> "data/gtex-dose-anchor-psi/rows.tsv"}'

curl -s https://storage.googleapis.com/adult-gtex/annotations/v10/metadata-files/GTEx_Analysis_v10_Annotations_SampleAttributesDS.txt \
  -o data/gtex-dose-anchor-psi/sample_attributes.txt

python3 scripts/measure_col5a1_cassette_inclusion.py \
  --rows data/gtex-dose-anchor-psi/rows.tsv --header data/gtex-dose-anchor-psi/header.tsv \
  --attributes data/gtex-dose-anchor-psi/sample_attributes.txt \
  --json-out data/gtex-dose-anchor-psi/cassette_inclusion.json
```

The junction matrix names a row by the **intron's own** first and last base, which is not the
convention the sQTL phenotype ids use; mixing the two returns nothing at all, because the wrong name
is simply absent from the file. The streaming pass over the 3.9 GB matrix takes about five and a half
minutes.

The expression half, and the provenance of the COL5A2 comparator:

```
python3 scripts/fetch_gtex_qtl_for_gene.py \
  --url https://storage.googleapis.com/adult-gtex/bulk-qtl/v10/single-tissue-cis-qtl/GTEx_Analysis_v10_eQTL.tar \
  --gene ENSG00000130635 --member-filter eGenes \
  --out data/gtex-dose-anchor-qtl/egenes_col5a1.tsv

python3 scripts/fetch_gtex_qtl_for_gene.py \
  --url https://storage.googleapis.com/adult-gtex/bulk-qtl/v10/susie-qtl/GTEx_v10_SuSiE_eQTL.tar \
  --gene ENSG00000130635 --member-filter SuSiE_summary \
  --out data/gtex-dose-anchor-qtl/susie_eqtl_col5a1.tsv

curl -s https://storage.googleapis.com/adult-gtex/bulk-gex/v10/rna-seq/GTEx_Analysis_v10_RNASeQCv2.4.2_gene_median_tpm.gct.gz \
  -o data/gtex-dose-anchor-qtl/gene_median_tpm.gct.gz
```

**The "576 significant pairs" figure for COL5A2 in fibroblasts** comes from
`Cells_Cultured_fibroblasts.v10.eQTLs.signif_pairs.parquet` inside the same eQTL archive (S587), counted
by `gene_id`. That file was deleted locally to free disk after the count was taken, so it is not
reproducible from the retained files; re-extract the member from S587 to check it.

Input sizes, as served on 2026-12-25: SuSiE sQTL 168,570,880 bytes; single-tissue sQTL 1,960,018,416;
single-tissue eQTL 2,561,047,718; median TPM 8,846,936.

Data: GTEx v10 (S585, S586, S587, S588), Pan-UKB (S577), Ensembl REST (S589), dbSNP (S590), GTEx access policy (S591), GTEx junction counts (S592) and sample attributes (S593). SpliceAI window SHA-256
`5f55d1602d3c85eb62bcb24cc6bb825833882f3dc9dbf24eb110dafdd81d1290`. Software: Python 3.13.18,
pyarrow, TensorFlow 2.22.1 (CPU), Keras 3.16.0, spliceai 1.3.1 (S579).

## Appendix — the plan that could not be filed as an issue

Reproduced verbatim from the issue body prepared for that plan, including the ordering note, because the issue
itself was refused.

> **Honesty note on ordering.** AGENTS.md asks for an issue with prespecified criteria before substantive
> investigation. That order was not kept here. The GTEx v10 eGenes tables for cultured fibroblasts and the
> two skin tissues were already read before this plan was written, so the criteria below are **not blind**.
> What was known at the time: COL5A1 does not reach eGene significance in cultured fibroblasts
> (`qval` 0.140), sun-exposed skin (0.094), or non-sun-exposed skin (0.146); it carries no significant
> variant-gene pairs in any of those three; and the release reports an interpretable `afc` scale. The SuSiE
> fine-mapping across all 50 tissues, the Pan-UKB lookups and the sQTL results had not been read when the
> criteria were written. The criteria are prespecified with respect to those and only those.
>
> 1. **Dose handle exists** if COL5A1 carries a SuSiE credible set with a lead variant of `pip >= 0.5` in a
>    connective-tissue-bearing tissue (fibroblast, skin, nerve, artery, adipose, muscle, or similar).
> 2. **Dose magnitude** is read from `afc` with `afc_se`, reported as a fold change with a 95% interval,
>    never as a point estimate alone.
> 3. **Phenotype test** uses the same 13-phenotype Pan-UKB soft-tissue panel as `#202`, with Bonferroni
>    correction over the tests actually returned, on GRCh37 coordinates verified against dbSNP.
> 4. **A null result counts.** If COL5A1 has no dose handle in a relevant tissue, the finding is recorded as
>    a closed route, not padded with handles found in irrelevant tissues.
> 5. **Tissue relevance is judged by the list in criterion 1, fixed in advance, not after seeing effect
>    sizes.** A credible set outside that list is reported as a tissue mismatch and is not carried into the
>    phenotype test as if it were a dermal dose.
> 6. **Expression floor.** Any aFC from a tissue where COL5A1 median TPM is low is reported with that TPM
>    beside it, because fold change on a near-zero denominator is unstable.

Criteria 1 to 5 were applied as written. Criterion 1 came out negative, criterion 4 therefore governs the
expression half of this report, and criteria 5 and 6 excluded the lymphoblastoid and brain credible sets
from the phenotype test. **Criterion 6 was applied incompletely in the first version of this report**: it
was reported for three tissues and not for skeletal muscle or four of the seven brain regions, and three
well-expressed eGene tissues — oesophageal gastro-oesophageal junction, lung and skeletal muscle — were
omitted from the discussion entirely. Two of those three would have supported the conclusion and one
(skeletal muscle, on criterion 1's own tissue list) would not, so the omission was not systematically
self-serving, but it was an omission. All fourteen are now accounted for. The splicing half of the report was not covered by these criteria at all: it was
not anticipated when they were written, and is reported here as an unplanned finding, which is the weaker
epistemic status of the two halves.
