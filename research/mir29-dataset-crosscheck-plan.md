# miR-29 perturbation dataset cross-check: analysis plan

Issue [#41](https://github.com/lurifaxel/eds/issues/41). Plan recorded 2026-12-02 before inspecting COL5A1 or COL5A2 values from GSE42613 and GSE18651.

## Question and hypotheses

Do independent fibroblast perturbation datasets show the expected direction of COL5A1 and COL5A2 RNA changes after miR-29 inhibition or mimic treatment?

Primary targets are COL5A1 and COL5A2. A miR-29b mimic is expected to lower direct target RNA. miR-29 knockdown is expected to increase target RNA. Competing explanations include cell type, dose, cell state, platform, batch, probe annotation, or proliferation effects. Directional agreement does not prove direct binding or functional collagen V rescue.

## Datasets and contrasts

- **GSE42613:** Three neonatal human dermal fibroblast cell lines received miR-29b mimic or a negative control. GEO describes four two-color arrays because one sample was labeled and hybridized twice. Cy5 represents mimic and Cy3 control. Treat arrays as paired treatment/control contrasts. Verify whether the duplicated sample is technical before collapsing it. Report three cell-line effects; do not count technical repeats as independent biological replicates.
- **GSE18651:** IMR-90 human fetal lung fibroblasts received 50 nM or 100 nM miR-29 LNA knockdown, compared with 100 nM scrambled control. The experiment has three samples per group and a 48-hour endpoint on GPL6244. Treat culture replicates as within-line experiments, not independent donors. Analyze each dose separately against control.
- **GSE45564:** Use the existing assessment as a normal human dermal fibroblast inhibitor comparison. Donor independence and pairing remain unresolved. Do not recalculate unless archived inputs or a material mapping issue requires it.

Do not pool studies, doses, tissues, platforms, or replicate units. GSE42613 and GSE18651 provide opposite perturbation directions and different tissues. They are complementary mechanistic contexts, not replications of the same experiment.

## Target and context panel

Primary panel: COL5A1 and COL5A2. Secondary context panel: COL1A1, COL1A2, COL3A1, COL4A1, COL4A2, FN1, ACTA2, and CTGF. These genes were selected before inspecting target results because prior repository analyses use them as matrix or cell-state markers.

Use the GEO platform annotations archived for each platform. Retain every probe or transcript cluster mapped unambiguously to one panel gene. Report mappings separately; do not select probes by observed effect or average distinct probes as if they were independent genes. Document absent, ambiguous, or multiply mapped targets.

## Analysis and decision limits

For GSE42613, retrieve the GEO sample records and use their processed 10,963-probe Cy5/Cy3 log2 ratio tables. Confirm channel assignments and control pairing from sample metadata. Map probe IDs to GPL6480 annotations, retaining all unambiguous probes. GEO reports that identical-sequence probes were averaged and low-signal or flagged probes were removed. Collapse the duplicated sample only at the cell-line level. Report values for each of the three cell lines and descriptive across-line summaries.

For GSE18651, use GEO's processed sample-level expression data only after verifying its normalization and sample mapping. Report each treatment sample, the within-dose group mean, standard deviation, and mean difference for each panel probe. Keep doses separate. Do not pool with the dermal study.

These small studies do not support broad drug ranking or cEDS-specific inference. Report no genome-wide differential-expression claims. Do not use technical duplicates as independent observations. Avoid p-values or adjusted significance unless the experimental unit, processing, and model are verified and the method is adequate. No functional collagen protein, assembly, secretion, deposition, fibril, or tissue endpoint is measured.

Preserve public input URLs, retrieval date, byte counts, SHA-256 hashes, platform annotation version, sample table, commands, software versions, and all target-panel results. Do not redistribute restricted files. Check current source terms before any redistribution.

## Decision rules

Opposite-direction COL5A1 or COL5A2 RNA effects across mimic and knockdown datasets are directionally coherent, but do not establish direct targeting. An opposite or mixed response weakens a simple universal directional model but does not disprove context-specific regulation. Missing or ambiguous probes make that target unassessable in that platform. A failure to detect a response is not a null biological result without adequate sensitivity.

Advance a COL5A1 restoration claim only with independent donor evidence in genotype-verified cEDS cells and functional protein or matrix outcomes. Preserve all negative and ambiguous results.
