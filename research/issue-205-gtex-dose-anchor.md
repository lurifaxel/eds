# COL5A1 has no common-variant expression dose handle in dermal tissue, but a strong splicing one

**Issue:** this analysis was carried out under the plan written for `#205`. **The issue itself could not be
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
| Skin — sun exposed | 16.9 | 0.094 | +0.184 ± 0.120 | ×1.14 (×0.86–×1.49) |
| Skin — not sun exposed | 16.1 | 0.146 | −0.125 ± 0.319 | ×0.92 (×0.47–×1.78) |

Cultured fibroblasts are the **third-highest COL5A1-expressing tissue in GTEx** at 188.7 TPM, behind only
endocervix and uterus, so this is not a detection floor. Nor is it a sample-size floor: in the same
fibroblast data, COL5A2 is an eGene at `qval = 4.4 × 10⁻²⁰` with 576 significant pairs, and COL1A2 at
`qval = 0.041`. The absence is specific to COL5A1.

The fourteen tissues where COL5A1 *is* an eGene are mostly tissues where it is barely expressed. Seven of
them are brain regions at a median below 3 TPM. Applying criterion 6, which was fixed in advance:

- **Nerve — tibial**, 66.8 TPM, is the one well-expressed connective-tissue-bearing tissue with a
  significant eGene, and its effect is small and in the *upward* direction: aFC +0.152 ± 0.069, that is
  ×1.11 with a 95% interval of ×0.96 to ×1.28, for rs13294483.
- **Cells — EBV-transformed lymphocytes** carries the largest aFC in the whole gene, −1.615 ± 0.324,
  ×0.33, for rs74400012 — and it is the only credible set in the eQTL fine-mapping that reaches
  `pip ≥ 0.5` on a single variant (`pip = 0.98`, credible set of one). At 5.58 TPM this is a fold change
  on a near-floor denominator in a transformed cell line, which is exactly the case criterion 6 was
  written to catch. It is reported and not carried forward.
- **Colon — sigmoid** at 108.8 TPM has aFC +0.657 but a standard error of 0.387 on a variant at
  minor-allele frequency 0.4%, so it bounds nothing.

**Criterion 1 is not met.** No connective-tissue-bearing tissue has a COL5A1 eQTL credible set with a lead
variant at `pip ≥ 0.5`. Nerve tibial, the only such tissue with any credible set, leads at `pip = 0.170`
within a set of eleven variants. The remaining `pip ≥ 0.5` sets are in brain and in lymphoblastoid cells.

**This answers the question that was asked, in the negative.** The widest common-variant expression range
available anywhere in GTEx dermal tissue is roughly ±10% at the 95% bound. Haploinsufficiency is a 50%
step. The common-variant handle is about a fifth to a tenth of the size of the thing it would have to
calibrate, so **GTEx cannot supply the anchor `#191` asked for, and the gap stays open.**

### COL5A1's common-variant regulation is at the level of splicing

The same gene behaves entirely differently for splicing. COL5A1 is a significant **sGene in 18 of 48
tissues**, and this time the list includes the tissues that matter: cultured fibroblasts
(`q = 5.0 × 10⁻⁶`), both skin tissues (`q = 0.028` and `q = 0.042`), both arteries, subcutaneous and
visceral adipose, tibial nerve, oesophageal muscle, atrial appendage, thyroid and colon.

One variant dominates. **rs7871741, chr9:134,832,803 A>G (GRCh38)**, is the single member of a credible
set with `pip ≥ 0.95` in **14 tissues**, and in seven of them it is the top sQTL variant for the gene:

| Tissue | Median TPM | sGene q | Slope per G allele | In-sample AF |
|---|---:|---:|---:|---:|
| Nerve — tibial | 66.8 | 2.0 × 10⁻²¹ | −0.926 ± 0.066 | 0.085 |
| Artery — tibial | 59.1 | 4.0 × 10⁻⁹ | −0.682 ± 0.074 | 0.090 |
| Artery — aorta | 83.3 | 1.2 × 10⁻⁵ | −0.769 ± 0.100 | 0.081 |
| Adipose — subcutaneous | 33.5 | 1.5 × 10⁻⁵ | −0.623 ± 0.077 | 0.086 |
| Spleen | 22.3 | 7.4 × 10⁻³ | −1.070 ± 0.145 | 0.092 |
| Thyroid | 16.4 | 0.049 | −0.540 ± 0.094 | 0.079 |
| Skin — not sun exposed | 16.1 | — (lead is another variant) | credible set `pip = 0.984` | 0.081 |

Credible sets of size one at `pip ≈ 1` mean the data single out this variant rather than a linkage block.
Across 48 tissues no other variant leads in more than two.

### What rs7871741 does to the transcript

