# Passage-associated collagen V RNA in GSE297406

**Issue:** [#149](https://github.com/lurifaxel/eds/issues/149)  
**Status:** Complete; independently reviewed exploratory assessment

**Accessed:** 2026-12-07

## Question and conclusion

Does passage 15 versus passage 5 change COL5A1 or COL5A2 RNA in the study's cultured human dermal fibroblasts, and is the change selective?

Both targets are directly measured, and both estimates are lower at passage 15.
COL5A1's ratio is 0.79 (95% interval 0.68–0.92). COL5A2's ratio is 0.58 (0.50–0.67).
The directions agree, but collagen I and III comparators also decline.
This supports a passage-associated RNA shift, but does not establish preferential collagen V regulation.

The count-level model treats the four GEO-described biological replicates per group as independent units. GEO sample titles use matching batch numbers across passages, but neither GEO nor the paper states that these are matched cultures or donors. No batch pairing was imposed. Donor identity, number, sex, age, catalog, and genotype are not reported. Therefore estimates describe this study's commercial cell source and cannot establish a general donor effect.

## Source and sample audit

The [GEO series](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE297406) profiles human dermal fibroblasts. It has four samples at p5 and four at p15.
GEO titles them passage 5/15, batch 1–4. It describes four biological replicates per group.
The records say cells came from Lonza. They were cultured in DMEM with 10% FBS and penicillin/streptomycin.
The [primary paper](https://doi.org/10.1038/s41467-025-61590-8) names Lonza. Its inspected methods omit donor and lot identifiers.

Libraries used QuantSeq 3-prime mRNA-seq and single-end 75 bp reads. Reads aligned to hg19 with Bowtie2.
The paper and GEO describe count filtering, TMM normalization, log2-CPM transformation, and limma empirical Bayes.
The deposited CSV labels its integer, non-negative values as raw counts. It has 25,736 feature rows and eight sample columns.
COL5A1 maps to one row with Entrez 1289. COL5A2 maps to one row with Entrez 1290.
Both targets are measured directly, not computationally inferred.

The matrix repeats COL11A2 across seven transcript-labeled rows. Those rows were not summed because the deposited structure does not establish that summing them yields a gene-level count without double counting. COL11A2 is therefore missing from the inferential comparison. COL11A1 is retained but lowly expressed.

## Prespecified analysis

The [frozen plan](issue-149-analysis-plan.md) fixed targets, comparators, markers, contrast, and a 20% reference before target inspection.
The analysis used GEO's raw-count CSV and columns `p5_1`–`p5_4` and `p15_1`–`p15_4`.
The paper states it removed zero-count entries and genes with total counts below six.
We applied the reproducible total-count threshold, which removes all-zero rows but keeps partial zeros.
The paper does not clarify whether its zero-count rule also excluded rows with any sample-level zero.
It then calculated TMM factors.
It transformed counts to log2-CPM with edgeR's default prior count.
It fitted an unpaired `~ passage` model with limma and default empirical Bayes moderation.
The contrast is passage 15 minus passage 5 on log2-CPM. Positive values indicate higher abundance at p15.
Intervals use moderated standard errors and total degrees of freedom.
BH adjustment uses the planned family size of 12. Eleven genes are testable.
COL11A2 is untestable because of duplicate direct rows, but remains in the adjustment size.

The paper publishes the total-count cutoff, but not its design matrix, log-CPM prior count, or limma options.
This analysis follows the described method, but cannot reproduce unpublished settings exactly.
The unpaired design avoids unsupported batch pairing.
Inference is conditional on GEO's biological-replicate descriptions and does not estimate donor variation.

## Fixed-panel results

Values are passage 15 versus passage 5. Ratios and intervals are exponentiated log2-CPM effects. The 20% region is a provisional decision aid, not a validated biological threshold.

| Gene | Role | Ratio | 95% interval | BH-adjusted p |
| --- | --- | ---: | ---: | ---: |
| COL5A1 | target | 0.790 | 0.681–0.917 | 0.0088 |
| COL5A2 | target | 0.582 | 0.503–0.675 | 0.000097 |
| COL1A1 | matrix comparator | 0.580 | 0.484–0.695 | 0.00026 |
| COL1A2 | matrix comparator | 0.746 | 0.650–0.856 | 0.0019 |
| COL3A1 | matrix comparator | 0.437 | 0.377–0.506 | 0.0000058 |
| COL11A1 | matrix comparator | 0.086 | 0.041–0.180 | 0.00016 |
| COL11A2 | matrix comparator | Not estimated | Duplicate rows | Not estimated |
| CDKN1A | cell-state marker | 0.887 | 0.779–1.009 | 0.076 |
| CDKN2A | cell-state marker | 1.105 | 0.916–1.333 | 0.279 |
| MKI67 | proliferation marker | 0.357 | 0.299–0.427 | 0.0000058 |
| PCNA | proliferation marker | 0.701 | 0.594–0.826 | 0.0019 |
| TOP2A | proliferation marker | 0.241 | 0.207–0.281 | 0.00000033 |

COL5A1's point estimate is just beyond a 20% decrease, but its interval includes smaller changes. COL5A2's interval remains below 0.80.
COL1A1, COL3A1, and proliferation markers also decline substantially.
This pattern does not establish preferential collagen V regulation.
We did not formally test differences between gene-level passage effects.
CDKN1A and CDKN2A do not show a concordant increase. These data do not establish senescence causation.

## Evidence grade and limitations

- **Experimental observation:** GEO and the paper describe p5 and p15 hDF RNA-seq samples from a Lonza source. The series metadata label four biological replicates per passage.
- **Computational observation:** A fixed-panel limma analysis estimates lower COL5A1 and COL5A2 abundance at p15, alongside other fibrillar collagens and proliferation markers.
- **Assessment:** Passage is associated with lower expression across this fixed collagen panel. Preferential collagen V regulation remains untested.
- **Not established:** Donor replication, donor variability, senescence causality, or transcript isoform resolution.
- **Also not established:** Protein abundance, secretion, chain stoichiometry, fibril assembly, deposition, mechanics, wound healing, cEDS relevance, or therapeutic effect.

GEO sample labels and its biological-replicate statement support a within-study contrast. They do not disclose the biological unit or prove independent donors.
Identical batch labels across passages do not establish pairing. GEO and the paper do not resolve whether the source used one donor or multiple lots.

The paper's CC BY-NC-ND 4.0 license covers article material, not necessarily the GEO count file.
NCBI GEO says it places no restrictions on data use, while warning that submitters may claim rights.
We found no dataset-specific license or claim in the GSE297406 record.
This noncommercial analysis relies on NCBI's stated policy, cites the source, and does not redistribute its count file.
Raw data and derived sample-level values remain local and ignored.
Commercial use or source redistribution requires further rights verification.

## Reproducibility

The source files were downloaded from official NCBI GEO URLs on 2026-12-07. Files and SHA-256 checksums:

| File | Compressed size | SHA-256 |
| --- | ---: | --- |
| `GSE297406_family.soft.gz` | 3.2 KB | `80ece8af0aebf2da9668a71acb57e73cad4575e086a13e2066c7d47349eb7964` |
| `GSE297406_series_matrix.txt.gz` | 3.0 KB | `15b21239021cf450fec28ba8824c98a68c9c35bbf61e6516f85e9f8ff7f56b40` |
| `GSE297406_hDF_raw_counts_p5_to_p15.csv.gz` | 1.5 MB | `807d7a66c9385535352d6231076db56cc5514c914c33a28fc807f1decbe2add4` |

The frozen plan, analysis script, fixed-panel test, source hashes, and aggregate results are tracked. The raw matrix, normalized sample values, and fitted model remain local under ignored `data/issue-149-passage/`.

Run with R 4.2.2, edgeR 3.40.2, and limma 3.54.2:

```sh
Rscript scripts/analyze_gse297406_passage.R \
  data/issue-149-passage/GSE297406_hDF_raw_counts_p5_to_p15.csv.gz \
  data/issue-149-passage/results
python3 -m unittest tests.test_issue_149_gse297406 -v
```

The fitted model and normalization/sample summary are saved to the output directory so later report or review failures do not require refitting.
The first local run exposed an index shift after low-count filtering. The script now remaps target rows after filtering, and the test covers this case.

## Independent critical review

A separate AI reviewer independently refit the model and recalculated BH adjustment with a family size of 12.
It reproduced all estimates and displayed adjusted p-values.
It confirmed target mappings, sample limitations, duplicate handling, and the filtering-index test.
No material corrections remain.
This review does not provide qualified clinical or laboratory oversight.

## Most useful next evidence

The key missing evidence is donor-identified, matched p5/p15 transcriptomes from independent primary fibroblast donors.
Recorded passage pairing and cell lots would show whether these broad shifts generalize and whether collagen V differs across donors.
Functional collagen V assays would still be needed to assess restoration.

No treatment candidate or priority change follows. Keep #36 and #38 blocked. Resume this question only when donor-resolved passage data become available; otherwise further analysis of this eight-sample dataset is low value.

## Sources

1. Song Y, et al. *Unveiling aging heterogeneities in human dermal fibroblasts via nanosensor chemical cytometry.* Nat Commun. 2025;16:6276. [doi:10.1038/s41467-025-61590-8](https://doi.org/10.1038/s41467-025-61590-8). [Full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC12238425/).
2. NCBI GEO. [GSE297406 series and sample records](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE297406).
3. NCBI GEO. [Data-use disclaimer](https://www.ncbi.nlm.nih.gov/geo/info/disclaimer.html).
