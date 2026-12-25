# Research portfolio

D097 directs the next cycle toward an accessible model and a measurable improvement in connective tissue function.
Review effort against these provisional targets. They express research priorities and carry no estimate of treatment success.

| Track | Effort | Next decision |
| --- | ---: | --- |
| T01 | 35% | Can the model support measurement of assembled collagen V and function? |
| T03 | 30% | Which functional claims can be tested independently of restoration assays? |
| T04 | 20% | What evidence would justify an intact-allele strategy? |
| T02 | 10% | Would a computational result change the next validation choice? |
| T05 | 5% | Does new evidence distinguish tissue protection from remodeling? |

Follow the [strategy](research/strategy.md) and live [GitHub queue](https://github.com/lurifaxel/eds/issues) for current work.
The track histories below retain earlier tasks and evidence.
See the [priority assessment](research/prioritization.md), [track registry](registries/tracks.csv) and [decision log](research/decisions.md).

## T01: Functional collagen V restoration

Population-scale constraint and truncating-carrier frequency in gnomAD support a largely penetrant COL5A1 haploinsufficiency mechanism ([#200](https://github.com/lurifaxel/eds/issues/200), [report](research/issue-200-col5a1-constraint-carriers.md), E329-E331). The dose premise under this track survived the test that could have falsified it. It remains a selection argument, not a dose-to-function anchor, and no functional endpoint changed.

Test whether benefit extends beyond producer cells ([#198](https://github.com/lurifaxel/eds/issues/198), H1) and identify longitudinal endpoints for established dysfunction ([#199](https://github.com/lurifaxel/eds/issues/199), H12). See [D122](research/decisions.md#d122-exploratory-portfolio-2026-12-23).

- **Objective and scope:** Increase correctly assembled, secreted, and deposited type V collagen in COL5A1 haploinsufficiency, including through productive maturation or preservation rather than transcription alone. Characterize fibrils and matrix function.
- **Evidence:** Human cEDS fibroblast work and mouse models support type V collagen's role in matrix organization. See E6 and E7 in [the evidence registry](registries/evidence.csv). E5 illustrates a relevant counterexample.
- **Hypothesis:** Increasing functional collagen V improves fibril organization. **Alternative:** More RNA or protein fails to assemble, deposit, or restore function.
- **Dependencies:** T02 may nominate perturbations; T04 may provide allele-specific strategies. T03 supplies downstream phenotypes.
- **Uncertainties:** Allelic response, chain stoichiometry, tissue specificity, assay sensitivity, and attainable expression remain unresolved.
- **Falsification:** In prespecified, adequately sensitive independent donor experiments, increased functional protein fails to improve the selected matrix endpoint versus matched controls.
- **Impact and feasibility:** Potentially addresses a primary defect. Assay design is feasible; validated donor cells, protein measurements, and expert laboratories are needed.
- **Next tasks:** Issue [#119](https://github.com/lurifaxel/eds/issues/119) produced a provisional image-measurement no-go for published composites after failing its threshold-robustness gate. Original-resolution calibrated TEM fields and expert contours would be needed to resume. The COL5A1 regulation survey and follow-ups #10, #32–#34 are complete. Task #42 merged in PR #46. Assessments #44, #45, and #123 are complete. Assay qualification remains blocked at [#36](https://github.com/lurifaxel/eds/issues/36). The 3D fibroblast-ring model offers a tensile-function precedent, but uses normal cells and does not measure collagen V (E222). See the [focused assessment](research/issue-160-ring-assay-assessment.md). Issue [#177](https://github.com/lurifaxel/eds/issues/177) verified no qualifying accessible fallback in its bounded search. Constitutive Col5a1+/− mouse models remain conditional on verified colony access. See the [model assessment](research/issue-177-model-fallback.md). Revisit restoration after #36 and donor/laboratory feasibility in [#38](https://github.com/lurifaxel/eds/issues/38). Adult reversibility is assessed in #47.

- **Age calibration:** Issue [#146](https://github.com/lurifaxel/eds/issues/146) found no material COL5A1/COL5A2 age effect in healthy GESTALT fibroblasts. The provisional threshold was 20% per 20 years. This does not change cEDS priorities or unblock #36/#38.

- **Endpoint review:** Issue [#179](https://github.com/lurifaxel/eds/issues/179) identifies fibroblast ring tensile strength as the leading conditional construct endpoint, with modulus secondary. Model access, donor repeatability, local capacity, and costs remain unverified. Independent critical review is complete. A fallback still requires evidence.

- **Sampling baseline:** Issue [#148](https://github.com/lurifaxel/eds/issues/148) found mixed donor-level papillary/reticular patterns in GSE109822, without selective collagen V support. The processed scale is not fully documented. GSE104318 was not contrasted because its three-patient design conflicts with repeated six-donor protocol text. See [the assessment](research/issue-148-dermal-subtype-assessment.md). No priority or assay status changed.

- **Next tasks:** The initial [COL5A1 regulation survey](https://github.com/lurifaxel/eds/issues/10) and follow-ups [#32](https://github.com/lurifaxel/eds/issues/32), [#33](https://github.com/lurifaxel/eds/issues/33), and [#34](https://github.com/lurifaxel/eds/issues/34) are complete. Issue [#42](https://github.com/lurifaxel/eds/issues/42) found no transferable restoration threshold. Laboratory feasibility [#5](https://github.com/lurifaxel/eds/issues/5) is complete; [#36](https://github.com/lurifaxel/eds/issues/36) and [#38](https://github.com/lurifaxel/eds/issues/38) remain blocked. Assess maturation and preservation in [#44](https://github.com/lurifaxel/eds/issues/44).
- **Decisions:** Advance after reproducible protein and matrix rescue with controls. Suspend for unavailable validated models. Discontinue a specific approach after replicated, adequately powered failure or unacceptable harm.

## T02: Computational drug repurposing

- **Objective and scope:** Evaluate whether perturbation data can nominate testable mechanisms for T01 or T03.
- **Evidence:** GSE117680 contains four cases; COL5A1 and COL5A2 are inferred in LINCS 2020. See E1 and E3.
- **Hypothesis:** Reproducible, context-matched perturbation signatures identify useful testable leads. **Alternative:** Cell context, inference, or confounding drives apparent matches.
- **Dependencies:** T01 defines protein endpoints; T03 supplies phenotypes; #1 establishes sample metadata.
- **Uncertainties:** Fibroblast coverage, variant-specific signatures, dose, controls, licensing, and independent validation remain open.
- **Falsification:** Prespecified benchmarking fails against appropriate null controls, or independent direct measurements fail to confirm prioritized effects.
- **Impact and feasibility:** Potentially accelerates candidate selection, but predictions alone cannot establish therapeutic activity. Initial metadata work needs modest computing resources.
- **Next tasks:** The direct perturbation analysis [#32](https://github.com/lurifaxel/eds/issues/32) and independent dataset cross-check [#41](https://github.com/lurifaxel/eds/issues/41) are complete. See the [cross-check report](research/mir29-dataset-crosscheck.md). Broad auditing in [#2](https://github.com/lurifaxel/eds/issues/2) is parked; disease-signature work in [#3](https://github.com/lurifaxel/eds/issues/3) remains blocked pending a defensible contrast.
- **Decisions:** Advance only with robust controls, reproducibility, and a plausible functional assay. Suspend if data or contrasts are inadequate. Discontinue a specific approach after replicated failure to outperform controls.

## T03: Downstream biological compensation

Assess family discordance ([#195](https://github.com/lurifaxel/eds/issues/195)), repeated-load damage ([#196](https://github.com/lurifaxel/eds/issues/196)) and preserved tissue function despite local deficiency ([#197](https://github.com/lurifaxel/eds/issues/197)) under H3. See [D122](research/decisions.md#d122-exploratory-portfolio-2026-12-23).

- **Objective and scope:** Test whether matrix architecture, cell state, or wound and tissue function can improve without correcting the causal variant or increasing endogenous functional collagen V.
- **Evidence:** The human volar-fibroblast/scaffold review in [#171](research/issue-171-volar-fibroblast-scaffold-comparison.md) supports cell-source and scaffold-associated remodeling signals in healthy skin (E239). It does not establish injury protection or cEDS benefit. Clinical scaffold allocation and endpoint-specific contrasts remain unclear. A conditional Col5a1 mouse wound study reported responses to distinct interventions (E4, E47). A related-group 2025 renal study found worse kidney injury after fibroblast-specific conditional Col5a1 loss and cilengitide-associated improvement in adenine-injury function and fibrosis (E162); this is a cross-organ extension, not independent replication or cEDS validation. Matrix-defective EDS fibroblast findings raise a survival concern (E46). The [matrix-supplementation review](research/matrix-compensation-assessment.md) found cell-level fibronectin reorganization, but no demonstrated functional rescue through collagen III or fibronectin supplementation (E57–E63). Independent AI review found no material errors. Qualified specialist review remains pending. The two-donor, non-cEDS FAK inhibitor RNA comparison (#145; E201) provides mechanistic context only and does not support a treatment lead. The GSE293186 ECEV audit (#158; E221) found descriptively lower COL5A1/2 RNA alongside other matrix transcripts in primary dermal fibroblasts, with uncertain replicate independence. The study also reported increased collagen I deposition, but did not model cEDS or measure collagen V protein.
- **Hypothesis:** Modulating downstream cell-matrix responses improves a relevant function. **Alternative:** Effects reflect wound context, cell composition, or nonspecific changes.
- **Dependencies:** T01 provides collagen and matrix endpoints; T02 can prioritize mechanisms; #1 and #3 clarify datasets and contrasts.
- **Uncertainties:** Model relevance, specificity, durability, adverse effects, cell survival, and tissue-dependent responses are unknown. The αvβ3 survival findings in matrix-defective EDS fibroblasts and cilengitide wound result use different contexts. Cilengitide also antagonizes αvβ5 (E46–E48).
- **Falsification:** Prespecified functional benefit fails replication in relevant controls and genotype-verified models, despite confirmed intervention exposure. For integrin blockade, assess cell survival and matrix outcomes alongside wound function.
- **Impact and feasibility:** Potentially addresses a clinically relevant downstream phenotype. Mouse evidence permits critical appraisal; human validation requires experimental partners.
- **Next tasks:** The completed [#163 mechanical pain appraisal](https://github.com/lurifaxel/eds/issues/163) supports pressure-evoked pain sensitivity as an optional exploratory measure alongside patient-reported pain, function, and separate tissue endpoints. cEDS-specific repeatability and intervention responsiveness remain unknown; revisit when qualified longitudinal cEDS QST data become available. Issue [#120](https://github.com/lurifaxel/eds/issues/120) finds that cell-free collagen I/V models support initial co-assembly effects, not repair of mature matrices. Its proposed timing comparison is blocked in [#122](https://github.com/lurifaxel/eds/issues/122) pending qualified laboratory and reagent review. Issue [#121](https://github.com/lurifaxel/eds/issues/121) found no currently supported cEDS skin-extensibility endpoint for longitudinal efficacy studies; POSAS remains exploratory for scar-specific studies. The integrin appraisal [#40](https://github.com/lurifaxel/eds/issues/40), mouse comparison [#6](https://github.com/lurifaxel/eds/issues/6), and matrix review [#43](https://github.com/lurifaxel/eds/issues/43) are documented. Collagen III and cellular fibronectin remain comparators, not treatment candidates. The focused GSE264169 mapping audit in [#1](https://github.com/lurifaxel/eds/issues/1) is complete; two raw-count sample identities and day-19 transfer fields remain unresolved and excluded. The cell-state assessment #45 parks global TGF-β modulation and merged in PR #50. Reconsider after qualified cells and assays from [#36](https://github.com/lurifaxel/eds/issues/36). FAK-focused follow-up from GSE167339 is parked unless genotype-defined cEDS functional data or a verified donor 3 hashtag crosswalk becomes available.
- **Decisions:** Advance with replicated, mechanistically interpretable functional rescue. Suspend when model transferability cannot be assessed. Discontinue an approach after reproducible lack of benefit or unacceptable harm.

## T04: Genetic and RNA medicine

Four of the five mapped COL5A1 3' UTR miR-29 sites are strongly conserved at base resolution ([#201](https://github.com/lurifaxel/eds/issues/201), E332-E333), while the common 3' UTR markers show no biobank-scale association with soft-tissue phenotypes ([#202](https://github.com/lurifaxel/eds/issues/202), E334). SpliceAI recovers the experimentally confirmed c.1774-95C>T pseudoexon exactly, so a gene-wide intronic scan is defensible ([#203](https://github.com/lurifaxel/eds/issues/203), E335). See [D123](research/decisions.md#d123-cloud-mirror-data-access-reopens-four-computational-routes-2026-12-25). None of these is a functional result and [#37](https://github.com/lurifaxel/eds/issues/37) remains blocked on patient material.

- **Objective and scope:** Explore allele-aware genetic or RNA strategies for functional COL5A1 restoration.
- **Evidence:** Null alleles and structural dominant-negative variants have distinct mechanisms. Existing cEDS evidence does not establish an effective genetic therapy. See E1 and [initial assessment](research/initial-assessment.md).
- **Hypothesis:** An allele-specific intervention can increase functional collagen. **Alternative:** Delivery, variant context, or altered protein quality prevents rescue.
- **Dependencies:** T01 defines functional assays; #1 establishes variant classifications. T02 and T03 may supply supportive context.
- **Uncertainties:** Allele specificity, durability, off-target effects, delivery, and tissue access are unresolved.
- **Falsification:** A candidate fails to improve functional collagen or matrix endpoints in validated models despite verified target engagement.
- **Impact and feasibility:** Potentially substantial but variant-specific; experimental development and delivery demand specialized resources.
- **Next tasks:** Compare [selective COL5A1 upregulation strategies](https://github.com/lurifaxel/eds/issues/7), the [elastin precedent](https://github.com/lurifaxel/eds/issues/33), and [intervention candidates](https://github.com/lurifaxel/eds/issues/34). These comparisons are complete. Assess endogenous COL5A1–miR-29 binding in [#39](https://github.com/lurifaxel/eds/issues/39); variant-specific validation [#37](https://github.com/lurifaxel/eds/issues/37) remains blocked. The 2026 proposed dyadic research classification is assessed in [#123](https://github.com/lurifaxel/eds/issues/123). Use T01 assay definitions.
- **Decisions:** Advance when a defined mechanism and feasible validation exist. Suspend while delivery or model access blocks assessment. Discontinue a candidate after replicated failure or unacceptable harm.

## T05: Epigenetic rejuvenation and regenerative medicine

- **Objective and scope:** Survey whether epigenetic or regenerative interventions can improve relevant matrix function without presuming reversal of inherited variants.
- **Evidence:** Fibroblast transfer improved wound outcomes in a conditional mouse model. This does not establish epigenetic rejuvenation or human efficacy. A 2026 uncontrolled hEDS secretome pilot reported self-rated symptom changes but did not test cEDS or matrix function [E106]. See the [critical appraisal](research/issue-124-secretome-appraisal.md) and E4.
- **Hypothesis:** A defined regenerative mechanism improves matrix function. **Alternative:** Effects arise from donor cells, transient wound changes, or unrelated culture conditions.
- **Dependencies:** T01 and T03 define functional endpoints and controls; T04 informs genetic constraints.
- **Uncertainties:** Mechanism, persistence, cell identity, tumorigenic risk, and relevance to COL5A1 haploinsufficiency are unresolved.
- **Falsification:** A candidate fails prespecified functional endpoints in relevant models despite verified target engagement and adequate controls.
- **Impact and feasibility:** Impact is speculative; direct cEDS evidence and practical assays are limited. Specialized studies carry substantial resource and safety requirements.
- **Next tasks:** The #171 human scaffold assessment is complete: no regenerative treatment advances, and the 2026 article’s full design details remain a source-access limitation. The bounded comparison in [#8](https://github.com/lurifaxel/eds/issues/8) found no cEDS-ready regenerative candidate. Donor-cell augmentation differs from endogenous regeneration. Partial reprogramming evidence is from non-cEDS aging models and has endpoint tradeoffs. The 2026 hEDS secretome pilot does not change T05 priority [#124](https://github.com/lurifaxel/eds/issues/124). Reassess through [adult reversibility #47](https://github.com/lurifaxel/eds/issues/47) and after cell and assay access in [#36](https://github.com/lurifaxel/eds/issues/36). Resume monitoring only after new cEDS-relevant evidence.
- **Decisions:** Advance only with a specific mechanism and relevant independent evidence. Suspend when evidence or safety evaluation is inadequate. Discontinue a candidate after replicated failure or unacceptable harm.
