# COL5A1 3′ UTR variants in Pan-UK Biobank soft-tissue phenotypes

**Issue:** [#202](https://github.com/lurifaxel/eds/issues/202) · **Track:** T04 · **Status:** provisional, independent AI review completed, qualified human genetics review still required
**Data version:** Pan-UK Biobank summary statistics release, phenotype manifest of this release, GRCh37 · **Accessed:** 2026-12-25

## Question

[#191](https://github.com/lurifaxel/eds/issues/191) concluded that no human COL5A1 dose-to-function anchor exists and left one item open: rs12722 biobank summary statistics, "if a host opens". It recorded `pan.ukbb.broadinstitute.org` as refused. The release files are served from a public S3 bucket this environment allows, with tabix indices, so the 3′ UTR can be read without downloading whole phenotype files.

## Method and one corrected error

The phenotype panel was fixed before any query: tendon and synovium (M65, M66, M67, M75, M76, M77), joint derangement (M24), varicose veins (I83), hernia (K40, K42, K43), female genital prolapse (N81) and atrophic skin disorders (L90), all ICD-10 traits, both sexes. Script: [`scripts/query_panukb_region.py`](../scripts/query_panukb_region.py); tests: [`tests/test_issue201_utr_site_constraint.py`](../tests/test_issue201_utr_site_constraint.py).

**A first run of this panel is void and is recorded rather than quietly dropped.** It used GRCh38 coordinates. Pan-UKB publishes on GRCh37, and because chromosome 9 carries data at both coordinates the query returned 19 rare variants from an unrelated locus without any error. The named markers were absent, which is what exposed the mistake. The script now states the assembly requirement in its own documentation. The corrected region is the GRCh37 interval 9:137,734,150–137,736,689, which is the 3′ UTR of the MANE Select transcript; the offset to GRCh38 is 2,891,846 bases, verified against dbSNP's previous-assembly positions for all four named markers.

## Result

| Trait | description | EUR cases | variants returned | smallest meta p |
| --- | --- | ---: | ---: | ---: |
| M75 | Shoulder lesions | 10,863 | 23 | 0.0035 |
| M67 | Other disorders of synovium and tendon | 4,371 | 23 | 0.036 |
| I83 | Varicose veins of lower extremities | 12,059 | 23 | 0.109 |
| K40 | Inguinal hernia | 18,291 | 23 | 0.023 |
| K42 | Umbilical hernia | 4,511 | 23 | 0.175 |
| K43 | Ventral hernia | 4,097 | 23 | 0.199 |
| N81 | Female genital prolapse | 13,114 | 23 | 0.0016 |
| M24, M65, M66, M76, M77, L90 | — | 227–3,240 | 0 | — |

158 association tests were performed, giving a Bonferroni threshold of 3.2e-4. **Nothing in the region reaches it in any trait.** The two smallest p-values, 0.0016 for female genital prolapse and 0.0035 for shoulder lesions, are an order of magnitude short of the corrected threshold and are what 158 tests produce by chance.

For the four markers #191 named, in the seven traits that returned data, every European-ancestry estimate is small and its interval spans zero. The largest absolute effect for rs12722 is in ventral hernia, −0.025 with a standard error of 0.023; in shoulder lesions, the trait closest to the tendon-injury literature, rs12722 gives 0.0023 with a standard error of 0.0141. None of the four markers is flagged low confidence in any trait, and their control allele frequencies (0.56 for rs12722, 0.73 for rs13946, 0.55 for rs3196378, 0.69 for rs1134170) match the published common-variant frequencies, confirming the markers are the intended ones.

## Interpretation

The prespecified reading was that a null counts only if the named markers are present and not low confidence. That condition is met. **At biobank scale, the common COL5A1 3′ UTR variants show no association with any of seven soft-tissue phenotypes**, with intervals tight enough to exclude anything but a small effect. This closes the one item #191 left open and removes the reason to appraise further rs12722 injury studies: the direction-of-effect question in that report, already recorded as low confidence, is now bounded near zero in the largest available sample.

Six of the thirteen prespecified traits returned no rows in this region, and all six are the smallest by case count. That is missing data, not a null, and they are excluded from the conclusion rather than counted toward it.

## What this does not establish

- **Phenotype resolution is the main limit.** ICD-10 hospital codes are not the Achilles-tendinopathy and anterior-cruciate-ligament phenotypes the sports-genetics literature uses. A null here does not contradict those studies on their own endpoints; it bounds the effect on coded hospital diagnoses in a general population.
- **The effect-size scale is not independently verified.** Pan-UKB's own documentation host is refused by this session's proxy, so whether the published coefficients for binary traits are log odds ratios or linear-model coefficients was not confirmed from the source. The conclusion therefore rests on the p-values and on the intervals spanning zero, both of which are scale-invariant, and no odds ratio is quoted.
- **A common-variant null says nothing about rare variants or about dose.** It does not bear on COL5A1 truncating alleles ([#200](https://github.com/lurifaxel/eds/issues/200)) or on whether the conserved miR-29 sites ([#201](https://github.com/lurifaxel/eds/issues/201)) are functional, since none of the four markers lies in a mapped site.
- No per-ancestry heterogeneity analysis, no conditional analysis and no fine-mapping were performed, and UK Biobank's healthy-volunteer ascertainment applies throughout.

## Reproduction

```
python3 scripts/query_panukb_region.py \
  --manifest data/issue-202-biobank/phenotype_manifest.tsv.bgz \
  --phenotypes icd10:M66 icd10:M75 icd10:M67 icd10:M65 icd10:M76 icd10:M77 \
               icd10:M24 icd10:I83 icd10:K40 icd10:K42 icd10:K43 icd10:N81 icd10:L90 \
  --chrom 9 --start 137734150 --end 137736689 \
  --json-out data/issue-202-biobank/utr_region_results_grch37.json
```

Manifest and summary statistics from `pan-ukb-us-east-1.s3.amazonaws.com`; marker positions in both assemblies from NCBI dbSNP via `eutils`, accessed 2026-12-25. Software: Python 3.13.18, pysam 0.24.1.
