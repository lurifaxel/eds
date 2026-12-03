# Issue #76: FGFR inhibition shows context-dependent collagen V RNA

Status: bounded computational assessment complete; provisional pending independent review. No compound advances.

## Decision

Do not treat AZD4547 as a collagen V restoration candidate. The same compound is associated with higher COL5A1 and COL5A2 RNA in one non-EDS dermal fibroblast line, but lower RNA for both genes in a wild-type cardiac organoid model of fibrosis. Neither study measured functional collagen V.

The opposing directions make cell and disease context a critical variable. The cardiac findings do not falsify a dermal effect, and the dermal RNA signal does not predict cEDS benefit. This is a useful mechanism discriminator, not evidence for treatment.

## Verified evidence

AZD4547 is a potent inhibitor of FGFR1, FGFR2, and FGFR3 in biochemical assays. Its reported enzyme IC50 values are 0.2, 2.5, and 1.8 nM, respectively. It is less potent against FGFR4 and also inhibits KDR at higher concentrations (S219). These pharmacology values do not establish target engagement in either expression dataset.

GSE167128 directly measures COL5A1 and COL5A2 in GM00942 dermal fibroblasts. In one 96-hour RNAtagTest5 run, AZD4547 condition d50 was dosed at 200 nM. The original analysis reports both genes above the prespecified RNA screen thresholds: COL5A1 log2 fold change 1.120, adjusted p=6.41e-15; COL5A2 log2 fold change 1.140, adjusted p=4.73e-28. All three treatment replicates moved upward. Pool-adjusted estimates remained positive. These are one-line, one-run RNA observations, without verified target engagement, standardized viability, collagen protein, or matrix function (E128).

GSE246298 directly measures both genes in human iPSC-derived cardiac organoids that combine ventricular cardiomyocytes and epicardial cells. GEO labels three samples each as control, fibrosis plus DMSO, and fibrosis plus AZD4547. The source metadata describe wild-type cells and a one-week fibrotic induction with 5 μM AZD4547. The paper describes an organoid model and reports COL5A1 among genes substantially downregulated by AZD4547. It also reports reduced fibronectin and COL1A1 staining, lower MMP2 release, and reduced cardiac fibrosis in organoid or mouse models. These cardiac outcomes are not cEDS outcomes (S220; S221).

A reproducible descriptive summary of GEO's raw and DESeq2-normalized tables found mean log2(normalized count + 0.5) differences of -1.146 for COL5A1 and -0.977 for COL5A2 in fibrosis-plus-AZD4547 versus fibrosis-plus-DMSO samples. These correspond to approximately 0.45 and 0.51 ratios of geometric means. All three normalized sample values were lower in the treatment group for each gene. The analysis did not refit a statistical model or calculate p-values. The GEO sample annotation describes normalization using a separate DCM/control cohort; this provenance needs clarification before treating these normalized values as a new inferential analysis. Raw counts and published conclusions were checked separately. Sample independence and matching across the three labels are not established (E129).

## Interpretation and alternatives

The evidence supports a context-dependent transcript response hypothesis. It does not show that FGFR inhibition has opposite effects on functional collagen V, because neither study measured assembled or secreted collagen V, deposited collagen V, fibril architecture, or connective-tissue function.

The dermal signal could be specific to one cell line, dose, run, or cell state. The cardiac signal could reflect broad suppression of a fibrosis-associated matrix program, high-dose exposure, or mixed cell composition. The cardiac study's 5 μM exposure is far above the reported biochemical IC50 values. Off-target activity and pathway engagement therefore need direct assessment.

Alternative mechanisms remain plausible. A dermal increase in collagen transcripts may not increase assembled collagen V. Conversely, lowering matrix transcripts may be beneficial in a fibrotic heart yet harmful in collagen-V-deficient skin. Neither result transfers across tissues or genotypes without direct testing.

## Feasibility and next discriminator

Public data support a limited RNA-level comparison. They do not support candidate ranking or cEDS efficacy estimates. GSE167128's original DESeq2 analyses and pool-sensitivity analyses are already cached locally with fitted models, contrast results, and progress checkpoints. Single-replicate conditions are excluded before contrast extraction. The current R installation lacks DESeq2, so this assessment did not refit either dataset.

If genotype-confirmed COL5A1-haploinsufficient fibroblasts and qualified assays become available through issues #36–#38, a focused experiment could test vehicle against a target-engaged FGFR inhibition range. Predefine target engagement, viability, assembled and secreted collagen V, deposited collagen V, and one matrix-function endpoint. Include cell-state and broader matrix controls. Stop advancement if transcript changes do not yield reproducible functional improvement, if chain balance or assembly worsens, or if viability declines.

This test is blocked by the existing model and assay dependencies. No laboratory work, procurement, or patient-facing use occurred. AZD4547 must not be used by patients on the basis of these findings.

## Reproducibility and provenance

Run 'python3 scripts/analyze_gse246298_collagen_v.py'. The script retrieves GEO's series matrix, raw counts, and normalized counts when absent, writes checksums and a local manifest under the ignored data/geo/GSE246298/ directory, then writes the summarized JSON result. It uses only Python's standard library. The source tables are not committed; their hashes and source URLs are recorded in the JSON output. GEO's dataset page does not specify a data license in the inspected records, so the data are not redistributed here.

The analysis reports descriptive values only. It does not replace the GSE167128 prespecified DESeq2 model, screening thresholds, or multiplicity correction.
