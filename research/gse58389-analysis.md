# GSE58389 donor-paired cyclic-stretch analysis

**Issue:** [#130](https://github.com/lurifaxel/eds/issues/130)  
**Status:** Independently reviewed and integrated via PR #133 at commit `51bdf0f`
**Tracks:** T01, T03  
**Scope:** Feasibility and targeted analysis of type V collagen RNA under acute cyclic stretch in non-cEDS primary dermal fibroblasts.

## Finding

GSE58389 can support a reproducible donor-paired analysis of COL5A1 and COL5A2 RNA. It cannot test collagen V protein production, fibril assembly, matrix function, or cEDS benefit.

One COL5A2 probe met a 5% Benjamini–Hochberg threshold at 24 hours, with a decrease of 0.199 log2 units (95% moderated CI −0.325 to −0.072, adjusted P=.034). This is not a restoration signal. The probe is the only unique COL5A2 design, represented by two repeated array features. COL1A2 also decreased at 5 hours (−0.132 log2 units, 95% CI −0.225 to −0.038, adjusted P=.043), so the dataset does not show a collagen V-specific effect.

No COL5A1 probe passed adjustment. Two of three probes had nominal 5-hour increases: +0.222 and +0.236 log2 units, with adjusted P=.080 and .066. At 24 hours, the three estimates were −.146, +.047, and +.163, with positive donor-level differences in 1/10, 6/10, and 8/10 donors, respectively. The corrected COL1A2 result is a comparator signal at a different timepoint. The observed patterns do not establish a collagen V-specific response or a validated biological response.

## Dataset and mapping

The primary study used primary human dermal fibroblasts from ten donors, with static and cyclic-stretch samples at 5 and 24 hours. The design has all four conditions for every donor. Stretch was 16% elongation at 0.5 Hz in a half-sinusoid regimen. The GEO matrix has 40 samples and 62,973 feature rows. The study paper describes background correction, quantile normalization, log2 transformation, and quality-flag filtering of about 42% of probes [S346–S347].

The public matrix contains 62,973 rows, almost matching the 62,976 feature IDs in the official GPL13607 old annotation table. Thus, the matrix appears to retain nearly all platform rows despite the paper's stated filtering. The deposited matrix lacks the original feature quality flags and the exact filtered-feature list. We could not determine which target probes passed the authors' original QC. This limits confidence in the targeted estimates.

Feature IDs matched exactly to the platform annotation. Several feature IDs share the same ProbeName, including two COL5A1 features and two COL5A2 features. These repeated spots were averaged by ProbeName before model fitting, without using expression effects or significance. This yielded 42,545 unique probe labels. COL5A1 maps to three unique probes; COL5A2 maps to one. The COL5A2 estimate therefore lacks independent probe-level concordance.

GEO describes normalized signal intensity, and the deposited matrix is already log2 quantile-normalized. The analysis did not renormalize it. The article is CC BY-NC-ND 3.0; the GEO series has no separate reuse license identified. The source matrix and old platform annotation remain local and are not redistributed. The source registry records access and licensing notes [S346–S349].

## Prespecified analysis

The analysis used `limma` 3.54.2 with donor fixed effects and a four-level treatment-by-time factor. The design was full rank (13/13 columns; 27 residual degrees of freedom). No batch term was estimable from the deposited sample metadata. The paper reports no batch effects in its sample-distance heatmap, but raw array-level quality data are unavailable. Robust empirical Bayes moderation was applied once to the three prespecified contrasts:

1. Stretch minus static at 5 hours.
2. Stretch minus static at 24 hours.
3. The 24-hour stretch effect minus the 5-hour stretch effect.

Replicate array features sharing a ProbeName were averaged before fitting. Benjamini–Hochberg correction was applied across 42,545 unique probe labels within each contrast. Reported 95% intervals use moderated residual variance and degrees of freedom. Target genes were directly mapped from GEO feature IDs and platform symbols. The comparator panel was fixed before target-value inspection: COL1A1, COL1A2, and COL3A1. Donor-level target differences are retained in the output table.

## Reproduction

Download the [GEO series matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE58nnn/GSE58389/matrix/GSE58389_series_matrix.txt.gz) and [GPL13607 annotation table](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL13607&targ=self&form=text&view=data), then run:

```sh
Rscript scripts/analyze_gse58389.R GSE58389_series_matrix.txt.gz GPL13607.txt research/outputs/gse58389
```

The script requires R 4.2.2, Bioconductor 3.16 `limma` 3.54.2, `statmod` 1.5.0, and `jsonlite` 1.8.3. The manifest records input SHA-256 checksums, model, contrasts, and package versions. The script accepts compressed or uncompressed GEO text files. The current local input checksums are:

- Series matrix: `5f8942eeef5531b68cc41797db9a706510a08edaed5c73be85d238f21bae7c2b`
- GPL13607 annotation: `3791d59c64ce8b61e3a24def01608cd8561630e0f80121173e42a04ca4914e0b`

Tracked outputs include the manifest, all-probe contrast table, target-probe table, and donor-level target effects. Automated checks validate the sample and probe counts, direct target mappings, contrast coverage, and output integrity.

## Interpretation and limitations

This is an exploratory reanalysis of an acute mechanical-stretch model in non-cEDS fibroblasts. It tests a transcriptional response to mechanical strain, not collagen V restoration. It does not include COL5A1 haploinsufficiency or dominant-negative cEDS cells, a disease comparator, protein abundance, secretion, trimer assembly, matrix incorporation, fibril structure, tensile function, or clinical outcomes.

The original paper's quality-filter description conflicts with the near-complete feature set in the deposited matrix. The original filter cannot be reconstructed without feature-level quality information. Repeated-spot averaging and the donor fixed-effect model are analysis choices that may not exactly reproduce the authors' original analysis. A published reanalysis reuses this same dataset and is not independent validation [S348].

The small cohort limits precision. The corrected COL5A2 decrease is a transcript-level observation in one non-cEDS experiment. Failure of other probes to pass correction does not prove no biological response. Conversely, nominal P values do not justify selecting individual probes. Probe disagreement, the single COL5A2 probe, unknown QC retention, and absence of cEDS context argue against treating this study as evidence for functional collagen V restoration or compensation.

## Next steps

No priority change or new candidate is justified. The data support feasibility of direct transcript measurement and paired modeling, but they do not resolve cEDS restoration or compensation. The existing experimental-validation issues remain blocked by qualified cells and functional assay resources. Revisit this dataset only if the deposited quality flags or original filtered probe list become available.

## Independent critical review

A separate reviewer reran the analysis from the deposited inputs. All four outputs matched exactly. The reviewer confirmed the design, contrast signs, confidence intervals, BH family, feature mapping, repeated-spot averaging, and target estimates. No material analytical corrections were required. The reviewer emphasized retaining the uncertainty around the original feature-QC filtering; qualified specialist review remains appropriate before any biological or therapeutic claim.
