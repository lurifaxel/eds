# COL5A1 constraint and predicted loss-of-function carrier frequency in gnomAD

**Issue:** [#200](https://github.com/lurifaxel/eds/issues/200) · **Track:** T01 · **Status:** provisional; independent AI review completed and its findings applied; qualified human genetics review still required
**Data version:** gnomAD v4.1 (exomes, 730,947 individuals; constraint release of 2024-04-18) · **Accessed:** 2026-12-25

## Question and why it is answerable now

T01 assumes that reduced functional collagen V is the primary defect worth correcting in classical EDS. [#191](https://github.com/lurifaxel/eds/issues/191) found no human dose-to-function anchor and recorded gnomAD among the hosts the session proxy refused. The refusal is specific to the gnomAD browser host; the release files are served from the project's public Google Cloud Storage and S3 mirrors, which this environment allows. No earlier document in this repository contains a **gene-level** pLoF constraint or carrier analysis; [#201](https://github.com/lurifaxel/eds/issues/201) analyses variation in the 3′ UTR and is a different question.

Two distinct things are reported below and must not be conflated:

1. **A database lookup.** The constraint statistics gnomAD publishes for COL5A1.
2. **An inference.** A carrier-frequency estimate derived from variant-level allele counts, compared with a prevalence figure derived from published estimates.

## Method

Per-chromosome gnomAD v4.1 exome sites VCFs were range-queried over each gene with tabix. Variants were kept when the VEP block for the MANE Select transcript carried a consequence in {transcript_ablation, splice_acceptor_variant, splice_donor_variant, stop_gained, frameshift_variant}, the record passed filters, and LOFTEE called the variant high confidence. Allele counts were summed and converted to a carrier frequency as `2 × AC / AN`, exact here rather than approximate because `nhomalt` is zero in all four genes, with an exact Poisson interval on the summed count. Script: [`scripts/analyze_gnomad_plof_burden.py`](../scripts/analyze_gnomad_plof_burden.py); tests: [`tests/test_issue200_gnomad_plof_burden.py`](../tests/test_issue200_gnomad_plof_burden.py). Raw VCF slices stay under gitignored `data/issue-200-gnomad-constraint/`.

**The LOFTEE requirement rejected nothing.** `records_loftee_rejected` is zero for all four genes; the LoF subfield takes only the values `HC` and empty in these slices, and no `LC` call occurs. The variant set therefore rests on the consequence terms and the gnomAD FILTER field alone, and LOFTEE should not be credited as a quality screen in this analysis.

Sites files contain aggregate allele counts only. No individual-level data were read, held or derived.

Three comparator genes were run through the identical pipeline, chosen because their heterozygous null phenotypes differ in ways that should be visible:

- **COL1A1**, where haploinsufficiency causes osteogenesis imperfecta type I;
- **COL3A1**, where premature-termination alleles account for only about 5% of vascular EDS variants (S580), so pLoF carriers should far outnumber pLoF-attributable disease;
- **COL5A2**, where classical EDS is attributed to structural variants and where the gene-specific review records only 37 reported individuals in total (E176, S331), so haploinsufficiency is not an established disease mechanism.

## Result 1: constraint (database lookup)

Values are from the MANE Select rows of the constraint release; the LOEUF decile column is `NA` on those rows and is taken from the matching Ensembl-transcript rows, whose o/e, interval and pLI values are identical.

| Gene | MANE transcript | pLoF observed | expected | o/e | 90% CI | LOEUF decile | pLI |
| --- | --- | ---: | ---: | ---: | --- | ---: | ---: |
| COL5A1 | NM_000093.5 | 15 | 258.9 | 0.058 | 0.038–0.089 | 0 | 1.00 |
| COL5A2 | NM_000393.5 | 10 | 159.9 | 0.063 | 0.038–0.106 | 0 | 1.00 |
| COL1A1 | NM_000088.4 | 21 | 190.7 | 0.110 | 0.077–0.159 | 0 | 1.00 |
| COL3A1 | NM_000090.4 | 41 | 182.9 | 0.224 | 0.174–0.291 | 0 | 1.00 |
| COL5A3 | NM_015719.4 | 162 | 227.2 | 0.713 | 0.627–0.812 | 3 | 4.1e-38 |

COL5A1 is in the most constrained decile of the genome. Its point estimate is lower than COL1A1's, but the intervals overlap at 0.077–0.089 and COL5A1 has 36% more expected pLoF than COL1A1, so part of that difference is a power difference; "more depleted on this statistic" is as far as the comparison goes. COL5A3, which has no established dominant disease, is not constrained.

**What this cannot show.** COL5A2 has the same pLI and almost the same o/e as COL5A1, yet COL5A2 haploinsufficiency is not an established cause of classical EDS. Constraint therefore does not discriminate mechanism, and on its own it does not establish penetrance. gnomAD carries no phenotypes.

## Result 2: carrier frequency (inference)

The constraint pipeline counts single-nucleotide variants only, because the mutational model it uses is defined for substitutions. Splitting the burden by variant class separates the class that model covers from the class it does not.

| Gene | class | variants | summed AC | singletons | max AC | carriers per 100,000 | 1 in N |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| COL5A1 | SNV | 16 | 16 | 16 | 1 | 2.19 | 45,572 |
| COL5A1 | indel | 29 | 67 | 22 | 14 | 9.19 | 10,883 |
| COL5A1 | **all** | 45 | 83 | 38 | 14 | **11.38** | **8,785** |
| COL1A1 | SNV | 21 | 75 | 17 | 43 | 10.28 | 9,731 |
| COL1A1 | all | 55 | 139 | 44 | 43 | 19.05 | 5,251 |
| COL3A1 | SNV | 46 | 65 | 36 | 4 | 8.90 | 11,241 |
| COL3A1 | all | 74 | 102 | 61 | 8 | 13.96 | 7,163 |
| COL5A2 | SNV | 23 | 109 | 16 | 58 | 14.94 | 6,693 |
| COL5A2 | all | 37 | 123 | 30 | 58 | 16.86 | 5,931 |

The all-class COL5A1 figure is 1 in 8,785, 95% CI 1 in 7,087 to 1 in 11,029; the SNV-only figure is 1 in 45,572, 95% CI 1 in 28,062 to 1 in 79,728. Allele numbers vary between variants, from 854,758 to 1,461,120 in COL5A1, and dividing a summed count by a single median allele number slightly underestimates the frequency of variants observed in fewer samples.

The COL5A1 SNV count of 16 is one higher than gnomAD's own published observed count of 15 for the same gene and transcript, an internal check that the selection matches the constraint pipeline. The likeliest single difference is the splice-donor allele at AN 854,758, 58% of the maximum, which would plausibly fail the constraint pipeline's coverage requirement; this was not confirmed variant by variant.

**Every one of the 16 COL5A1 single-nucleotide pLoF alleles is a singleton.** COL5A1 carries no recurrent truncating substitution, while COL5A2 carries a splice-donor allele at AC 58 and COL1A1 one at AC 43.

### Why the COL5A1 indel class is excluded, on three independent grounds

The exclusion is the single choice in this analysis that most changes the number, so the evidence for it is given in full rather than asserted.

1. **Sequence context.** All four recurrent frameshift alleles sit inside cytosine homopolymer runs, where indel calling is least reliable: `c.2988dup` (AC 14) in `CCAG[G]CCCCCCCGG`, `c.4050dup` (AC 13) in `CCTG[G]CCCCCCCGG`, `c.65del` (AC 5) in `TGCT[G]CCCCCGCT`, `c.4383del` (AC 5) in `ACGG[T]CCCCCCGGC`. They supply 37 of the 67 indel allele counts.
2. **Call quality in the same records.** Each of those four has AS_QD between 1.02 and 4.52 and AS_VQSLOD between 3.13 and 3.40, while single-nucleotide variants called at the very same positions have AS_QD 11.39 to 12.62 and AS_VQSLOD 5.42 to 6.36. Three of the four positions also carry an `AC0`-filtered indel of the opposite direction, which is the signature of homopolymer slippage.
3. **Ancestry structure, which is the strongest of the three.** All 30 Finnish COL5A1 pLoF alleles are indels and none is a substitution; `c.2988dup` is 14 of 14 Finnish and `c.4050dup` 12 of 13, with zero copies in 1.11 million non-Finnish European chromosomes. That is a Finnish carrier frequency of 1 in 877 against 1 in 13,885 in non-Finnish Europeans, a sixteenfold discontinuity that is either a callset artefact or a founder effect, and which no estimate of classical EDS prevalence in Finland can accommodate.

**A sensitivity analysis, because the exclusion is a choice and not a fact.** Removing only the four suspect alleles, and keeping the other 24 indels, leaves 46 allele counts and a carrier frequency of 1 in 15,851 — still 2.3 to 4.7 times the derived prevalence range below. So attributing the whole indel excess to calling error is not supported by the four alleles alone. The remaining 24 indels are not clean as a class either: their AS_QD median is 6.09 against 8.63 for the substitutions and their AS_VQSLOD median is 3.20 against 4.40, and eight of them, carrying 12 allele counts, have AS_QD below 5. But a lower median is not a per-variant verdict, and no independent ground was established for excluding them one by one. The three readings should therefore be carried together: 1 in 8,785 on everything, 1 in 15,851 with only the four suspect alleles removed, and 1 in 45,572 on substitutions alone, which is the only class the gnomAD mutational model covers.

There is a second mismatch in the comparison, and it runs the other way. Disease-causing indels are part of the prevalence being compared against, so a substitution-only numerator is narrower than its denominator. The concordance claim below is stated with that mismatch acknowledged rather than resolved, and the penetrance inference is correspondingly weaker: what the data support is that COL5A1 truncating alleles are not common enough in the general population to make the dose mechanism implausible, not a quantitative match.

Because the prevalence estimates are drawn from the European literature, the non-Finnish European figures are the most comparable: COL5A1 **1 in 50,492** on substitutions, against COL1A1 1 in 8,965, COL3A1 1 in 10,689 and COL5A2 1 in 11,808.

## Interpretation against the prespecified thresholds

The prespecified comparator was "the published cEDS prevalence range attributable to COL5A1", which requires two fractions the quoted prevalence does not include:

- classical EDS prevalence approximately 1 in 20,000 to 1 in 40,000 (S63, which cites rather than derives it; a 1:20,000 figure also appears in S3, the same cohort study GSE117680 is drawn from);
- COL5A1 variants are roughly 75–78% of the pathogenic variants identified in cEDS (S63) — a share of molecular diagnoses, which is ascertainment-dependent and not the same as a share of cases;
- quantitative or functional haploinsufficiency accounts for over 70% of COL5A1-related cEDS (E175, S330).

Multiplying through gives an expected **COL5A1-haploinsufficiency prevalence of roughly 1 in 37,000 to 1 in 75,000**, or 1 in 26,000 to 1 in 52,000 if every COL5A1 case were haploinsufficient.

- **COL5A1 is concordant on substitutions, and the comparison is closer than the uncorrected one looked, but it is class-dependent.** The substitution-based carrier frequency of 1 in 45,572, or 1 in 50,492 in non-Finnish Europeans, sits inside the derived range. The all-class figure of 1 in 8,785 is four to eight times it, and 1 in 15,851 with only the four suspect alleles removed is still 2.3 to 4.7 times it. The three grounds above attribute the four recurrent alleles to indel calling in homopolymers; they do not account for the whole remaining excess, and the numerator-denominator class mismatch noted above is unresolved.
- **The comparators do not all separate, and the two that do are the informative ones.** COL1A1 at 1 in 9,731 and COL3A1 at 1 in 11,241 are statistically indistinguishable from each other, so any claim that all comparators behaved as their biology predicts is withdrawn: no quantitative prediction was stated for COL1A1 in advance, and a post-hoc reading of it would be unfalsifiable. What does separate is informative. COL3A1 pLoF carriers at 1 in 11,241 stand against a pLoF-attributable vascular EDS prevalence of roughly 1 in 1,000,000 to 1 in 4,000,000, since premature-termination alleles are about 5% of vEDS variants and vEDS prevalence is given as 1 in 50,000 to 1 in 200,000 (S580) — a 90- to 350-fold excess of carriers over disease, consistent with the milder and under-ascertained presentation of COL3A1 null alleles. COL5A2, where haploinsufficiency is not an established mechanism, has the highest carrier frequency of the four, and 34 of its 109 substitution allele counts are Finnish, a founder pattern in a gene whose null phenotype is undefined. COL5A1 sits at the opposite end: no recurrent substitution, and carriers at the same order as derived disease prevalence.
- **Direction of the conclusion.** Population-scale data are consistent with COL5A1 haploinsufficiency being a largely penetrant mechanism, and give no support — once the indel class is excluded — to the alternative that truncating COL5A1 alleles are common in the general population and therefore mostly tolerated. That conditional matters: on the all-class figure the excess over derived prevalence is four- to eightfold.

**How severe was the test?** Less severe than the first version of this report implied. The prespecified falsification criterion, a lower interval bound more than fivefold above prevalence, corresponds to a carrier frequency above roughly 1 in 7,500 on the derived range. For a gene of this size in 730,947 exomes, only a common founder allele or systematic mis-annotation could have produced that — and in the indel class something close to it did. The honest reading is that the dose premise passed a weak-to-moderate test, not a decisive one, and that the result's value lies mainly in the contrast with COL3A1 and COL5A2.

## What this does not establish

- **Penetrance is not measured.** A carrier frequency that matches a derived prevalence is consistent with high penetrance; it does not demonstrate it. Both numbers carry wide uncertainty, the prevalence estimates are secondary and have no population-based ascertainment behind them, and gnomAD participants have no phenotypes. A twofold error in either direction would change the reading.
- **Ascertainment cuts both ways.** gnomAD excludes severe pediatric disease cohorts but not adults with mild connective-tissue findings, and classical EDS is widely held to be under-diagnosed.
- **Annotation error remains, and LOFTEE did not filter it here.** Some of the 16 substitutions may not abolish function, and real loss-of-function alleles this method cannot see are missing entirely — including deep-intronic variants such as the one in [#203](https://github.com/lurifaxel/eds/issues/203), whose `C>T` is present in these very files but `AC0`-filtered with zero observed carriers, and structural variants. The errors do not cancel.
- **No functional claim follows.** Nothing here measures collagen V protein, matrix assembly or tissue function, and nothing here changes the access blockers on [#36](https://github.com/lurifaxel/eds/issues/36) and [#38](https://github.com/lurifaxel/eds/issues/38).
- Structural variants, whole-gene deletions and the gnomAD genomes callset were not analysed.

## Independent review

One independent AI reviewer (Opus 5, 2026-12-25) recomputed every table value against the JSON outputs and the primary files, verified the Poisson implementation as the exact Garwood interval, re-fetched all four homopolymer contexts from Ensembl, and confirmed both prevalence citations in their source text. It raised four material findings, all applied here: the indel-inclusive figure was mislabelled and the all-class total was missing; the prevalence comparison did not apply the fractions the report itself quoted, although the repository already held the haploinsufficiency fraction as E175; the artefact filter was applied to COL5A1 only while the comparators' recurrent alleles were read at face value, and the comparators were claimed to behave as predicted when COL1A1 and COL3A1 do not separate; and the ancestry structure of the indel class was omitted although the script computed it. Further findings on the LOFTEE no-op, the call-quality evidence, the severity of the test, missing citations and reproduction gaps are also applied. The reviewer found no error in the constraint lookup or the carrier arithmetic, and judged the reasoning on what constraint cannot show about penetrance sound. Qualified human genetics review remains necessary.

## Reproduction

Acquisition, which the first version of this report omitted:

```
curl -O https://storage.googleapis.com/gcp-public-data--gnomad/release/4.1/constraint/gnomad.v4.1.constraint_metrics.tsv

python3 - <<'EOF'
import pysam
regions = {"col5a1": ("9", 134641724, 134844843), "col1a1": ("17", 50184101, 50201704),
           "col3a1": ("2", 188974371, 189012746), "col5a2": ("2", 189030743, 189225312)}
base = "https://storage.googleapis.com/gcp-public-data--gnomad/release/4.1/vcf/exomes/gnomad.exomes.v4.1.sites.chr%s.vcf.bgz"
for name, (chrom, start, end) in regions.items():
    vf = pysam.VariantFile(base % chrom)
    with open(f"data/issue-200-gnomad-constraint/{name}_exomes_region.vcf", "w") as out:
        out.write(str(vf.header))
        for rec in vf.fetch("chr" + chrom, start - 1, end):
            out.write(str(rec))
EOF
```

Analysis, for each gene:

```
python3 scripts/analyze_gnomad_plof_burden.py --vcf data/issue-200-gnomad-constraint/col5a1_exomes_region.vcf --symbol COL5A1 --transcript NM_000093.5 --json-out data/issue-200-gnomad-constraint/col5a1_plof.json
python3 scripts/analyze_gnomad_plof_burden.py --vcf data/issue-200-gnomad-constraint/col1a1_exomes_region.vcf --symbol COL1A1 --transcript NM_000088.4 --json-out data/issue-200-gnomad-constraint/col1a1_plof.json
python3 scripts/analyze_gnomad_plof_burden.py --vcf data/issue-200-gnomad-constraint/col3a1_exomes_region.vcf --symbol COL3A1 --transcript NM_000090.4 --json-out data/issue-200-gnomad-constraint/col3a1_plof.json
python3 scripts/analyze_gnomad_plof_burden.py --vcf data/issue-200-gnomad-constraint/col5a2_exomes_region.vcf --symbol COL5A2 --transcript NM_000393.5 --json-out data/issue-200-gnomad-constraint/col5a2_plof.json
```

Sources: constraint metrics SHA-256 `68d8abdb7fc48f570869b02dfaa74b9fecaece7fcc5f301ddca40ec1ce12da00` (S572); sites VCFs S573. Software: Python 3.13.18, pysam 0.24.1, scipy 1.18.1. Gene coordinates from the Ensembl REST API, GRCh38, accessed 2026-12-25.
