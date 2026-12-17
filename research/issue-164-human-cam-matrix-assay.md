# Human fibroblast-sheet collagen V and mechanics assessment

**Issue:** [#164](https://github.com/lurifaxel/eds/issues/164)

**Track:** T01, functional collagen V restoration

**Assessment date:** 2026-12-11

**Primary source:** Kawecki et al., *Biomaterials Science* (2022), [PMID 35700514](https://pubmed.ncbi.nlm.nih.gov/35700514/), [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC9275472/), [DOI 10.1039/D1BM01933C](https://doi.org/10.1039/D1BM01933C).

## Decision

Use the study as an external co-measurement precedent in the laboratory checklist. It shows that deposited matrix protein measurements and mechanical sheet outcomes can be studied across human fibroblast donors.

It does not qualify a collagen V assay, establish selective collagen V contribution to strength, or predict cEDS outcomes. Keep #36 and #38 blocked.

## Cohort, units, and sample relationship

The study used arm-skin fibroblasts from 21 consenting adults, aged 39–81 years. Donors had end-stage renal disease and required arteriovenous access for hemodialysis. The cells were described as normal dermal fibroblasts, not cEDS cells.

CAM sheets were made under GMP conditions after eight to twelve weeks. Cells were seeded at passages P3–P6. The article reports three technical proteomics replicates per donor from one production batch per donor.

Strength, thickness, and hydroxyproline used six tissues per donor from one batch. The sGAG assay used four samples per donor. These are within-donor subsamples, not independent donors.

The paper does not document one-to-one matching of proteomics punches with the mechanical or biochemical specimens. It supports measurements from the same donor-production context, not identical specimens or a fully paired assay workflow.

## Proteomics method and reported scale

The CAMs were washed using high-salt and EDTA buffer, then extracted with urea and thiourea. Hydroxylamine and guanidine treatment preceded reduction, alkylation, and trypsin digestion.

Spectra were searched with SEQUEST HT in Proteome Discoverer 2.4 against the UniProt 2020-03 human reference proteome. Peptide validation retained high-confidence identifications at a stated 1% peptide-level false-positive rate.

Protein abundance was calculated as the sum of unique-ion peptide signals. The study retained proteins quantified by at least two unique peptides and a statistical p-value below 0.05. Intensities are relative signals; the authors warn against comparing abundance across proteins because detection efficiencies differ.

Figure 3 presents donor signals relative to the across-donor mean on a log2 scale. This is a relative profile, not absolute protein quantity. The reported CVs describe between-donor variation and do not measure analytical repeatability.

## COL5A1, COL5A2, and prespecified comparators

The prespecified primary comparators are the two major fibrillar collagen I chains, COL1A1 and COL1A2. Their broader coverage and peptide counts provide context for detectability; cross-protein intensity comparisons are invalid.

| Protein | Coverage | Unique peptides | Mean signal | SD | Reported CV | Recalculated CV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| COL5A1 | 21% | 27 | 3.89 × 10⁷ | 2.4 × 10⁷ | 62% | 61.7% |
| COL5A2 | 21% | 28 | 9.15 × 10⁷ | 5.5 × 10⁷ | 60% | 60.1% |
| COL1A1 | 62% | 108 | 1.11 × 10¹⁰ | 8.5 × 10⁹ | 76% | 76.6% |
| COL1A2 | 63% | 94 | 9.35 × 10⁹ | 6.3 × 10⁹ | 68% | 67.4% |

Recalculated CV equals the table SD divided by the table mean, multiplied by 100. Rounding reproduces the reported values. These aggregate values permit a check of arithmetic, not donor-level estimates or uncertainty.

COL5A1 and COL5A2 each correlated with hydroxyproline, a bulk collagen proxy: r=0.54, p=0.012, and r=0.49, p=0.025, respectively. COL1A1 and COL1A2 also correlated with hydroxyproline, at r=0.58 and r=0.57.

The article reports COL1A1 as the only protein associated with puncture strength. It does not report COL5A1 or COL5A2 as significantly associated with strength. These findings do not establish type V selectivity or a causal role.

## Statistical and source limitations

The correlation analyses used two-tailed Pearson coefficients with p<0.05. The methods do not report multiplicity adjustment across the many protein-property comparisons. The COL5A1 and COL5A2 p-values are nominal and vulnerable to false-positive selection.

The article contains an internal discrepancy: Results report strength–hydroxyproline r=0.70, while Discussion reports r=0.51. The value 0.51 also appears as thickness–hydroxyproline elsewhere. Without sample-level data, this cannot be resolved. Do not select either strength estimate as definitive.

The article and PMC record expose aggregate tables and supplementary figures, but this review found no linked machine-readable donor-level matrix or repository accession. Figure values were not digitized. Donor-level correlations and proteomics estimates therefore could not be recalculated.

The article is © Royal Society of Chemistry 2022. No open reuse license was identified in the checked record. This report paraphrases and summarizes published aggregate findings without reproducing figures or donor-level values.

## Interpretation for assay selection

The study supports the feasibility of combining deposited-matrix proteomics with mechanical outcomes across multiple human fibroblast donors. It also demonstrates substantial donor-to-donor variation in both chain signals and sheet properties.

Reported donor-level signals for COL5A1 and COL5A2 were positively correlated with hydroxyproline, and many matrix proteins show broad co-variation. This pattern is consistent with general matrix-output differences; it does not demonstrate selective type V regulation.

The assay measured peptide-detectable chains after matrix extraction. It had no intervention or experimental control arm. It did not establish intact chains, native trimer assembly, fibril incorporation, collagen-V-specific function, or analytical repeatability. The ESRD cohort is not a cEDS model, and cEDS transfer remains untested.

The result most likely to change the decision would be donor-resolved, machine-readable data linking type V measurements to matched mechanics, with assay replicates and a prespecified collagen comparator panel. This could test whether either chain adds a distinct association beyond bulk collagen and donor-wide matrix output.

## Reproducibility and provenance

This desk assessment used the published article tables, methods, figures’ captions, PubMed record, and PMC record, accessed 2026-12-11. No local or private data were used. No figure values were digitized.

The four CV checks are reproducible from the aggregate mean and SD values printed in Table 1 using `100 × SD / mean`. Correlations cannot be independently recomputed without donor-level data. No scripts or external data files were needed.

The repository registry test suite ran but had three unrelated failures: a case-sensitive expectation, older rows with incorrect column counts, and duplicate legacy source URLs. The new S418 and E232 entries parsed with the expected columns and cross-reference. The later registry integrity follow-up is documented in [issue #182](issue-182-registry-integrity.md).

## Review and disposition

The checklist now includes this study as a co-measurement precedent, with explicit donor, assay, and transfer limitations. This updates assay discussion only; it does not clear access, model, resource, or expert-review gates.

Independent AI critical review found no material scientific error. The review recommended association-focused wording and an explicit statement that no intervention arm existed; both are included. Qualified laboratory review remains necessary before any assay is selected for #36. No experiment, outreach, purchase, or therapeutic recommendation occurred.
