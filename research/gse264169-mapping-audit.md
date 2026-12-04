# GSE264169 treatment and count mapping audit

**Issue:** [#1](https://github.com/lurifaxel/eds/issues/1)  
**Track:** T03, with T02 data-analysis relevance  
**Status:** Provisional source reconciliation; no treatment contrast or gene-expression summary has been calculated.  
**Checked:** 2026-12-04

## Research question and decision threshold

Can public GEO records and the primary article identify the treatment arms and count columns well enough to interpret direct mouse Col5a1 and Col5a2 RNA measurements?

A group-level description requires a reproducible mapping from each count column to a GEO sample and a compatible treatment, genotype, tissue, and timepoint assignment. Individual sample identity remains uncertain where count labels do not match sample titles. Do not use any disputed group for an effect calculation.

## Sources and acquisition

The primary source is Kelly-Scumpia et al., *Modulating the extracellular matrix to treat wound healing defects in Ehlers-Danlos syndrome*, iScience 2024, [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC11389543/), DOI [10.1016/j.isci.2024.110676](https://doi.org/10.1016/j.isci.2024.110676). The paper is open access under CC BY 4.0. It deposits bulk RNA-seq in [GEO GSE264169](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE264169). The GEO browser blocked automated HTML access, but NCBI FTP files and GEO SOFT records were retrieved directly.

On 2026-12-04, the official GEO supplementary files were downloaded to ignored `data/geo/GSE264169-mapping/`:

| File | Bytes | SHA-256 |
|---|---:|---|
| `GSE264169_raw_counts.txt.gz` | 1,228,653 | `d12a3508b883bd841923c17b63b5ef34dda8349dd09c7311a5fc37328fbde467` |
| `GSE264169_cil_rnaseq2.txt.gz` | 522,961 | `e9ef856d2c282011834f04e94e7b35b62d77b7f1d25279e7b59e184dae10cd5c` |

The hashes match the 2026-12-02 records in [the earlier sample audit](geo-sample-curation.md). Fresh GEO Series and Sample SOFT downloads matched those recorded hashes: `ed23a1f8fcb3f524a3fe8bbfbc776db1f1746136f7eb86ad60100c96286d0854` for Series and `053ab3dab0615f9ec4d515027c5c1e4b320135e4c531ee791ba0e8408fd8b4b6` for Samples. The supplementary count data remain untracked and are not redistributed.

NCBI's [GEO disclaimer](https://www.ncbi.nlm.nih.gov/geo/info/disclaimer.html) says NCBI places no restrictions on access or distribution, while submitters may claim intellectual-property rights. No dataset-specific reuse license was located. This audit retains only derived metadata and summaries.

## Verified study context

The paper used inducible, fibroblast-specific, biallelic conditional Col5a1 deletion in adult mice. It is not a human cEDS cohort or a lifelong Col5a1 haploinsufficiency model. RNA came from bulk wound tissue, so altered cell composition can change measured expression.

The authors describe daily intraperitoneal cilengitide at 20 mg/kg, starting 24 hours before wounding and continuing until harvest. Their RNA-seq comparison included wild-type vehicle, conditional-knockout vehicle, and conditional-knockout cilengitide groups at day 14. They also report day-14 RNA-seq for conditional-knockout mice receiving wild-type fibroblasts. The study paper reports wound and inflammatory/epidermal outcomes, not functional type V collagen restoration.

## Mapping evidence observed so far

The `GSE264169_raw_counts.txt.gz` file has 29,082 RefSeq-labeled rows and 23 sample columns. Its columns separate day-14 wild-type vehicle, day-14 conditional-knockout vehicle, day-14 fibroblast-transfer, and day-19 genotype groups. Most names match GEO titles after punctuation normalization. Two conditional-knockout day-14 labels are `CKO1-f_D14` and `CKO2-g_D14`; GEO titles are `CKO_f_D14` and `CKO_g_D14`. Their individual identity mapping remains provisional.

The three day-14 fibroblast-transfer columns closely match GEO titles `CKO_a_fibro_D14` through `CKO_c_fibro_D14`. GEO treatment fields for those samples state only `wounded`. The primary paper independently describes the day-14 CKO plus wild-type fibroblast RNA-seq arm with three biological replicates. This supports the treatment-group interpretation, while the metadata conflict remains recorded.

The day-19 count columns match the GEO titles `2a_WT_D19` through `2c_CKO_D19`. GEO labels all three conditional-knockout day-19 samples as `wounded+WT fibroblasts`. The paper's intervention RNA-seq description instead specifies day-14 harvest for fibroblast transfer. The day-19 treatment assignment is unresolved and will not be used for treatment analysis.

The `GSE264169_cil_rnaseq2.txt.gz` file has 22,831 gene-symbol rows and 12 sample columns. Its three cilengitide sample names, four wild-type vehicle names, and four CKO vehicle names match GEO sample titles exactly. GEO Sample records omit the time field for cilengitide samples, while the primary paper and Series design identify the RNA-seq groups as day 14. Full sample-to-column reconciliation and a controlled gene-level summary remain pending.

## Limits and next analysis

The raw counts are derived from single-end, 50-bp sequencing mapped to mm9 and quantified over RefSeq exons in SeqMonk, according to the paper. Original analysis code was not reported. The paper states that additional reanalysis information is available from the lead contact on request; no contact has been made.

Before calculating any gene response, finish a one-to-one count-column map, preserve the unresolved `CKO1/CKO2` labels, and exclude the disputed day-19 treatment group. If the exact day-14 cilengitide map remains valid, summarize only mouse `Col5a1` and `Col5a2` counts descriptively. Do not infer functional collagen V or human cEDS benefit.
