# GSE264169 cilengitide RNA-seq contrast

**Issue:** [#94](https://github.com/lurifaxel/eds/issues/94)  
**Track:** T03, with T01 transcript context  
**Status:** Exploratory; independent critical review complete without material errors  
**Checked:** 2026-12-04

## Question and design

Does day-14 cilengitide treatment associate with altered `Col5a1` or `Col5a2` RNA in the acute conditional Col5a1 knockout mouse wound model?

The [mapping audit](gse264169-mapping-audit.md) confirms all 12 cilengitide-file count columns map one-to-one to GEO samples. The primary paper and Series design identify the cilengitide samples as day 14; their individual GEO records omit time.

The [analysis script](../scripts/analyze_gse264169_cilengitide.R) uses the raw integer counts from the checksum-verified file. It validates sample order against the saved mapping artifact, then fits `~ group` across four WT vehicle, four CKO vehicle, and four CKO cilengitide samples. It calculates one prespecified contrast: CKO cilengitide versus CKO vehicle. The gene filter is `rowSums(counts) > 1`. DESeq2's default independent filtering and Benjamini-Hochberg adjustment were retained.

No sex covariate was added because GEO does not report sex for these samples. No other contrast or GSE167128 analysis was run.

## Results

| Mouse gene | Log2 fold change | Standard error | P value | BH adjusted P value |
|---|---:|---:|---:|---:|
| `Col5a1` | -0.602 | 0.697 | 0.388 | 0.545 |
| `Col5a2` | -0.833 | 0.619 | 0.178 | 0.311 |

Both estimates are negative, matching the direction of the earlier descriptive CPM comparison. Neither gene meets BH-adjusted `p < 0.05`. The estimates are uncertain with four animals per group; this is not evidence that cilengitide has no transcript effect.

The [saved target result](gse264169-results/cilengitide-collagen-v-deseq2.json) includes normalized counts for all 12 samples, estimates, input hashes, software versions, and the tested-feature count. There were 19,393 retained count features after filtering: 19,392 annotated gene-symbol rows and one unannotated feature labeled `NA`. That feature remains in the fitted model and multiple-testing family; it is not a gene. The full model and single contrast are cached under the ignored `research/gse264169-results/cache/` directory. Cache keys include input, mapping, script, R, and DESeq2 versions. Checkpoints were written atomically.

An independent reviewer confirmed the one-to-one mapping, the single contrast, cache behavior, the parser fix, and the statistical interpretation. The reviewer noted the unannotated `NA` row; it is now distinguished from annotated genes above. Qualified specialist review remains pending.

## Execution and reproducibility

The first attempt stopped before model fitting because R's default table reader interpreted the literal gene symbol `NA` as missing. The script now preserves literal gene symbols and separately rejects genuinely missing labels. The corrected run completed one model and one contrast.

The model used R 4.2.2, Bioconductor 3.16, DESeq2 1.38.3, and jsonlite 1.8.3. These package and software details are recorded in [session information](gse264169-results/sessionInfo.txt). The DESeq2 model, contrast, and stage checkpoint are saved separately. A subsequent resume check reused both cached objects. That resume took 3.74 seconds wall time and 3.55 CPU seconds, with 747 MB peak RSS and no swapping. These are cache-resume measurements, not timings for the original fit.

The CPM script's descriptive results were not recomputed as inferential evidence. The earlier GSE167128 models and contrasts remain untouched.

## Interpretation limits

This is bulk wound RNA from an acute adult fibroblast-lineage biallelic knockout model. It is not human cEDS or lifelong COL5A1 haploinsufficiency. Cell composition and wound severity may affect RNA abundance. Four samples per group limit precision, and sex is unreported. The paper's pre-injury treatment design and closure outcome do not establish that the RNA estimates mediate healing.

RNA abundance does not establish collagen V protein, secretion, assembly, fibril architecture, or function. No causal treatment claim, clinical implication, or drug ranking follows. Qualified expert review remains necessary for translational interpretation.

## Sources

- [Kelly-Scumpia et al., 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11389543/), study methods and day-14 treatment design.
- [GEO GSE264169](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE264169), sample records and count files.
- [Bioconductor 3.16 release](https://bioconductor.org/news/bioc_3_16_release/), compatible with R 4.2.
- [DESeq2 1.38.3 archive](https://bioconductor.org/packages/3.16/bioc/bin/macosx/big-sur-arm64/contrib/4.2/DESeq2_1.38.3.tgz).
- [DESeq2 methods](https://doi.org/10.1186/s13059-014-0550-8).
