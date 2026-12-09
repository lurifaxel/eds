# Issue #159: collagen V RNA across MSC secretome fractions

## Question and conclusion

Does COL5A1 or COL5A2 change consistently after exposure to small EVs, non-small EVs, or EV-depleted conditioned medium in GSE251807?

**Conclusion:** no selective collagen V RNA response is supported. Both collagen V genes have near-zero descriptive contrasts after MSC-derived small EVs.
Non-small EV contrasts are slightly negative in both batches. This does not reproduce the lower COL5A1/COL5A2 estimates reported for endothelial-cell EVs in GSE293186.
The studies use different EV sources. They are not a head-to-head comparison. Neither dataset is a cEDS model.

This is a null, RNA-only observation in commercially sourced normal human dermal fibroblasts. It does not evaluate secretion, assembly, matrix deposition, mechanics, or disease modification.
No candidate or track priority is advanced.

## Sources and provenance

- [GSE251807 GEO record](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE251807) [S400].
  [Primary article](https://pmc.ncbi.nlm.nih.gov/articles/PMC12134064/) [S399].
  [BioProject PRJNA1055484](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1055484).
  GEO lists 32 human RNA-seq samples and a processed normalized-count table. The article is CC BY.
  No dataset-specific license was located. GEO advises that submitter rights may apply [S390].
  Source files remain ignored locally and are not redistributed.
- The compressed family SOFT file and normalized-count table were downloaded from the official NCBI FTP paths on 2026-12-09. SHA-256: SOFT `7c88469aa57460c8f2d06846b6058518fe22819d31bce65c817e232a01c3f1bb`; matrix `032d1c8e2e9638b8d9c2939adc3eee3789927b49a067bb692e816b0ead9580ef`.
- The article identifies recipient NHDFs as PromoCell C-12302, lot 412Z029.2. Cells were thawed at P2 and expanded to P6–8 for RNA-seq.
  PromoCell identifies C-12302 as adult-donor NHDFs [S401]. The article calls samples biological replicates.
  It does not specify whether those replicates are independent cultures, passages, or donors. GEO provides no donor IDs or library crosswalk.
  The biological unit remains unresolved. These data do not establish population-level replication.
- GEO SOFT titles are `EV_1–8` and `NEXO_1–8`. The matrix labels those groups `sEV_1–8` and `NsEV_1–8`.
  Sample descriptions confirm EV means small EV and NEXO means non-small EV. Suffixes 1–4 map to batch 1; suffixes 5–8 map to batch 2.
  Suffixes identify samples, not paired donors. GEO does not document technical-repeat relationships among the samples.
- Accession map: CM, GSM7988497–8500; DM, GSM7988501–8504; batch-1 DMEM, GSM7988505–8508; batch-1 sEV, GSM7988509–8512; batch-1 NsEV, GSM7988513–8516.
  Batch-2 DMEM is GSM7988517–8520; sEV is GSM7988521–8524; NsEV is GSM7988525–8528.
- The article reports a PCA batch effect. It says batch was included in its DESeq2 analysis.
  Methods specify gene-level read counts, DESeq2 v1.42.0, and standardized treatment-versus-DMEM contrasts on a log2 fold-change scale.
  Main results emphasize MSC-sEV versus DMEM. The article gives no standalone COL5A1 or COL5A2 estimates.
  The deposited matrix contains normalized counts, not raw gene-level counts. The authors' p-values and adjusted p-values cannot be refit from this matrix alone.

## Prespecified analysis

Primary outcomes were COL5A1 and COL5A2. The context panel was fixed before extracting either outcome.
It includes COL1A1, COL1A2, and COL3A1 (fibrillar collagen); FN1 (matrix); ELN (elastic matrix); ACTA2 (contractile state); and MMP1 (matrix remodeling).
The panel provides descriptive context, not a formal selectivity test.

Gene symbols were mapped to human Ensembl IDs through Ensembl REST [S402]. Each ID was checked against the matrix.
For each batch, the analysis compares each treatment with its same-batch DMEM control. It reports log2 ratios of arithmetic mean normalized counts.
It does not pair sample suffixes, pool batches, fit inferential models, or assign p-values. CM and DM appear only in batch 1.

Reproduce after placing the two official files under the ignored data path:

```sh
python3 scripts/analyze_gse251807_secretome.py \
  data/issue-159-secretome-fractions/soft.gz \
  data/issue-159-secretome-fractions/counts.csv.gz \
  data/issue-159-secretome-fractions/summary.json
python3 -m unittest tests.test_analyze_gse251807_secretome -v
```

The script writes aggregate output only under ignored `data/`. It does not expose per-sample values.
The tracked report contains aggregate contrasts only.

## Results

Values are descriptive log2 ratios of treatment and same-batch DMEM arithmetic means. Positive values indicate higher submitted normalized counts under treatment.

| Batch | Treatment | COL5A1 | COL5A2 |
| --- | --- | ---: | ---: |
| 1 | MSC-CM | 0.017 | -0.035 |
| 1 | EV-depleted medium (DM) | -0.103 | -0.130 |
| 1 | Non-small EVs (NsEV) | -0.034 | 0.011 |
| 1 | Small EVs (sEV) | 0.083 | 0.044 |
| 2 | Non-small EVs (NsEV) | -0.140 | -0.146 |
| 2 | Small EVs (sEV) | -0.011 | -0.015 |

Small-EV collagen V point estimates are close to zero in both batches. Non-small-EV estimates are modestly negative in both.
The fixed panel does not show a distinct collagen V response. Other transcripts vary more in direction and magnitude.
Examples include a COL3A1 decrease under batch-1 NsEV and higher ELN under batch-2 sEV. These exploratory observations do not establish broader matrix benefit or harm.

## Interpretation and limitations

- Comparisons use batch-matched DMEM, not donor pairing or paired sample suffixes. Each batch contains treatments and DMEM controls.
- The summary compares CM, DM, sEV, and NsEV separately against DMEM. It does not compare fractions directly.
  Direct fraction contrasts would still face unresolved culture units. They would not establish collagen V selectivity.
- The article calls DM EV-depleted medium. It defines NsEV as discards from differential-centrifugation steps.
  These are operational fractions. They are not chemically defined or compositionally equivalent interventions.
- The article reports one recipient cell product and lot. It calls samples biological replicates.
  Neither the paper nor GEO identifies donors or defines culture-level replicates. Four libraries per condition are not four donors.
- Normalized counts support descriptive point estimates, not re-fitting the authors' negative-binomial model. No statistical significance or selectivity claim is made.
- The study uses healthy fibroblasts, not COL5A1-haploinsufficient cEDS cells. RNA abundance does not establish functional collagen V production.
- GSE293186 tested endothelial-cell-derived EVs for 72 hours in primary dermal fibroblasts [E221].
  EV source, preparation, exposure time, and donor structure differ. The cross-study point estimates do not establish contradiction or a general EV effect.

## Decision and follow-up

Close #159 as a completed descriptive audit. The analysis supports no candidate, binding-site study, or experimental follow-up.
Position-resolved data are not relevant or available. The most decision-changing gap is a donor-resolved comparison in genotype-confirmed COL5A1-haploinsufficient fibroblasts.
It should use independent replicates and collagen protein and matrix-function endpoints. This work is outside this public-data task.
No speculative issue is opened.

Independent review found no material scientific errors. A duplicate-matrix guard was added after review.
No clinical or experimental recommendations follow from this result.
