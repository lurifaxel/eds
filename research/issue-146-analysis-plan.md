# Issue #146: GESTALT collagen V age analysis plan

## Question and scope

In healthy, cultured GESTALT primary dermal fibroblasts, are COL5A1 and COL5A2 abundance materially associated with chronological donor age? This is calibration for future cEDS work, not a cEDS disease signature or treatment study.

## Frozen analysis

- Donor is the unit; age is continuous. The paired RNA and protein layers describe the same cohort and are not independent replication.
- Primary RNA estimand: published DESeq2 linear-model age coefficient adjusted for sex and collection batch. Use the paper's coefficient and standard error when available; identify the coefficient scale from the table and methods before conversion. Refit only if published target-level estimates are insufficient and source counts plus metadata support the stated model.
- Primary protein estimand: published age coefficient for each quantified protein group, using the original study's log2-transformed, globally normalized and median-polished TMT abundance, adjusted for gender, race, and BMI. If donor-level processed values can be verified, reproduce target and comparator coefficients with those covariates and confidence intervals. Do not equate protein-group signal with secreted, assembled, deposited, or functional collagen V.
- Report target availability, coefficients, standard errors or confidence intervals, nominal and adjusted p-values, per-decade and 20-year fold changes, and percentage changes. If uncertainty cannot be reproduced from published summaries, state that rather than infer it.
- Comparator panel is fixed before target inspection: COL1A1, COL1A2, COL3A1, COL11A1, and COL11A2, where directly measured and identifiable. Do not add genes after viewing target results.
- Practical effect threshold is a 20% abundance change over 20 years: ratio at least 1.20 or at most 0.80. This is a provisional decision threshold, not an established biological threshold. Report continuous estimates and uncertainty regardless of threshold.
- Do not infer causation. Do not pool cohorts, platforms, RNA and protein, or measurement scales. Any external cohort is a separate, descriptive check.

## Pre-outcome checks

Verify sample and donor identifiers, age, sex, collection batch, mutation status, assay type, protein identifiers, direct COL5A1/COL5A2 coverage, source-table completeness, access terms, and checksums. Inspect table schemas and methods before extracting target rows. Keep public processed inputs local and ignored; do not download raw reads.

## Interpretation and falsification

An estimate clearly inside the practical-effect region with uncertainty excluding a 20% change argues against age as a major driver in this cohort. Intervals spanning the threshold are inconclusive. RNA-protein disagreement is evidence of layer-specific association, not a reason to privilege either layer. No result from healthy cells generalizes directly to cEDS or establishes functional collagen V production.

## Stop conditions

Stop without new fitting if the original studies and public target-level results already answer the scoped question. Stop proteomics if donor mapping, chain-level identification, covariates, normalization, or reuse terms cannot be verified within the issue budget. Do not substitute missing values with zero or treat technical measurements as biological replication.
