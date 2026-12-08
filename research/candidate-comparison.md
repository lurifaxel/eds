# Candidate-level evidence comparison

Issue [#34](https://github.com/lurifaxel/eds/issues/34). Provisional evidence audit, 2026-12-02. Independent review pending. This is not a treatment recommendation.

## Scope and stopping rule

Compare identifiable interventions with primary evidence in relevant fibroblasts or models. Distinguish an assay reagent from a clinical product. Retain unfavorable or inconclusive results. Do not equate transcript abundance, a single chain signal, or wound closure with restored functional collagen V.

## Initial verified candidates

The [vascular EDS fibroblast study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11727028/) used a miR-29b-3p LNA inhibitor identified as YI04101843-DDA. It increased COL5A1 RNA and intracellular α1(V) signal relative to a negative-control inhibitor. Patient material was pooled, and the disease mechanism differs from COL5A1 haploinsufficiency. The assay did not establish assembled or secreted collagen V. Its broader effects and delivery remain unresolved. Zhang et al.'s full text adds mouse-cell reporter and endogenous `Col5a1` responses, but does not show human cEDS rescue, COL5A2, secreted collagen, or function ([full-text reassessment](issue-71-three-paper-reassessment.md)). This does not advance the inhibitor as a candidate.

[Remlarsen/MRG-201](https://pubmed.ncbi.nlm.nih.gov/30472058/) is a miR-29 mimic. It is not the inhibitor above. The published healthy-volunteer wound study reported reduced collagen expression and fibroplasia. It does not show benefit in cEDS.

The [mouse wound study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11389543/) examined cilengitide, an integrin inhibitor. Its conditional mouse model and wound endpoint do not demonstrate collagen V restoration. See the [appraisal](wound-intervention-appraisal.md) for dosing and reporting limitations. A [glioblastoma trial](https://pubmed.ncbi.nlm.nih.gov/25163906/) provides unrelated clinical research context, not evidence of cEDS efficacy or safety.

Further source review, development-status checks, and independent scientific review remain pending.

## PDGF-BB and becaplermin

A [human skin-equivalent study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8764085/) reported increased COL5A1, COL1A1, and COL3A1 RNA after recombinant human PDGF-BB in fibroblasts from two age-distinct donors. The results report greater collagen III and V staining in a skin equivalent. The discussion instead refers to collagen III and IV. Supplementary images were not inspected, so the collagen V staining remains unresolved. The reported three experiments are not three independent donors. The study did not use cEDS cells or establish native type V heterotrimer assembly or functional rescue.

Becaplermin is a recombinant human platelet-derived growth factor in the prescription product REGRANEX. The [US label](https://dailymed.nlm.nih.gov/dailymed/fda/fdaDrugXsl.cfm?setid=377b3021-13d7-96d5-e063-6394a90a8ca3&type=display) describes a specific diabetic neuropathic ulcer indication. The skin-equivalent experiment did not test that formulation. The label reports malignancies without establishing causation, and contraindicates application to known neoplasms. It does not establish cEDS benefit.

PDGF-BB is a plausible research comparator, not an intervention advanced for use. Its broad collagen response and proliferative signaling complicate selectivity and safety. First establish donor-resolved responses, functional type V assembly, viability, and broader matrix effects in qualified assays. Delivery to joints and other affected tissues remains unresolved.

A separate [BJ fibroblast SWATH-MS study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6553930/) directly quantified COL5A1 and COL5A2 protein signals in cell lysates. Its [PRIDE files](https://www.ebi.ac.uk/pride/archive/projects/PXD010747) include PDGF-BB-only and untreated conditions. In a post hoc descriptive reanalysis, three LC-MS runs were averaged within each biological culture. The PDGF-only to untreated group-mean ratios were 0.953 for COL5A1 and 0.834 for COL5A2. No inferential test was performed. The source is one non-EDS fibroblast line with three biological cultures per condition. It measured cell-associated protein, not secreted, assembled, deposited, or functional collagen V. This is negative context for assuming PDGF-BB increases collagen V protein. It does not settle the effect in cEDS cells.

Five authors of the PDGF-BB study reported Shiseido employment. The paper declared no competing interests under the journal definition. Independent replication in genotype-confirmed donors is needed.

## Comparison and disposition

| Intervention | Observed context and development | Disposition | Key uncertainty |
| --- | --- | --- | --- |
| miR-29b-3p LNA inhibitor YI04101843-DDA | Research reagent in pooled vascular EDS fibroblasts; transfected in vitro. | Retain only as a mechanistic comparator. | Broad miR-29 effects, donor independence, cEDS activity, tissue delivery, and functional type V remain untested. |
| Recombinant PDGF-BB | Normal fibroblasts and skin equivalent; becaplermin is a separately formulated prescription product for specified diabetic ulcers. | Retain as a conditional laboratory comparator, not a cEDS treatment candidate. | Independent cEDS response, assembly, broader matrix effects, and tissue delivery are untested. |
| Cilengitide | Experimental αvβ3/αvβ5 inhibitor; mouse wound study and unrelated phase III cancer trial. | Park for collagen restoration. Consider only under the separate compensation question. | Pre-wounding exposure and conditional knockout limit transfer. No type V restoration or cEDS safety was established. |
| Remlarsen | miR-29 mimic tested in healthy volunteer wounds. | Park for the intact-allele upregulation question. | Its direction opposes miR-29 inhibition; clinical relevance to cEDS is unestablished. |
| IL-33 siRNA | Experimental intracellular depletion in cytokine-activated pooled normal fibroblasts. | Park due to nonspecific activation and lack of relevant functional evidence. | The observed myofibroblast shift and higher collagen I/III complicate interpretation. |
| Itepekimab | Clinical anti-IL-33 antibody in other conditions. | Do not infer activity from the intracellular siRNA experiment. | Antibody neutralization of IL-33 signaling does not establish depletion of nuclear IL-33 or the same fibroblast response. |

The [CENTRIC trial](https://pubmed.ncbi.nlm.nih.gov/25163906/) reported no overall survival improvement with cilengitide in glioblastoma. That result does not determine its effect on cEDS wounds. The [itepekimab trial protocol](https://cdn.clinicaltrials.gov/large-docs/87/NCT04751487/Prot_002.pdf) describes an IL-33-binding antibody, not an intracellular siRNA. Current commercial development status and cEDS approvals were not established by this bounded review.

## Next discriminating experiment

Use the qualified donor-paired design in the [assay brief](assay-feasibility.md). Compare PDGF-BB and a broad miR-29 inhibitor only if suitable reagents and independent donor cells are available. Pair each treatment within donor with matched vehicle or negative-control oligonucleotide as appropriate. Confirm target engagement and measure allele-resolved RNA, assembled secreted collagen V, deposition, fibril features, viability, collagen I/III, and activation markers. Prespecify minimum effect, sensitivity, donor-level uncertainty, exposure, and toxicity criteria. Use an orthogonal perturbation where feasible to test causal specificity. No experiment was performed.

A lack of improved assembled collagen despite target engagement and sufficient assay sensitivity would challenge restoration. A matrix or viability deficit despite higher RNA would favor an adverse or nonspecific response. The assay and donor dependencies are tracked in [#36](https://github.com/lurifaxel/eds/issues/36). Qualified specialist review remains necessary.

## Independent review

The configured AI scientific reviewer checked the key sources and identified the collagen staining discrepancy. The revised pilot specifies matched controls and quantitative gates. Supplementary images and raw data remain unchecked. This is not a qualified specialist review.

## Direct protein data follow-up

The PXD010747 analysis is documented in [the proteomics note](pxd010747-proteomics.md). The configured AI reviewer checked the source and calculations; its requested normalization and replicate caveats are incorporated. Qualified human review remains pending.
