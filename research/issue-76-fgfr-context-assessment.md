# Issue #76: FGFR inhibition shows context-dependent collagen V RNA

Status: bounded computational assessment complete; independent AI review complete. No compound advances.

## Decision

Do not treat AZD4547 as a collagen V restoration candidate. It was associated with higher COL5A1 and COL5A2 RNA in one non-EDS dermal fibroblast line.
It was associated with lower RNA for both genes in a wild-type cardiac organoid model of fibrosis. Neither study measured functional collagen V.

The opposing directions make cell and disease context a critical variable. The cardiac findings do not falsify a dermal effect, and the dermal RNA signal does not predict cEDS benefit. This is a useful mechanism discriminator, not evidence for treatment.

## Verified evidence

AZD4547 is a potent inhibitor of FGFR1, FGFR2, and FGFR3 in biochemical assays. Its reported enzyme IC50 values are 0.2, 2.5, and 1.8 nM, respectively.
It is less potent against FGFR4 and also inhibits KDR at higher concentrations (S219). GSE167128 did not measure target engagement.
The cardiac paper reports loss of elevated pFGFR1 staining after AZD4547 in fibrotic organoids.
That is pathway evidence in the same model, but target engagement was not measured in the exact sequenced samples (S220).

GSE167128 directly measures COL5A1 and COL5A2 in GM00942 dermal fibroblasts. In one 96-hour RNAtagTest5 run, AZD4547 condition d50 was dosed at 200 nM.
Both genes exceeded the prespecified RNA screen thresholds. COL5A1 log2 fold change was 1.120, adjusted p=6.41e-15.
COL5A2 log2 fold change was 1.140, adjusted p=4.73e-28. All three treatment replicates moved upward.
Pool-adjusted estimates remained positive. These are one-line, one-run RNA observations without verified target engagement, standardized viability, collagen protein, or matrix function (E128).

GSE246298 directly measures both genes in human iPSC-derived cardiac organoids.
These organoids combine ventricular cardiomyocytes and epicardial cells. GEO labels three samples each as control, fibrosis plus DMSO, and fibrosis plus AZD4547.
The source metadata describe wild-type cells and a one-week fibrotic induction with 5 μM AZD4547.
The paper reports COL5A1 among genes substantially downregulated by AZD4547.
It also reports reduced fibronectin and COL1A1 staining, lower MMP2 release, and reduced cardiac fibrosis in organoid or mouse models.
These cardiac outcomes are not cEDS outcomes (S220; S221).

A reproducible summary found mean log2(normalized count + 0.5) differences of -1.146 for COL5A1 and -0.977 for COL5A2.
These descriptive contrasts compare fibrosis-plus-AZD4547 with fibrosis-plus-DMSO samples. They equal about 0.45 and 0.51 geometric-mean ratios.
All three raw counts and all three normalized values were lower under AZD4547 for both genes.
An independent reviewer recalculated median-of-ratios size factors from the nine organoid samples and reproduced the submitted normalized values within rounding tolerance.
The GEO annotation instead says size factors came from 58 DCM and 12 control samples. This metadata conflict remains unresolved.
No statistical model was refit, and no new p-values were calculated. Sample independence and matching across labels are not established (E129).

## Interpretation and alternatives

The evidence supports a context-dependent transcript-response hypothesis. It does not show that FGFR inhibition has opposite effects on functional collagen V.
Neither study measured assembled or secreted collagen V, deposited collagen V, fibril architecture, or connective-tissue function.

The dermal signal could be specific to one cell line, dose, run, or cell state. The cardiac signal could reflect broad suppression of a fibrosis-associated matrix program, high-dose exposure, or mixed cell composition.
The cardiac study's 5 μM exposure is far above the reported biochemical IC50 values. Off-target activity needs direct assessment.
The cardiac paper also reports reduced pFGFR1 staining and a similar antifibrotic direction with another FGFR inhibitor, PD166866 (S220).

Alternative mechanisms remain plausible. A dermal increase in collagen transcripts may not increase assembled collagen V. Conversely, lowering matrix transcripts may be beneficial in a fibrotic heart yet harmful in collagen-V-deficient skin. Neither result transfers across tissues or genotypes without direct testing.

## Feasibility and next discriminator

Public data support a limited RNA-level comparison. They do not support candidate ranking or cEDS efficacy estimates.
GSE167128's original DESeq2 analyses and pool-sensitivity analyses are cached locally with fitted models, contrast results, and progress checkpoints.
Single-replicate conditions are excluded before contrast extraction. The current R installation lacks DESeq2, so this assessment did not refit either dataset.

If genotype-confirmed COL5A1-haploinsufficient fibroblasts and qualified assays become available through issues #36–#38, test vehicle against a prespecified dose range.
Use matched independent donors, target-engagement measures, and an orthogonal FGFR inhibitor or genetic suppression.
Predefine viability, collagen V chain balance, assembled secretion, matrix deposition, and one matrix-function endpoint.
Stop advancement if functional improvement does not replicate, if chain balance or assembly worsens, or if viability declines.
This tests both functional rescue and whether FGFR perturbation explains the response.

This experiment is blocked by existing model and assay dependencies. No laboratory work, procurement, or patient-facing use occurred.
Patients must not use AZD4547 on the basis of these findings.

## Independent review

The configured scientific reviewer found the no-advance decision justified and reproduced the normalized values from raw counts.
The reviewer requested pFGFR1 context, normalization-provenance qualification, and an orthogonal FGFR discriminator.
These corrections are incorporated above. The reviewer did not refit DESeq2 or establish sample matching or donor independence.

## Reproducibility and provenance

Run 'python3 scripts/analyze_gse246298_collagen_v.py'. The script retrieves GEO's series matrix, raw counts, and normalized counts when absent.
It also recomputes median-of-ratios size factors from genes positive in all nine organoid samples.
This reproduces the submitted target values within 1.9e-9 relative error. The GEO annotation still conflicts.
The script uses Python's standard library and writes checksums and a local manifest under the ignored data/geo/GSE246298/ directory.
The source tables are not committed; their hashes and URLs are recorded in the JSON output.
The inspected GEO records did not specify a data license, so source tables are not redistributed here.

The analysis reports descriptive values only. It does not replace the GSE167128 prespecified DESeq2 model, screening thresholds, or multiplicity correction.
