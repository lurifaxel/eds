# GSE320602 tissue-origin assessment

- **Issue:** [#151](https://github.com/lurifaxel/eds/issues/151)
- **Status:** Completed with independent AI review
- **Scope:** Normal fibroblast baseline RNA only; no cEDS or treatment inference.

## Finding

COL5A1 and COL5A2 point estimates were higher in dermal fibroblasts than oral and lung fibroblasts.
All four estimates exceeded the prespecified 20% descriptive threshold.
Their nominal Welch intervals were wide and included zero.
Between-line comparisons agreed with the mean direction in seven to nine of nine pairs.
This supports a descriptive tissue-associated pattern, not a confirmed effect.

The pattern does not establish selective collagen V regulation.
COL5A2 effects were at or below the median absolute effect of COL1A1, COL1A2, and COL3A1.
COL5A1 exceeded that comparator median, but intervals were broad and no gene-by-tissue interaction was tested.
The fixed ECM context panel also showed variable, sometimes larger effects.
These observations fit broad tissue-associated expression differences at least as well as collagen-V-specific regulation.

Use dermal fibroblasts as the primary controls for dermal cEDS assay comparisons.
Cross-tissue cell lines may provide context, but they should not substitute for dermal controls.
This is a design precaution, not evidence that tissue origin causes a measured effect.

## Dataset and sample provenance

GSE320602 contains 62,754 Ensembl 85 gene rows and 18 human fibroblast RNA-seq libraries.
The deposited integer-count matrix directly measures all eight genes in the frozen panel.
Each tissue group contains three named cell lines and two separately deposited replicate libraries per line.
The article describes three independent cell lines per tissue.
The article reports RNA extraction after 72 hours in serum-free DMEM.
GEO labels the two libraries as replicates and assigns separate BioSample and SRA records.
Neither source clarifies whether these are independent cultures, technical replicates, or sequencing repeats.
No donor identifiers, age, sex, or cross-tissue matching information are available in the reviewed records.

Dermal cultures came from redundant normal skin collected at a UK hospital.
Two oral fibroblast cultures were purchased, and one came from an academic laboratory.
Three normal adult lung fibroblast cultures were purchased.
Thus tissue is confounded with source and potentially donor and culture history.
The groups are not matched by line number or known donor.
No cEDS cells, interventions, collagen protein measurements, fibril measurements, or functional endpoints are included.

## Frozen analysis

The eight genes were selected before inspecting additional effects.
Primary targets were COL5A1 and COL5A2.
Fibrillar comparators were COL1A1, COL1A2, and COL3A1.
The fixed ECM context panel was DCN, LUM, and FN1.

The analysis used edgeR TMM normalization and log2 CPM with prior count 2.
This bounded reanalysis differs from the article's DESeq2 analysis and does not reproduce its genome-wide results.
It averaged normalized library values within each named cell line.
It compared dermal-minus-oral and dermal-minus-lung means separately.
Each contrast used three named cell lines per group, without pairing by line number.
Nominal Welch 95% intervals summarize between-line uncertainty.
No p-values or equivalence claims were calculated.
The 20% descriptive threshold corresponds to absolute log2 fold change 0.263.
Comparator differences are descriptive, not interaction tests.

## Primary target estimates

| Contrast | Gene | Log2 difference | Fold change | Nominal 95% interval | Aligned line pairs |
| --- | --- | ---: | ---: | ---: | ---: |
| Dermal minus oral | COL5A1 | 1.174 | 2.26 | -0.432 to 2.781 | 8/9 |
| Dermal minus lung | COL5A1 | 1.560 | 2.95 | -0.237 to 3.357 | 9/9 |
| Dermal minus oral | COL5A2 | 0.749 | 1.68 | -0.884 to 2.381 | 7/9 |
| Dermal minus lung | COL5A2 | 0.391 | 1.31 | -0.543 to 1.324 | 7/9 |

Every target point estimate crossed the threshold, but no interval excluded zero.
These intervals are not adjusted for a broader discovery search because none was performed.
Full aggregate results for all eight prespecified genes are in [the contrast table](outputs/issue-151/contrast_summary.csv).

## Limitations and next evidence

The three-line groups provide little precision and cannot separate tissue from source, donor, or culture history.
Unknown replicate semantics prevent using the two libraries to estimate independent donor variability.
Grouping within cell line avoids counting those libraries as independent tissue-level samples.
TMM and RNA-seq measure relative transcript abundance, not absolute RNA per cell or functional collagen.
The article’s overall research question concerns fibroblast lipid biology in squamous cell cancer.
Its selection and culture conditions may not represent cEDS dermal fibroblasts.
NCBI GEO allows public access but notes that submitters may retain intellectual-property claims.
The raw matrix and all line-level values remain local and are not redistributed here.

The single most informative missing item is donor- and replicate-resolved provenance for these 18 libraries.
It should identify independent cultures, donor relationships across tissue groups, and whether replicate labels represent biological or technical repeats.
If that provenance cannot be obtained, a larger standardized, donor-resolved multi-tissue baseline panel would be needed to estimate tissue effects reliably.
No external contact was made.

## Independent critical review

A separate AI reviewer independently refit the official ignored matrix and reproduced all four target estimates and intervals.
The reviewer also verified the line-direction counts, comparator interpretation, and tracked-data boundary.
The reviewer found no remaining material scientific or reproducibility error after checksum and interval tests were added.
This AI review is not qualified clinical, laboratory, or statistical expert review.

## Reproducibility

The script validates the compressed GEO matrix against the frozen SHA-256 before analysis.
That checksum is `68506284088fa89fc23bb9bfd78dddfedd918455689f41514d409d2d95fa903b`.
The GEO SOFT metadata SHA-256 is `e87dfa615dea400203ad7aa4e170ac84cf957b95d43942eabd7b0feb27a62133`.
The analysis used R 4.2.2 and edgeR 3.40.2, not the article's R 4.3.0 and DESeq2 1.28.1 pipeline.
Download the public matrix and SOFT metadata from the linked GEO record into local storage.
Run `Rscript scripts/analyze_gse320602_tissue_origin.R COUNTS.txt.gz OUTPUT_DIR`.
Choose an output directory under ignored `data/` or outside the repository because the script writes local-only line values.
Three offline tests pass with R and edgeR installed.
The test fixtures verify aggregation, contrast direction, missing-gene rejection, and the output boundary.

## Sources

- [GEO series GSE320602](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE320602), accessed 2026-12-07.
- [Budden et al., Nature Metabolism (2026), PMID 42045479](https://pmc.ncbi.nlm.nih.gov/articles/PMC13218938/).
- [NCBI GEO data-use disclaimer](https://www.ncbi.nlm.nih.gov/geo/info/disclaimer.html).
- Source and evidence records: S390–S392 and E217–E218.
