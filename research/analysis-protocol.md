# Initial analysis protocol

Status: planned, not executed. This is a feasibility protocol, not a preregistered statistical analysis.

1. Retrieve GEO metadata with `python3 scripts/fetch_geo.py`; preserve the manifest. Retrieve expression files only after checking size, provenance, and terms.
2. Build a sample table from GEO and publications. Verify sample IDs, variants, genotype, age, sex, passage, batch, treatment, time, and replicates. Mark missing values explicitly.
3. Confirm human platform probes and gene mappings, mouse count provenance, and versioned LINCS gene annotations. Assess relevant cell types and perturbation controls.
4. Before modeling, specify contrasts, filtering, normalization, covariates, multiple-testing correction, quality-control rules, and exclusion criteria. If confounding prevents estimation, stop and document it.
   GSE117680 case status is perfectly confounded with scan date. See [the sample audit](geo-sample-curation.md).
5. Assess sensitivity to individual donors and subtype. Report effect sizes and uncertainty. Four cases cannot support reliable subtype-stratified inference without further data.
6. Treat mouse wound tissue and human cultured fibroblasts separately. Account for tissue composition, intervention, time, and species before comparing pathways.
7. Consider connectivity only as hypothesis generation. Check gene-space coverage, inferred genes, cell context, dose, and direction. Benchmark against appropriate controls and independent data.
8. Confirm any candidate using allele-specific expression, type V collagen protein assembly and secretion, fibril morphology, matrix organization, and relevant functional assays.

Record software versions, input hashes, commands, seeds, exclusions, and outputs. No analysis should be presented as evidence of patient benefit.
