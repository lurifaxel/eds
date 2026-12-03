# GSE167128 collagen V perturbation analysis plan

Status: prespecified before inspecting COL5A1 or COL5A2 expression results.

## Question and hypotheses

Can small-molecule perturbations change directly measured COL5A1 or COL5A2 RNA in primary human dermal fibroblasts? The data can test RNA regulation only. More RNA may fail to increase assembled, secreted, or functional collagen V.

The restoration hypothesis predicts a reproducible increase in one or both collagen V transcripts. Competing explanations include sampling variation, treatment-run effects, loss of viable fibroblasts, broad cell-state changes, and inconsistent response between the two collagen genes.

## Inputs and sample scope

- Use GEO accession GSE167128, the submitter's mapped integer count matrix, and its matched sample metadata.
- Analyze only `cellType == GM00942`, the primary dermal fibroblast line. Keep the four HeLa samples and cardiac myocytes out of this analysis.
- Use `condition == DMSOonly-control` as vehicle. Exclude `DMSOHeLa-HeLa` from fibroblast controls.
- Preserve the reported `experiment` as the treatment run. Each treatment condition occurs in only one run, so no model can separate that compound from run effects across runs.
- Primary contrasts compare each treatment only with DMSO controls in the same run. Report a secondary pooled-control sensitivity comparison without implying that it resolves run confounding.
- Apply the original study's minimum `totalCounts > 700,000` sample gate. Report exclusions and remaining replicate counts. Keep manual image fields as context; missing ratings are not failures and morphology scores are not validated viability assays.

## Outcomes and context

Primary outcomes are the direct HTSeq counts for COL5A1 and COL5A2, mapped from the stated hg19 Ensembl gene identifiers. Analyze the 50 single-drug conditions separately from the 25 two-drug combinations. Do not treat a combination as a single-compound effect.

Preselected context genes are COL1A1, COL1A2, COL3A1, FN1, ACTA2, CTGF, SERPINE1, TGFB1, HSPA1A, HMOX1, ATF4, DDIT3, CDKN1A, and MKI67. These signals can flag matrix-state or stress-associated transcription. They do not prove fibrosis, cytotoxicity, or safety.

## Analysis and decision rules

- Use DESeq2 on raw integer counts, separately by fibroblast treatment run, with `~ condition`. This estimates within-run contrasts and avoids comparing treatment wells with controls from other runs.
- Retain the original study's basic low-count filter (`rowSums(counts) > 1`). Report any genes or samples removed before modeling.
- Report log2 fold change, standard error, confidence interval, raw p-value, and within-contrast transcriptome-wide Benjamini-Hochberg adjusted p-value for each gene and condition.
- Also adjust the 150 primary collagen-gene p-values (75 conditions times two genes) together using Benjamini-Hochberg. Report unavailable p-values as unavailable; do not convert them to evidence of no effect.
- For each of the 150 primary contrasts, show normalized replicate values and individual treatment-minus-same-run-control effects. A provisional RNA signal requires an absolute log2 fold change of at least log2(1.5), adjusted p-value below 0.05 across the 150 tests, and all three qualifying replicates moving in the same direction. This is a follow-up screen threshold, not a therapeutic or functional threshold.
- Repeat primary effect estimates using all qualified fibroblast DMSO controls. Compare direction and magnitude with within-run estimates. Mark differences as control sensitivity; do not claim a batch-corrected result.
- Describe contextual gene results without selecting compounds based on secondary endpoints. Flag conditions with incomplete replicates, low sequencing counts, low or discordant image ratings, or stress-associated patterns for caution.

## Limits and stop rules

The study is not a cEDS model and appears to use one donor-derived fibroblast line. The three wells per condition do not provide independent donor replication. Each compound is tested at one study-selected concentration for 96 hours. Drug conditions are confined to one treatment run. No direct collagen V protein, chain stoichiometry, assembly, secretion, deposition, matrix function, or clinical endpoint is measured.

Do not infer that a positive transcript change restores functional collagen V. Do not rank drugs for treatment or recommend personal use. Stop any candidate advancement if direct target mapping, suitable within-run controls, or enough qualifying replicates cannot be verified. Any surviving RNA signal would require independent human fibroblast replication and functional collagen assays before experimental prioritization.
