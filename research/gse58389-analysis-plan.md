# Issue #130: GSE58389 donor-paired cyclic stretch analysis plan

## Question and decision value

Does cyclic stretch alter COL5A1 or COL5A2 RNA in primary human dermal fibroblasts at 5 or 24 hours? Does the stretch response differ by time? A direct paired analysis may clarify whether collagen V changes accompany a broad fibrillar-collagen response. It cannot establish cEDS relevance or functional protein production.

## Dataset and scope

GSE58389 contains Agilent GPL13607 microarray profiles from 10 primary human dermal fibroblast donors. The design has static and stretched samples at 5 and 24 hours for each donor. Cells received 16% cyclic elongation at 0.5 Hz. The primary paper reports background correction, between-array quantile normalization, log2 transformation, and quality-flag filtering. It filtered about 42% of probes for low signal. [S346; S347]

Use the GEO series matrix and platform annotation. Do not download the 496 MB raw archive. The GSE record provides processed normalized signal intensities; GEO does not identify a separate reuse license for those files. Keep source data local and uncommitted. [S346; S349]

A later paper reanalyzed the same accession using GEO2R and selected probes with nominal p<0.05 and absolute log fold change above 0.5. It is not independent replication. This analysis will preserve all mapped target probes and use donor-blocked estimates with genome-wide multiplicity correction. [S348]

## Prespecified analysis

1. Verify 40 unique samples and a complete four-condition set for each of ten donors.
2. Verify GPL13607 feature identifiers, the submitted log2 expression scale, matrix completeness, and platform mappings before examining collagen target values.
3. Use only directly mapped probes. Retain every valid probe for each target; do not select by observed effect or significance.
4. Fit one limma model with donor, time, stretch, and time-by-stretch terms. Confirm the design matrix is full rank.
5. Estimate three contrasts: stretch minus static at 5 hours, stretch minus static at 24 hours, and the difference between those stretch effects (24 hours minus 5 hours).
6. Report every COL5A1 and COL5A2 probe estimate, confidence interval, raw p-value, and Benjamini–Hochberg adjusted p-value across all tested probes within each contrast.
7. Summarize target-probe counts and directional concordance. Also report donor-specific target differences. Never replace probe-level results with a selected best probe.
8. Use COL1A1, COL1A2, and COL3A1 as prespecified fibrillar-collagen comparators. Treat all results as RNA-level observations.

## Quality gates and uncertainty

Stop or record a feasibility no-go if sample-to-donor pairing, target probe mapping, expression scale, or required matrix values cannot be verified. Do not impute missing arrays. If multiple target probes disagree, report the disagreement and do not claim a gene-level directional response. Record any processing batch metadata and include a term only if it is estimable without aliasing the prespecified effects.

The donors are not classified as cEDS. The dataset does not report COL5A1 mutation subtype. Stretch-induced RNA does not establish secreted collagen V, heterotrimer assembly, matrix deposition, fibril mechanics, or clinical benefit. Results cannot distinguish COL5A1 haploinsufficiency from dominant-negative cEDS.

## Falsification and interpretation

The hypothesis that cyclic stretch produces a consistent collagen V RNA response is weakened if mapped probes are absent, probe directions conflict, or paired effects are small and uncertain at both timepoints. A shared response with COL1A1/COL1A2/COL3A1 would weaken collagen V specificity. A response at only one timepoint would support time dependence, not restoration.

No treatment candidate, patient recommendation, priority change, or cEDS efficacy claim will follow from this dataset alone.

## Reproducibility and review

Archive input URLs, retrieval date, sizes, and SHA-256 digests. Save sample mapping, probe mappings, model outputs, and software versions. Keep raw and processed GEO files ignored by Git. Run offline tests for acquisition validation and contrast construction. Obtain independent critical review before integrating the final result.

## Sources

- [S346] GEO GSE58389: <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE58389>
- [S347] Reichenbach et al., *Gene expression in response to cyclic mechanical stretch in primary human dermal fibroblasts*: <https://pmc.ncbi.nlm.nih.gov/articles/PMC4535970/>
- [S348] Dong et al., *Identification of Common Hub Genes in Human Dermal Fibroblasts Stimulated by Mechanical Stretch at Both the Early and Late Stages*: <https://pmc.ncbi.nlm.nih.gov/articles/PMC9058084/>
- [S349] GEO GPL13607: <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL13607>