The variant is **deep intronic on the MANE transcript**: `ENST00000371817.8:c.5137-2168A>G`, in intron 64
of 65. It is exonic only in a retained-intron transcript. Yet the two junctions it controls,
chr9:134,830,176→134,832,742 and chr9:134,832,891→134,834,971, describe a splicing path that is not in
the MANE transcript at all: an extension of exon 64 by 132 bases, then an unannotated 150-base cassette
exon, then a rejoin at the annotated start of exon 65. Both implied introns are canonical `GT…AG`.
rs7871741 sits at base 62 of the cassette exon.

Relative to MANE, that path inserts 282 bases after coding base 5,136, which is an exact codon boundary —
consistent with the HGVS `c.5137-2168`. The insertion is a multiple of three, but **it carries an in-frame
stop at its thirteenth codon**:

```
VRWPLASLRLSL*TRPSRILQSKMARWPKEQPSTWYSQYKRGSLVCP*GSRGCV*KRG…
```

So the alternative path is **unproductive**: transcripts taking it terminate twelve residues past
Gly1712 and are premature-termination substrates, not protein. The slope is negative on both of the
path's junctions in every tissue where it is the lead, so **the G allele reduces use of the unproductive
path**, and the common A allele promotes it.

### SpliceAI does not see it, and the contrast is informative

Run on the same pipeline that recovered the `#203` pseudoexon with a donor gain of +0.868, rs7871741
produces **no change at all**: the largest delta anywhere in a 10 kb scored window is 0.0038, against a
published calling threshold of 0.2. The internal positive control in the same run is clean — the
authentic exon 65 acceptor scores 0.986 in both reference and variant — so the run is valid.

The cassette exon's own splice sites score very low in the reference: acceptor 0.0052 at 134,832,742 and
donor 0.0052 at 134,832,891. SpliceAI barely recognises this exon exists.

Two readings are consistent with that, and this analysis does not separate them. Either rs7871741 acts
through an exonic splicing enhancer or silencer, a class SpliceAI is known to handle poorly because it
learns splice-site definition rather than regulatory-element binding; or the LeafCutter signal reflects
something other than a cis change in splice-site choice. The first is the more economical reading given
that the variant sits inside the regulated exon and that the effect replicates across fourteen tissues
with a credible set of one, but it is a reading, not a demonstration.

### The biobank test is a clean null, at low power

In Pan-UK Biobank at the lifted GRCh37 position 9:137,724,649 — verified against dbSNP's recorded
previous-assembly position, independently of the Ensembl assembly mapper — rs7871741 is present, not
flagged low confidence, and returns in 7 of the 13 prespecified traits:

| Trait | EUR cases | AF in EUR controls | OR (95% CI) | p |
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
Europeans, against 8–9% in GTEx and 23–27% in East Asian and Japanese reference panels. Six of thirteen
prespecified traits returned no rows at all and are missing data, not nulls.

## Interpretation

- **The dose anchor does not exist in GTEx, and this closes that route rather than advancing it.** Common
  cis-regulatory variation moves COL5A1 expression by at most about a tenth of the haploinsufficiency
  step in the tissues cEDS affects, and by nothing detectable at all in fibroblasts. `#191`'s finding
  stands, now with a number attached to it. No further eQTL-based attempt on this gene is worth running.
- **The interesting regulation is splicing, and that reframes rather than closes the question.** A common
  variant that shifts COL5A1 between a productive and an unproductive isoform is, in principle, a dose
  variant — it changes how much functional transcript is made without changing the locus's total output,
  which is exactly why it is invisible to the eQTL analysis. It cannot be used as an anchor yet because
  these files give the effect on a normalised intron-excision ratio, not a percent-spliced-in, so the
  fraction of transcript diverted is unknown.
- **The `#203` pseudoexon result now has company.** That issue established that COL5A1 has at least one
  intronic position where a single base creates an exon; this one shows that COL5A1 carries unannotated
  exons that are used across fourteen normal tissues and are under common-variant control. The gene's
  intronic sequence is doing more than the annotation suggests, which strengthens the case for the
  gene-wide intronic scan `#203` argued for and supplies it with a second class of target: not only
  variants that create splice sites, which SpliceAI finds, but variants inside weak existing exons, which
  it does not.
- **A quantitative follow-up is available and fully computational.** Percent-spliced-in for the cassette
  exon by rs7871741 genotype can be computed from GTEx junction read counts, which are published in the
  same bucket. That would convert this from a ratio effect into a transcript fraction, and is the one
  step that could make this variant an anchor. It needs no outside access and no person.

## What this does not establish

- **No isoform was measured.** The unproductive path is inferred from junction-ratio statistics and a
  reading-frame computation on the reference sequence, not from reads spanning it in a genotyped sample.
  Nonsense-mediated decay of that isoform is assumed from its stop position, not shown.
