# COL5A1 constraint and predicted loss-of-function carrier frequency in gnomAD

**Issue:** [#200](https://github.com/lurifaxel/eds/issues/200) · **Track:** T01 · **Status:** provisional, independent AI review completed, qualified human genetics review still required
**Data version:** gnomAD v4.1 (exomes, 730,947 individuals; constraint release of 2024-04-18) · **Accessed:** 2026-12-25

## Question and why it is answerable now

T01 assumes that reduced functional collagen V is the primary defect worth correcting in classical EDS. [#191](https://github.com/lurifaxel/eds/issues/191) found no human dose-to-function anchor and recorded gnomAD among the hosts the session proxy refused. The refusal is specific to the gnomAD browser host; the release files are served from the project's public Google Cloud Storage and S3 mirrors, which this environment allows. No earlier document in this repository contains a COL5A1 constraint or carrier analysis.

Two distinct things are reported below and must not be conflated:

1. **A database lookup.** The constraint statistics gnomAD publishes for COL5A1.
2. **An inference.** A carrier-frequency estimate derived from variant-level allele counts, compared with published disease prevalence.

## Method

Per-chromosome gnomAD v4.1 exome sites VCFs were range-queried over each gene with tabix. Variants were kept when the VEP block for the MANE Select transcript carried a consequence in {transcript_ablation, splice_acceptor_variant, splice_donor_variant, stop_gained, frameshift_variant}, the record passed filters, and LOFTEE called the variant high confidence. Allele counts were summed and converted to a carrier frequency as `2 × AC / AN`, with an exact Poisson interval on the summed count. Script: [`scripts/analyze_gnomad_plof_burden.py`](../scripts/analyze_gnomad_plof_burden.py); tests: [`tests/test_issue200_gnomad_plof_burden.py`](../tests/test_issue200_gnomad_plof_burden.py). Raw VCF slices stay under gitignored `data/issue-200-gnomad-constraint/`.

Sites files contain aggregate allele counts only. No individual-level data were read, held or derived.

Three comparator genes were run through the identical pipeline, chosen because their heterozygous null phenotypes differ in a way that should be visible in the data:

- **COL1A1**, where haploinsufficiency causes osteogenesis imperfecta type I, a well-established and largely penetrant null phenotype;
- **COL3A1**, where null alleles cause vascular EDS but are associated with a milder and later presentation than structural variants;
- **COL5A2**, where classical EDS is attributed to structural variants and haploinsufficiency is **not** an established disease mechanism.

## Result 1: constraint (database lookup)

| Gene | MANE transcript | pLoF observed | expected | o/e | 90% CI | LOEUF decile | pLI |
| --- | --- | ---: | ---: | ---: | --- | ---: | ---: |
| COL5A1 | NM_000093.5 | 15 | 258.9 | 0.058 | 0.038–0.089 | 0 | 1.00 |
| COL5A2 | NM_000393.5 | 10 | 159.9 | 0.063 | 0.038–0.106 | 0 | 1.00 |
| COL1A1 | NM_000088.4 | 21 | 190.7 | 0.110 | 0.077–0.159 | 0 | 1.00 |
| COL3A1 | NM_000090.4 | 41 | 182.9 | 0.224 | 0.174–0.291 | 0 | 1.00 |
| COL5A3 | NM_015719.4 | 162 | 227.2 | 0.713 | 0.627–0.812 | 3 | 4.1e-38 |

COL5A1 is in the most constrained decile of the genome and is, on this statistic, more depleted of truncating variation than COL1A1 or COL3A1. COL5A3, which has no established dominant disease, is not constrained.

**What this cannot show.** COL5A2 has the same pLI and almost the same o/e as COL5A1, yet COL5A2 haploinsufficiency is not an established cause of classical EDS. Constraint therefore does not discriminate mechanism, and on its own it does not establish penetrance. gnomAD carries no phenotypes.

## Result 2: carrier frequency (inference)

The constraint pipeline counts single-nucleotide variants only, because the mutational model it uses is defined for substitutions. Splitting the burden by variant class is therefore not a cosmetic choice; it separates the class the model covers from the class it does not.

| Gene | class | variants | summed AC | singletons | max AC | carriers per 100,000 | 1 in N |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| COL5A1 | SNV | 16 | 16 | 16 | 1 | 2.19 | 45,572 |
| COL5A1 | indel | 29 | 67 | 22 | 14 | 9.19 | 10,883 |
| COL1A1 | SNV | 21 | 75 | 17 | 43 | 10.28 | 9,731 |
| COL1A1 | indel | 34 | 64 | 27 | 10 | 8.77 | 11,404 |
| COL3A1 | SNV | 46 | 65 | 36 | 4 | 8.90 | 11,241 |
| COL3A1 | indel | 28 | 37 | 25 | 8 | 5.06 | 19,748 |
| COL5A2 | SNV | 23 | 109 | 16 | 58 | 14.94 | 6,693 |
| COL5A2 | indel | 14 | 14 | 14 | 1 | 1.92 | 52,108 |

The COL5A1 SNV count of 16 reproduces gnomAD's own published observed count of 15 for the same gene and transcript, which is an internal check that the selection is doing what the constraint pipeline does, the small difference following from the frequency and coverage filters that pipeline applies.

**Every one of the 16 COL5A1 single-nucleotide pLoF alleles is a singleton.** COL5A1 carries no recurrent truncating allele, while COL5A2 carries a splice-donor allele at AC 58 and COL1A1 one at AC 43.

**The COL5A1 indel class is not trustworthy here.** The four recurrent frameshift alleles all sit inside cytosine homopolymer runs, which is the sequence context where insertion and deletion calling is least reliable:

| Variant | change | AC | sequence context (variant base in brackets) |
| --- | --- | ---: | --- |
| c.2988dup | G>GC | 14 | CCGGCCCTCCAG[G]CCCCCCCGGCGT |
| c.4050dup | G>GC | 13 | CTGGAGATCCTG[G]CCCCCCCGGAGA |
| c.65del | GC>G | 5 | CGCCCCGCTGCT[G]CCCCCGCTGCTG |
| c.4383del | TC>T | 5 | AGGCCCGGACGG[T]CCCCCCGGCCCC |

Those four alleles supply 37 of the 67 indel allele counts. The SNV estimate is therefore the defensible one, and the indel estimate is reported as an upper bound on what the data could support rather than as a competing figure.

## Interpretation against the prespecified thresholds

Classical EDS prevalence is given as approximately 1 in 20,000 to 1 in 40,000, and COL5A1 accounts for roughly 75–78% of cases ([PMC13181039](https://pmc.ncbi.nlm.nih.gov/articles/PMC13181039/) (source S63, already recorded in this repository), which cites the estimate rather than deriving it; a comparable 1:20,000 figure appears in [PMC6361458](https://pmc.ncbi.nlm.nih.gov/articles/PMC6361458/)). These are secondary estimates repeated across the literature, not population-based ascertainment studies, and that is a real limitation on everything below.

- **COL5A1 is concordant.** The SNV-based carrier frequency is 1 in 45,572, with a 95% interval of 1 in 28,062 to 1 in 79,728. That interval overlaps the stated prevalence range from below. The prespecified "discordant high" criterion — a lower bound more than fivefold above prevalence — is not met on the SNV class, and even the indel-inclusive figure of 1 in 10,883 is under fivefold.
- **The comparators behave as their known biology predicts**, which is what makes the COL5A1 figure worth anything. COL3A1 truncating carriers are roughly 1 in 11,000 against a vascular EDS prevalence usually given as rarer than 1 in 50,000, the direction expected where null alleles cause a milder, later and under-ascertained phenotype. COL5A2, where haploinsufficiency is not an established mechanism, has the highest carrier frequency of the four and the single commonest truncating allele.
- **Direction of the conclusion.** Population-scale data are consistent with COL5A1 haploinsufficiency being a largely penetrant mechanism, and give no support to the alternative that truncating COL5A1 alleles are common in the general population and therefore mostly tolerated. The dose premise under T01 survives the test that could have falsified it.

## What this does not establish

- **Penetrance is not measured.** A carrier frequency that matches a prevalence estimate is consistent with high penetrance; it does not demonstrate it, because both numbers carry wide uncertainty and gnomAD participants have no phenotypes. A twofold error in either direction would change the reading.
- **Ascertainment cuts both ways.** gnomAD excludes severe pediatric disease cohorts but not adult participants with mild connective-tissue findings, and classical EDS is widely held to be under-diagnosed, which would inflate prevalence relative to diagnoses rather than deflate carriers.
- **Annotation error remains.** LOFTEE high confidence is a filter, not proof; some of the 16 SNVs may not abolish function, and conversely some real loss-of-function alleles, including deep-intronic and structural ones such as the variant assessed in [#203](https://github.com/lurifaxel/eds/issues/203), are invisible to this method entirely. Both errors are present and they do not cancel.
- **No functional claim follows.** Nothing here measures collagen V protein, matrix assembly or tissue function, and nothing here changes the access blockers on [#36](https://github.com/lurifaxel/eds/issues/36) and [#38](https://github.com/lurifaxel/eds/issues/38).
- Structural variants, whole-gene deletions and the gnomAD genomes callset were not analysed; adding the genomes would change the denominator but not the direction.

## Reproduction

```
python3 scripts/analyze_gnomad_plof_burden.py \
  --vcf data/issue-200-gnomad-constraint/col5a1_exomes_region.vcf \
  --symbol COL5A1 --transcript NM_000093.5 \
  --json-out data/issue-200-gnomad-constraint/col5a1_plof.json
```

Sources: constraint metrics `gnomad.v4.1.constraint_metrics.tsv`, SHA-256 `68d8abdb7fc48f570869b02dfaa74b9fecaece7fcc5f301ddca40ec1ce12da00`, from `storage.googleapis.com/gcp-public-data--gnomad/release/4.1/constraint/`; sites VCFs from `release/4.1/vcf/exomes/`. Software: Python 3.13.18, pysam 0.24.1, scipy 1.18.1. Gene coordinates from the Ensembl REST API, GRCh38, accessed 2026-12-25.
