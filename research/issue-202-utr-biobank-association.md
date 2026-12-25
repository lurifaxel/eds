# COL5A1 3′ UTR variants in Pan-UK Biobank soft-tissue phenotypes

**Issue:** [#202](https://github.com/lurifaxel/eds/issues/202) · **Track:** T04 · **Status:** provisional; independent AI review completed and its findings applied; qualified human genetics review still required
**Data version:** Pan-UK Biobank summary statistics release, GRCh37 · **Accessed:** 2026-12-25

## Question and what was already known

[#191](https://github.com/lurifaxel/eds/issues/191) concluded that no human COL5A1 dose-to-function anchor exists and left one item open: rs12722 biobank summary statistics, "if a host opens". It recorded `pan.ukbb.broadinstitute.org` as refused. The release files are served from a public S3 bucket this environment allows, with tabix indices, so the 3′ UTR can be read without downloading whole files.

**The repository already held part of this answer and it is cited here rather than rediscovered.** E305 and #191 record Kim 2021 (S536), a UK Biobank plus Kaiser Achilles-tendinopathy GWAS with 12,354 cases, which found rs1134170 at OR 1.00, p = 0.89 and rs4919510 at OR 0.97, p = 0.09; #191 already read its own biobank falsification limb as met on that basis. What this report adds is direct biobank-scale estimates for **rs12722, rs13946 and rs3196378**, which no source in the repository had tested at that scale, and seven phenotypes beyond Achilles tendinopathy.

## Method and one corrected error

The phenotype panel was fixed before any query: tendon and synovium (M65, M66, M67, M75, M76, M77), joint derangement (M24), varicose veins (I83), hernia (K40, K42, K43), female genital prolapse (N81) and atrophic skin disorders (L90), all ICD-10 traits, both sexes. Script: [`scripts/query_panukb_region.py`](../scripts/query_panukb_region.py); tests: [`tests/test_issue202_panukb_query.py`](../tests/test_issue202_panukb_query.py).

**A first run of this panel is void and is recorded rather than quietly dropped.** It used GRCh38 coordinates. Pan-UKB publishes on GRCh37, and because chromosome 9 carries data at both coordinates the query returned 19 variants, mostly rare but including several common ones, from an unrelated locus without any error. The named markers were absent, which is what exposed the mistake. The script now states the assembly requirement in its own documentation. The corrected region is the GRCh37 interval 9:137,734,150–137,736,689, the 3′ UTR of the MANE Select transcript; the offset to GRCh38 is 2,891,846 bases, verified against dbSNP's previous-assembly positions for all four named markers.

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

158 association tests give a Bonferroni threshold of 3.2e-4. Nothing in the region reaches it in any trait; the two smallest p-values are short of it by five- and elevenfold.

### The coefficient scale, resolved from the data

The project's own documentation host is refused by this session's proxy, so the published coefficient scale for binary traits could not be read from the source. It is nonetheless determined by the data. For rs12722 across the seven traits, whose case fractions span 0.0097 to 0.0435, the standard error times the square root of the case count is almost constant at 1.45 to 1.55, while the standard error divided by the square root of p(1−p) varies fourfold, from 0.056 to 0.230. A log-odds coefficient has a standard error proportional to the inverse square root of the case count; a risk-difference coefficient has one proportional to the square root of p(1−p). The first pattern is what the data show and the second is not, and separately the two lead variants in N81 carry coefficients near −0.10 against a case fraction of 0.031, which no risk difference can take. **These are log odds ratios.**

That allows the bound the conclusion needs:

| Marker | trait with the tightest estimate | OR | 95% CI |
| --- | --- | ---: | --- |
| rs12722 | K40 inguinal hernia | 1.007 | 0.985–1.030 |
| rs12722 | M75 shoulder lesions | 1.002 | 0.975–1.030 |
| rs12722 | K43 ventral hernia (largest absolute effect) | 0.975 | 0.933–1.019 |

Across all seven traits every one of the four markers has an interval containing 1, and none is flagged low confidence. Control allele frequencies — 0.56 for rs12722, 0.73 for rs13946, 0.55 for rs3196378, 0.69 for rs1134170 — match the published common-variant frequencies, confirming the markers are the intended ones.

### Multiple-testing scheme, and what it hides

A Bonferroni correction over 158 tests is conservative in a way that favours a null, so the alternative is reported too. The 23 variants span 2.5 kb and are not independent, and the seven traits include three hernia codes and two tendon codes. Under a within-trait correction (0.05 divided by the 22 or 23 tests in that trait), six of the seven traits still show nothing, and **N81 female genital prolapse does cross its own threshold**: p = 0.0016 against 2.2e-3. Its two smallest p-values, 0.0016 and 0.0020, come from variants at allele frequency 0.042 and 0.040 with coefficients −0.0993 and −0.0990, which is one signal in linkage disequilibrium counted twice rather than two findings. Neither variant is among the four prespecified markers. The honest statement is that this is a nominal within-trait signal at a rare variant in a trait that was one of thirteen screened, that it does not survive correction across the panel, and that it would need replication before meaning anything.

### Why six traits returned nothing

Those six are the smallest by case count. Their files are readable: for M65, L90 and M24 the surrounding 1 Mb returns 10,339 rows each. But a 10 kb window containing the 3′ UTR returns zero rows in M65 where M75 returns 96, so the absence is local to this region in those traits and is not a contig-naming or index failure. The most likely cause is Pan-UKB's per-phenotype allele-count and confidence filtering at low case counts; the exact rule was not confirmed, because the documentation host is refused. Either way this is missing data, excluded from the conclusion rather than counted toward it.

## Interpretation

The prespecified reading was that a null counts only if the named markers are present and not low confidence. That condition is met. **At biobank scale the common COL5A1 3′ UTR variants show no association with any of seven soft-tissue phenotypes, with odds-ratio intervals of roughly 0.98 to 1.03 at the best-powered trait.** This closes the item #191 left open, consistent with and extending Kim 2021: there is no longer a reason to appraise further rs12722 studies *as evidence of a COL5A1 dose effect on coded hospital diagnoses*. It does not remove the reason to appraise them on their own endpoints, which this analysis does not measure.

## What this does not establish

- **Phenotype resolution is the main limit.** ICD-10 hospital codes are not the Achilles-tendinopathy and anterior-cruciate-ligament phenotypes the sports-genetics literature uses. A null here does not contradict those studies on their own endpoints; it bounds the effect on coded hospital diagnoses in a general population with healthy-volunteer ascertainment.
- **The null is for the common markers.** Ten of the 23 variants tested have control allele frequencies below 1% and their intervals are an order of magnitude wider than the markers'; they are present in the tally and essentially unpowered, so "nothing in the region" should be read as "nothing at the markers, and no adequately powered test of the rest".
- **A common-variant null says nothing about rare variants or about dose.** It does not bear on COL5A1 truncating alleles ([#200](https://github.com/lurifaxel/eds/issues/200)) or on whether the conserved miR-29 sites ([#201](https://github.com/lurifaxel/eds/issues/201)) are functional; none of the four markers lies in a mapped site.
- No per-ancestry heterogeneity analysis, no conditional analysis and no fine-mapping were performed.

## Independent review

One independent AI reviewer (Opus 5, 2026-12-25) verified every table value against the JSON, confirmed all four markers' positions in both assemblies at dbSNP, and judged the assembly correction and the preservation of the void run to be handled correctly. Two material findings are applied here: the earlier claim that the intervals excluded anything but a small effect was not supported while the coefficient scale was left open, and the scale is resolvable from the data without the refused host; and the claim to close an open question overstated what was new, because the repository already held Kim 2021 as E305. Findings on the within-trait correction, the zero-row mechanism and the positive control, the rare-variant caveat, the missing tests for the query script, and two numerical overstatements are also applied. Qualified human genetics review remains necessary.

## Reproduction

```
curl -O https://pan-ukb-us-east-1.s3.amazonaws.com/sumstats_release/phenotype_manifest.tsv.bgz

python3 scripts/query_panukb_region.py \
  --manifest data/issue-202-biobank/phenotype_manifest.tsv.bgz \
  --phenotypes icd10:M66 icd10:M75 icd10:M67 icd10:M65 icd10:M76 icd10:M77 \
               icd10:M24 icd10:I83 icd10:K40 icd10:K42 icd10:K43 icd10:N81 icd10:L90 \
  --chrom 9 --start 137734150 --end 137736689 \
  --json-out data/issue-202-biobank/utr_region_results_grch37.json
```

Manifest and summary statistics from `pan-ukb-us-east-1.s3.amazonaws.com` (S577); marker positions in both assemblies from NCBI dbSNP via `eutils`, accessed 2026-12-25. Software: Python 3.13.18, pysam 0.24.1.