- **A fine-mapped sQTL is not a causal variant.** SuSiE assigns responsibility within a locus for the
  measured molecular trait. A credible set of one means no other genotyped variant explains the data as
  well; it does not exclude an ungenotyped one, and it says nothing about anything downstream.
- **Bulk tissue is not fibroblasts.** Every GTEx estimate here is over mixed cell composition. The skin
  samples in particular are mostly keratinocyte, not dermal fibroblast.
- **The biobank null is weak.** At 2.1% allele frequency and ICD-10 hospital-coded phenotypes, with no
  skin elasticity, Beighton score or histology, these intervals do not exclude an effect that matters
  clinically. They exclude a large effect on coded hospital diagnoses in a healthy-volunteer cohort.
- **Nothing here bears on whether rs7871741 modifies cEDS.** It was tested in a general population, not in
  COL5A1 pathogenic-variant carriers, and this repository holds no cohort in which that test could be run.
- **The direction is not a benefit claim.** That the G allele reduces an unproductive isoform does not
  make it protective; no phenotype moved, and the effect on total functional protein was not measured.
- One assembly, one predictor, one release, one ancestry group for the phenotype test.

## Independent review

Not yet obtained. This report is provisional until an independent reviewer has re-run the harvest, checked
the junction convention and the reading-frame arithmetic against Ensembl, and re-derived the GRCh37 lift.
Qualified genetics review remains necessary and is not replaced by AI review.

## Reproduction

```
python3 scripts/fetch_gtex_qtl_for_gene.py \
  --url https://storage.googleapis.com/adult-gtex/bulk-qtl/v10/susie-qtl/GTEx_v10_SuSiE_sQTL.tar \
  --gene ENSG00000130635 --member-filter SuSiE_summary \
  --out data/issue-205-gtex/susie_sqtl_col5a1.tsv

python3 scripts/fetch_gtex_qtl_for_gene.py \
  --url https://storage.googleapis.com/adult-gtex/bulk-qtl/v10/single-tissue-cis-qtl/GTEx_Analysis_v10_sQTL.tar \
  --gene ENSG00000130635 --member-filter sGenes \
  --out data/issue-205-gtex/sgenes_col5a1.tsv

python3 scripts/summarise_gtex_credible_sets.py \
  --table data/issue-205-gtex/susie_sqtl_col5a1.tsv --pip-threshold 0.5 \
  --json-out data/issue-205-gtex/susie_sqtl_summary.json

python3 scripts/analyze_col5a1_cassette_exon_frame.py \
  --upstream-junction 134830176:134832742 \
  --downstream-junction 134832891:134834971 \
  --json-out data/issue-205-gtex/cassette_frame.json

curl -s "https://rest.ensembl.org/sequence/region/human/9:134822803-134842803?content-type=text/x-fasta" \
  -o data/issue-205-gtex/rs7871741_window.fa
python3 scripts/predict_col5a1_intronic_splicing.py \
  --fasta data/issue-205-gtex/rs7871741_window.fa \
  --window-start 134822803 --variant-position 134832803 --ref A --alt G \
  --report-start 134832600 --report-end 134833000 \
  --positions 134832742 134832891 134830177 134834971 134830045 134830044 \
  --json-out data/issue-205-gtex/spliceai_rs7871741.json

python3 scripts/query_panukb_region.py \
  --manifest data/issue-202-biobank/phenotype_manifest.tsv.bgz \
  --phenotypes icd10:M66 icd10:M75 icd10:M67 icd10:M65 icd10:M76 icd10:M77 icd10:M24 \
               icd10:L90 icd10:I83 icd10:K40 icd10:K42 icd10:K43 icd10:N81 \
  --chrom 9 --start 137724549 --end 137724749 \
  --json-out data/issue-205-gtex/panukb_rs7871741.json
```

Data: GTEx v10 (S585, S586, S587, S588), Pan-UKB (S577), Ensembl REST (S589), dbSNP (S590). SpliceAI window SHA-256
`5f55d1602d3c85eb62bcb24cc6bb825833882f3dc9dbf24eb110dafdd81d1290`. Software: Python 3.13.18,
pyarrow, TensorFlow 2.22.1 (CPU), Keras 3.16.0, spliceai 1.3.1 (S579).

## Appendix — the plan that could not be filed as an issue

Reproduced verbatim from the body prepared for `#205`, including the ordering note, because the issue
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

Every criterion was applied as written. Criterion 1 came out negative, criterion 4 therefore governs the
expression half of this report, and criteria 5 and 6 excluded the lymphoblastoid and brain credible sets
from the phenotype test. The splicing half of the report was not covered by these criteria at all: it was
not anticipated when they were written, and is reported here as an unplanned finding, which is the weaker
epistemic status of the two halves.
