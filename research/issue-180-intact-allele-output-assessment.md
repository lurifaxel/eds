# Issue #180: evidence needed to advance intact COL5A1 output

Assessment date: 2026-12-17. This is a bounded desk review, not a systematic review.

## Decision

No COL5A1 restoration strategy currently merits a comparative validation investment. Existing evidence does not link an intervention to allele-resolved productive RNA, native assembled collagen V, matrix deposition, and relevant function in genotype-confirmed cEDS fibroblasts.

The next decision-changing evidence would be one donor-resolved intervention dataset in confirmed COL5A1 haploinsufficiency. It must connect the intact allele's productive output to both collagen V chains, native assembly or matrix incorporation, and a prespecified functional endpoint. This dataset is not publicly available in the reviewed sources. Park strategy selection until model and assay access are resolved through #36 and #38.

This conclusion applies to haploinsufficiency. Do not extend it to dominant-negative COL5A1 or COL5A2 variants, where mutant-chain production and incorporation can change the risk-benefit direction.

## Why expression is not the discriminating endpoint

COL5A1 encodes the pro-α1(V) chain; COL5A2 encodes pro-α2(V). The broadly distributed type V form is α1(V)₂α2(V), which associates with type I collagen during heterotypic fibril formation. Other type V chain assemblies exist in selected tissues. A COL5A1 RNA increase alone cannot establish balanced chain production, secretion, assembly, matrix incorporation, fibril regulation, or function [S1; S2; S3; S475].

Primary human cEDS fibroblast work found reduced collagen utilization and fewer fibrils despite near-normal total collagen synthesis. The Col5a1 haploinsufficient mouse study likewise found reduced type V and abnormal fibril nucleation and growth [S1; S3]. These findings make matrix organization a relevant endpoint, but do not validate any intervention.

For a null allele, gene-wide transcriptional activation could affect both alleles or increase a residual abnormal transcript. Variant-specific splice correction applies only when a productive splice outcome is established. A response at RNA level must therefore be separated from functional chain output. The existing strategy review documents these constraints and negative collagen-exon-skipping evidence [S2; S4; S5; S6].

## Strategy comparison

| Strategy | Evidence that could support it | Competing explanation and decisive gap | Disposition |
| --- | --- | --- | --- |
| COL5A1 miR-29 site protection | Human COL5A1 reporter evidence is sequence-dependent. The transcript map identifies annotated site-bearing and no-site transcript references [S2; S7]. | Reporter activity does not establish endogenous fibroblast occupancy, usage of the site-bearing isoform, or intact-allele selectivity. Broad miR-29 inhibition is not equivalent to site protection. | Retain as a conditional hypothesis. #70's CLIP evidence can address occupancy only if probe, control, replicate, and position-resolved metadata qualify. It cannot establish protein rescue. |
| COL5A1 promoter activation | Could raise transcription where a productive allele remains [S2; S8]. | Activation may increase both alleles. More RNA may not produce proportionate secreted or assembled collagen. Fibroblast delivery and wider matrix effects remain unqualified. | Do not rank without allele-resolved output and downstream measurements. |
| Variant-specific splice correction | A defined splice defect could permit a variant-matched intervention [S2; S9]. | Applicability is restricted to that splice variant. Minigene findings do not establish endogenous patient-cell splicing or therapeutic correction. | Park until patient RNA confirms the target event and the corrected product is tested. |
| DNA or RNA editing | A sequence-specific correction or selective mutant-allele intervention is conceptually possible [S2; S10]. | Correcting a sequence is not equivalent to correct expression, assembly, matrix function, or safe delivery. Collagen VI editing is an adjacent precedent, not cEDS evidence. | No candidate-specific evidence supports prioritization. |

No rank is assigned. Reporter evidence, gene-level expression, or edit design alone would not meet the acceptance criterion.

## Public data and assay precedents

### PXD010747: cell-lysate protein

The maintained reanalysis of PXD010747 identifies COL5A1 and COL5A2 in BJ fibroblast lysates, with three biological cultures from one line. PDGF-BB-only group-mean relative peak-area ratios were 0.953 for COL5A1 and 0.834 for COL5A2 versus untreated. These descriptive ratios do not support increased lysate signal in that model. They are not inferential statistics, and the assay did not measure secretion, native assembly, matrix deposition, or function [S11; S12].

### PXD041678: secretome suppression precedent

Keufgens et al. treated normal human dermal fibroblasts with TANGO1/cTAGE5-interface peptides. The article reports three samples per group and lower secreted COL5A1 alongside multiple collagens and other ECM proteins after combined P2/P5 treatment. This is a useful negative-direction assay precedent: perturbing collagen export can change a broad secretome. It is not a cEDS model, restoration strategy, allele-specific result, or functional collagen V assay. The article does not establish a COL5A2 treatment effect or native heterotrimer assembly [S475; S476].

The official PXD041678 SDRF lists three control and three treated files. Its replicate annotation is attributed to an agentic annotator, not the authors, so donor identity and independence are not independently established by that file. No raw or processed proteomics files were downloaded for this assessment. The journal article is CC BY 4.0; the PRIDE project record did not show a dataset-specific reuse license. No dataset values are redistributed here.

### Other public datasets

GSE117680 is an expression study, not a perturbation-to-protein or function dataset. Its small, mutation-mixed case set cannot be treated as a haploinsufficiency-only intervention response. The #170 GTEx long-read audit found no verified cultured-fibroblast condition controls or complete sample-matched 3′ ends. Those resources do not resolve endogenous miR-29 site use or allele-specific intervention response [S13; S14].

LINCS/Connectivity Map profiles can generate hypotheses from perturbational expression. They cannot establish assembled collagen V or disease-relevant matrix function. CellGemma evaluation in GSE167128 had only three reused, non-cEDS conditions; longer outputs increased coverage but worsened predictive metrics. It does not justify another candidate screen without a defined validation decision [S15].

## Hypotheses, alternatives, and falsification

- **H1:** A strategy increases productive output from the intact COL5A1 allele and raises functional collagen V in a haploinsufficient system.
- **Alternative 1:** RNA rises from both alleles, or from a nonproductive transcript, without increased balanced chain output.
- **Alternative 2:** Secreted-chain signal rises, but native assembly or matrix incorporation does not.
- **Alternative 3:** Collagen V improves, but relevant matrix function does not, or broader ECM changes offset the benefit.
- **Alternative 4:** The observed effect reflects cell number, activation state, donor, or batch rather than intervention-specific rescue.

Falsify H1 at the earliest prespecified stage where target engagement and assay sensitivity are adequate. No rise in productive intact-allele RNA challenges the RNA mechanism. No increase in native assembled or matrix-incorporated collagen V challenges restoration beyond RNA. No functional improvement despite confirmed matrix output challenges the functional rescue claim. A functional change without collagen V evidence may still be reported as a functional observation, but it does not establish restoration or independence from restoration [S16].

Any future comparison should use donor as the biological unit, genotype and mechanism confirmation, matched vehicle and intervention controls, viability and cell-number checks, both collagen V chains, native assembly or validated matrix incorporation, and a mechanism-matched functional endpoint. Include broad ECM and remodeling measures to detect trade-offs. Do not count technical repeats as independent donors.

## Feasibility, impact, and next tasks

The potential impact is high if functional collagen V restoration is achieved. Current computational feasibility is low for candidate ranking because available public datasets do not link intervention, genotype, allele-specific output, assembly, and function. Experimental feasibility is presently blocked by unconfirmed cEDS donor/model access and assay qualification. These are decision constraints, not evidence that restoration is impossible.

1. Keep #36 and #38 blocked until documented model, controls, assay qualification, cost, and oversight requirements are met.
2. Resume #180 only when a donor-resolved, genotype-confirmed intervention dataset or authorized experimental access can test the RNA-to-assembly-to-function chain.
3. If #70 yields qualifying position-resolved CLIP data, update the miR-29 occupancy assessment. Do not create a binding-site task without usable authorized position-resolved data and selective enrichment.
4. Do not open a new strategy issue. Existing #5, #36, #38, #70, and #180 cover the relevant assay, access, binding, and strategy gates.

## Sources and provenance

- S1: Wenstrup et al., COL5A1 haploinsufficiency and reduced collagen utilization in cEDS fibroblasts, [PubMed](https://pubmed.ncbi.nlm.nih.gov/15095409/).
- S2: Repository synthesis, [allele-aware COL5A1 strategies](allele-aware-strategies.md).
- S3: Chanut-Delalande et al., type V collagen and fibrillogenesis, [JBC](https://doi.org/10.1074/jbc.M511528200).
- S4: [GSE117680 assessment](gse117680-assessment.md).
- S5: COL3A1 exon-skipping negative result, [primary report](https://pmc.ncbi.nlm.nih.gov/articles/PMC11354334/).
- S6: COL6A1 editing precedent, [primary report](https://pubmed.ncbi.nlm.nih.gov/35457228/).
- S7: [COL5A1 miR-29 transcript map](col5a1-mir29-transcript-map.md).
- S8: [COL5A1 regulation assessment](col5a1-regulation.md).
- S9: Variant-specific COL5A1 minigene report, [primary report](https://pmc.ncbi.nlm.nih.gov/articles/PMC13181039/).
- S10: Repository [candidate comparison](candidate-comparison.md).
- S11: Carne et al., PXD010747, [article](https://doi.org/10.1074/mcp.RA118.001140) and [PRIDE record](https://www.ebi.ac.uk/pride/archive/projects/PXD010747).
- S12: Repository [PXD010747 analysis](pxd010747-proteomics.md).
- S13: [GSE117680 report](gse117680-assessment.md).
- S14: [GTEx transcript-end audit #170](issue-170-gtex-transcript-ends.md).
- S15: [CellGemma evaluation](gse167128-cellgemma-modal-results.md).
- S16: D100, [functional endpoints and restoration status](decisions.md#d100-separate-functional-endpoint-claims-from-restoration-status).
- S475: Keufgens et al., TANGO1 inhibitors and collagen secretion, [Nature Communications](https://doi.org/10.1038/s41467-024-47004-1), PMID 38658535. Article license: CC BY 4.0.
- S476: Official [PRIDE PXD041678 record](https://www.ebi.ac.uk/pride/archive/projects/PXD041678) and [community SDRF](https://ftp.pride.ebi.ac.uk/pride/data/archive/2024/04/PXD041678/PXD041678_community_annotated.sdrf.tsv). Project-specific reuse license not identified; SDRF replicate annotation is not author-verified.

## Review status

Independent AI critical review found no material error that changes the decision. It requested describing PXD041678's n=3 per group as reported sample counts without implying independent donors; this correction is incorporated. The reviewer did not examine raw files or independently verify every inherited source summary. No experiment or outreach occurred, and no treatment recommendation follows. Qualified human review remains pending.
