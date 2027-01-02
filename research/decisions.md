# Portfolio decision log

## D001: Initial allocation, 2026-12-02

- **Decision:** Prioritize T01, T02, and T03. Maintain exploratory monitoring of T04 and T05.
- **Reason:** The primary defect, available expression datasets, and mouse wound experiments support near-term, falsifiable questions. T04 and T05 have greater delivery, mechanism, or model uncertainty.
- **Evidence:** [Initial assessment](initial-assessment.md), [portfolio evidence](portfolio-evidence.md), and E1–E4. The human cohort is small and the mouse model is not human treatment evidence.
- **Scores:** See [prioritization](prioritization.md). T02's higher total reflects accessibility, not superior therapeutic potential.
- **Alternatives:** Equal active investment was deferred because resources and validation capacity are limited. T04 and T05 remain open to evidence-driven promotion.
- **Owner:** Research portfolio maintainers. **Independent scientific review:** Targeted AI review completed; qualified human specialist review remains pending. **Next review:** By 2027-03-02, or sooner after material evidence or resource changes.
- **Trigger for change:** New relevant primary evidence, validated models, safety concerns, or feasibility results may change allocation and scores.

## Decision entry template

- Date and decision:
- Evidence and contradictory evidence:
- Previous and revised scores, with rationale:
- Alternatives and dependencies:
- Owner, independent reviewer, and review outcome:
- Next review date or trigger:

## R001: Targeted independent critical review, 2026-12-02

- **Reviewer:** Separate AI research agent, independent of the authoring agent. It has no verified clinical or laboratory credentials.
- **Scope:** Checked selected mouse, human fibroblast, LINCS, siRNA, and reprogramming claims against linked primary sources. This was not a systematic review.
- **Findings:** Narrow the second siRNA result to matrix appearance. Identify collagen I and IV in the reprogramming study.
- **Disposition:** Both corrections are reflected in [portfolio evidence](portfolio-evidence.md). No treatment claim was adopted.
- **Conflicts:** No known financial conflicts; AI reviewer credentials and independence from shared model limitations cannot be established.
- **Outstanding:** Qualified human review remains required before validated efficacy claims or clinical work. Exploratory research can proceed.

## D002: Deprioritize unqualified GSE117680 signature matching, 2026-12-02

- **Decision:** Do not use this case-control contrast alone as a disease-specific drug-ranking signature. Continue exploratory metadata and alternative dataset work.
- **Evidence:** Original CEL headers show perfect case and scan-date confounding. See [the sample audit](geo-sample-curation.md). This does not prove a causal batch effect.
- **Scores:** Track scores remain provisional and unchanged. T02 retains priority because data suitability and alternative datasets have high information value.
- **Alternatives:** Modeling scan date as an independent covariate cannot identify both effects in this cohort. Independent contemporaneous samples may resolve the limitation.
- **Owner:** Research portfolio maintainers. **Review:** A separate AI reviewer reproduced the header and count checks. **Next review:** When independent samples or clarifying evidence become available.

## D003: Prioritize bounded regulatory investigations, 2026-12-02

- **Decision:** Prioritize direct miR-29 perturbation analysis and the elastin precedent. Promote selective COL5A1 strategies and laboratory feasibility; retain targeted compensation work. Park low-return historical audits and routine regenerative monitoring. Block disease-signature analysis until an identifiable contrast is available.
- **Evidence and uncertainty:** H6, E13–E16, D002, and the functional-assay assessment motivate this shift. The proposed perturbation dataset and elastin analogy require verification; neither establishes cEDS rescue. LINCS inference, limited controls and confounding constrain broad screening.
- **Alternatives and dependencies:** Continue broad LINCS or mouse metadata auditing only when a specific decision requires it. Assay feasibility does not depend on resolving unrelated historical mouse records.
- **Scores:** No new numerical scoring system. Existing track scores remain provisional; issue labels determine tactical execution. This is a task-level allocation decision, not a finding of efficacy.
- **Owner and review:** User-approved operational prioritization. Material scientific findings still require independent scientific review. Reassess after the P0 results or sooner if new evidence or resources materially change expected information gain.

## D004: Complete GSE45564 as exploratory, 2026-12-02

- **Decision:** Complete #32 with descriptive results and explicit inferential infeasibility. Prioritize #33 next under the existing P0 queue.
- **Evidence:** [GSE45564 assessment](gse45564-assessment.md) found higher collagen V transcript signals but mixed context-marker directions. Donor independence and pairing are unknown. The named inhibitor also affects other miR-29 family members.
- **Alternatives:** GSE42613 provides donor-resolved mimic perturbation, not a same-direction inhibitor replication. Independent donor-resolved inhibition and functional assays remain necessary.
- **Scores:** Track scores remain provisional and unchanged. This decision allocates tasks, not therapeutic efficacy.
- **Owner and review:** Research portfolio maintainers. The configured AI scientific reviewer checked sources and calculations and prompted two corrections. Specialist review remains pending.
- **Next review:** Reassess after #33 or when donor-level metadata or independent experimental results become available.

## D005: Gate collagen restoration on assay feasibility, 2026-12-02

- **Decision:** Complete #33 as a bounded assessment. Prioritize #5 among P1 tasks, followed by selective-strategy comparison in #7.
- **Evidence:** [The elastin appraisal](mir29-elastin-precedent.md) supports regulatory testing but not collagen V rescue. Broad miR-29 inhibition lacks demonstrated selectivity and has context-dependent adverse evidence.
- **Alternatives:** Continue candidate selection in #34 after identifying measurable assembly and matrix endpoints. A target-site blocker remains an untested hypothesis.
- **Scores:** Track scores remain provisional and unchanged. The decision reflects expected information gain, not therapeutic efficacy.
- **Owner and review:** Research portfolio maintainers. The configured AI scientific reviewer checked primary studies and identified a registry clarification. Specialist review remains pending.
- **Next review:** After the assay feasibility brief or material new donor or laboratory evidence.

## D006: Prioritize candidate-level comparison, 2026-12-02

- **Decision:** Complete the bounded #7 comparison and assess #34 next. Capture separately the laboratory-dependent validation of assay and splice leads.
- **Evidence:** [The strategy assessment](allele-aware-strategies.md) identifies a COL5A1 pseudoexon minigene lead. Endogenous patient RNA, intervention activity, and functional rescue remain untested.
- **Alternatives:** The first-ranked target-site blocker depends on unqualified reagents and assays. Promoter activation or splice correction may become preferable with suitable models and data.
- **Scores:** Track scores remain provisional and unchanged. Rankings reflect information gain, not established therapeutic benefit.
- **Review:** The configured AI scientific reviewer checked key source claims and requested clarifications. Qualified specialist review remains pending.
- **Next review:** Reassess after #34 or new donor, assay, or variant-specific evidence.

## D007: Park resource-dependent experimental follow-ups, 2026-12-02

- **Decision:** Complete the bounded #6 and #34 assessments. Track the next experimental steps in blocked issues #36, #37, and #38.
- **Evidence:** [Candidate](candidate-comparison.md) and [compensation](compensation-comparison.md) reviews do not establish functional collagen V rescue. Donor access, qualified assays, and specialist review remain unresolved.
- **Alternatives:** Historical audits and routine monitoring remain parked under their existing resumption triggers. Reopen them if a specific analysis or new evidence makes them valuable.
- **Scores:** Track scores remain provisional and unchanged. The queue is a resource and information-gain decision, not an efficacy ranking.
- **Review:** Configured AI scientific reviews checked both assessments. Human specialists have not approved experimental plans.
- **Next review:** When issue blockers or parked-task triggers change.

## D009: Do not advance COL5A1 readthrough as a candidate, 2026-12-02

- **Decision:** Complete a bounded T04 readthrough feasibility assessment. Do not rank or shortlist readthrough agents and do not open a compound-testing issue.
- **Evidence:** [The assessment](col5a1-readthrough-assessment.md) verifies COL5A1 nonsense mechanisms but found no direct COL5A1 readthrough experiment. A historical cohort identified one CGA-to-TGA variant. A ClinVar submitter asserts NMD for separate p.(Lys929Ter), but allele-specific decay is unverified.
- **Uncertainty:** Eligible-variant prevalence, transcript availability, codon-context response, amino-acid incorporation, secretion, assembly, and matrix function remain unknown. The literature search was bounded.
- **Alternatives and dependencies:** Revisit if genotype-confirmed nonsense-variant fibroblasts, variant-specific transcript data, or direct COL5A1 readthrough results become available. Existing issue #37 concerns splice correction and is not a duplicate.
- **Priority effect:** T04 remains exploratory. No track scores changed. The evidence does not justify adding a speculative task without a model and functional assay.
- **Review:** Independent AI review corrected NMD and falsification wording and required allele-specific product detection. No human or laboratory work was performed. Qualified specialist review remains pending.
- **Next review:** On availability of a suitable model or direct COL5A1 readthrough evidence.

## D008: Retain PDGF-BB only as a conditional comparator, 2026-12-02

- **Decision:** Do not advance PDGF-BB as a collagen V restoration candidate based on RNA or wound findings alone. Retain it only as a conditional laboratory comparator.
- **Evidence:** The [PXD010747 reanalysis](pxd010747-proteomics.md) found no higher mean normalized cell-lysate COL5A1 or COL5A2 peak-area fraction in PDGF-only samples versus untreated controls. The data came from one non-EDS fibroblast line and three biological cultures per condition. Published skin-equivalent RNA and staining evidence remains limited and internally inconsistent for collagen V.
- **Alternative interpretation:** The PXD result may be specific to the cell line, time point, assay, or cell-lysate compartment. It neither falsifies a cEDS response nor tests secreted or assembled collagen V.
- **Priority effect:** Track priorities and issue labels remain unchanged. The finding narrows the PDGF-BB claim and strengthens the need for direct protein and matrix endpoints in qualified cEDS cells.
- **Review:** The configured AI reviewer reproduced the data checksum and calculations. It requested explicit normalization and culture-level limitations, which are now documented. Qualified human specialist review remains pending.
- **Next review:** Reassess after donor-level cEDS protein data or an adequately controlled functional assay becomes available.

## D010: Treat GSE305928 as a mechanobiology context, 2026-12-02

- **Decision:** Complete the bounded GSE305928 reanalysis. Retain the dataset as non-cEDS context and do not rank LatA or infer functional type V collagen restoration.
- **Evidence:** [The assessment](gse305928-recovery-assessment.md) directly reanalyzed COL5A1 and COL5A2 counts. Within-label CPM ratios remained below DMSO across all three GEO labels, including `rec8h`. The 2026 paper reports partial global RNA recovery and type I collagen marker recovery, but not type V collagen.
- **Uncertainty:** GEO's `rec8h` label agrees in duration with the paper's eight-hour global RNA recovery, but sample-level correspondence is unverified. The `rec2h` label conflicts with GEO's generic protocol. Donor identity and biological pairing remain unresolved. CPM is vulnerable to compositional changes.
- **Alternatives and dependencies:** This may reflect incomplete recovery, label-specific cell differences, normalization, or true divergence between type I and type V regulation. A cEDS test depends on genotype-confirmed cells and qualified matrix assays in #36.
- **Priority effect:** T03 priority and track scores are unchanged. The result narrows the mechanobiology rationale and supports measuring cell state alongside direct collagen V endpoints.
- **Review:** Independent AI review verified the source, sample mapping, calculations, and interpretation. It prompted clarifications about sample labels, recovery timing, and donor pairing; all were incorporated. Raw FASTQs and figure sample provenance remain unverified. No laboratory work or compound ranking was performed. Qualified specialist review remains pending.
- **Next review:** Reassess after GEO metadata are clarified or a genotype-confirmed cEDS mechanobiology dataset becomes available.

## D011: Keep integrin blockade as a context-specific wound hypothesis, 2026-12-02

- **Decision:** Retain αv-integrin blockade as a preclinical wound hypothesis, not a cEDS treatment candidate or collagen V restoration strategy.
- **Evidence:** The [assessment](integrin-blockade-survival-assessment.md) compares αvβ3-dependent anoikis rescue in matrix-defective EDS fibroblasts (E46). It also covers cilengitide-associated closure in acute fibroblast-specific Col5a1 conditional knockout mice (E47) and αvβ3/αvβ5 pharmacology (E48).
- **Uncertainty:** The accessible primary abstract does not identify survival-study variants. The mouse result does not isolate αvβ3, assess fibroblast survival, or test a post-injury start. The results can coexist because models, targets, cell populations, timing, and outcomes differ.
- **Alternatives and dependencies:** Benefit could involve αvβ5 or non-fibroblast populations. Harm to matrix-defective fibroblast survival could coexist with improved acute wound closure. Advancement needs genotype-appropriate models, target engagement, survival, matrix, and wound-function endpoints.
- **Priority effect:** T03 allocation and portfolio scores are unchanged. Issue #40 is complete as a bounded literature appraisal. No experimental or clinical work was performed.
- **Review:** A separate AI reviewer confirmed the interpretation and corrected wording that could imply fibroblast depletion. No other material issues were identified. Qualified specialist review remains necessary before experimental protocol adoption or efficacy claims.
- **Next review:** After independent review or new direct target-specific evidence in cEDS-relevant models.

## D061: Keep αvβ3 as a comparator, not a therapeutic priority, 2026-12-09

- **Decision:** Treat BESHG 2025 P27 as an unresolved mismatch with preliminary nonconfirmation. Retain αvβ3 as a mechanistic and survival comparator; do not advance it as a therapeutic target or change T03 priority.
- **Evidence:** The [assessment](issue-157-beshg-integrin-reassessment.md) compares P27 with the 2004 receptor-organization study and 2008 anoikis study (E219–E220). P27 lacks donor counts, variant mapping, integrin readout definitions and uncertainty. The earlier cohorts and assays are not shown to be matched. The 2008 abstract does not identify survival-study genotypes.
- **Alternatives:** The poster may reveal genuine genotype or context heterogeneity; it may also reflect different assays or imprecision. Without donor-level methods and results, these cannot be distinguished.
- **Priority effect:** None. No candidate ranking or track score changed. The single most decision-relevant missing evidence is completed genotype-mapped, donor-level integrin quantification with uncertainty from the poster study.
- **Review:** Separate AI critical review found no material correction. Qualified laboratory review remains pending before assay adoption or efficacy claims.
- **Next review:** Reassess if the completed P27 donor-level results or an independent genotype-resolved COL5A1-haploinsufficiency replication becomes available.

## D012: Prioritize functional improvement across mechanisms, 2026-12-02

- **Decision:** User-approved clarification of the mission. Functional connective tissue improvement is the common objective; functional collagen V restoration is one important route, not a mandatory mechanism. Retain the five-track portfolio and existing safety and review requirements.
- **Evidence:** Existing compensation, regulation, mechanobiology and integrin appraisals identify distinct leads and limitations; no route has established disease-modifying efficacy in cEDS. The collagen III supplementation result, ADAMTS14-related processing observations and cell-state evidence motivate bounded alternatives.
- **Alternatives:** Continue P0 direct binding (#39) and independent perturbation checks (#41). Compare #42 with new P1 matrix compensation (#43), maturation/preservation (#44), and cell-state rescue (#45). Expand #8 into a finite P2 regeneration assessment. Do not duplicate completed #40 or bypass blocked #36–#38.
- **Scores:** No new numerical scores or quotas; initial track allocations remain historical provisional judgments. Prioritize dynamically by expected consequential information gain and resource cost.
- **Review:** User-approved strategic change, not new scientific evidence or an experimental protocol. Material scientific findings still require independent review; qualified specialist review and authorization remain necessary.
- **Next review:** After the P0 investigations or material evidence, diminishing returns or resource changes alter relative priorities.

## D015: Retain matrix supplementation as a comparator, 2026-12-02

- **Decision:** Complete the bounded #43 assessment after independent review. Do not advance collagen III or fibronectin supplementation as a treatment candidate.
- **Evidence:** The PubMed abstract reports collagen-associated fibronectin matrix modulation in EDS fibroblasts. Its detailed cEDS collagen-III versus EDA-positive-fibronectin contrast remains provisional pending authorized full-text access. No non-collagen-V matrix supplement has a reported tissue-function endpoint in the reviewed cEDS cell studies. Older fibronectin supplementation findings differ by cohort and endpoint. THBS1 expression changes do not establish that increasing THBS1 would normalize matrix crosslinking.
- **Uncertainty:** No cited non-collagen-V route demonstrates mechanical or durable tissue rescue in COL5A1 haploinsufficiency. Data coverage for the cEDS mouse transcriptome could not be verified in GEO.
- **Alternatives and dependencies:** Retain cellular fibronectin and collagen III as separate mechanistic comparators in a qualified donor-cell study after #36. Track matrix composition, EDA-positive fibronectin, viability, and adverse remodeling alongside a prespecified functional endpoint. Do not infer success from staining alone.
- **Priority effect:** T03 allocation and portfolio scores are unchanged. H3 remains exploratory; H10 records a specific, untested comparator hypothesis. No new issue is needed because #38 already covers extracellular matrix supplementation and remains blocked on #36.
- **Review:** A separate AI reviewer found no material errors. It requested clearer attribution of the collagen-V and collagen-III arms, explicit proliferation controls, and saved GEO query URLs. These changes are incorporated. No laboratory work, efficacy claim, or treatment recommendation was made. Qualified specialist review remains necessary before experimental protocol adoption.
- **Source-provenance update, 2026-12-05:** The PubMed abstract supports broad matrix-modulation claims, but the detailed cEDS collagen-III versus EDA-positive-fibronectin result was transcribed from a third-party PDF with unverified distribution authorization. Treat that contrast as provisional until publisher/library or confirmed author/institutional full-text access is established. This does not change the no-advance decision, which rests on the absence of a demonstrated functional endpoint.
- **Next review:** After independent review and when #36 provides qualified cells and assays, or new cEDS-relevant functional evidence changes the decision.

## D016: Retain collagen V processing as an assay question, 2026-12-02

- **Decision:** Complete the bounded #44 assessment. Retain processing as a baseline assay question; do not advance ADAMTS14, BMP1, furin, or protease inhibition as cEDS interventions.
- **Evidence:** The [assessment](collagen-maturation-preservation.md) and E64–E67 show multi-site, chain-dependent processing and a non-cEDS protein/function counterexample. PXD022179 permits a focused mouse-skin cleavage audit, not a cEDS treatment analysis.
- **Alternatives:** #45 remains an unblocked P1 task on distinct downstream compensation. #8 remains P2. #42 addresses collagen dosage, not protein processing. #36 remains the external assay and cell qualification dependency.
- **Priority effect:** Track scores and allocations remain unchanged. The issue selection reflects a direct processing dataset and mechanistic relevance. No therapeutic direction is established.
- **Review:** Independent critical review found no material error. It prompted separation of ADAMTS2-related dermatosparaxis EDS from cEDS. It clarified that L1/L4 compares wild type with double knockout. It also cautioned that degradome signals may be direct or indirect. These clarifications were incorporated. The parser now preserves sparse worksheet columns; a fresh run retained 29 collagen-V records. No laboratory work, drug ranking, or expert protocol review occurred.
- **Priority effect:** The decision and track scores are unchanged. Assessment #44 merged in PR #49.
- **Next review:** After PR review or when genotype-confirmed cEDS cells and a processing assay become available.
## D017: Park global TGF-β modulation, 2026-12-03

- **Decision:** Complete the bounded #45 assessment. Park global TGF-β activation or inhibition as a cEDS compensation strategy. Retain matrix-dependent activity as a measurement question.
- **Evidence:** Mouse skin and corneal studies show context-specific TGF-β measures with different directions (E9–E10). GSE152250 directly measures TGF-β1 responses in non-cEDS fibroblasts; COL5A1 and COL5A2 FPKM rise at later timepoints (E68).
- **Limitations:** Tissue, injury, sex, age, and cell composition differ between mouse studies. GSE152250 has no cEDS cells or functional matrix endpoints. Its replicate labels do not establish donor independence.
- **Dependencies:** #36 holds qualified cells and assay validation. Measure active and total latent TGF-β, collagen V assembly and deposition, cell state, viability, and a prespecified function before testing a specific direction.
- **Priority effect:** Track allocations and scores are unchanged. No new issue is needed because #36 covers cell and assay qualification. No treatment direction, laboratory work, or drug ranking is advanced. Assessment #45 merged in PR #50.
- **Review:** Independent review verified all 36 GEO sample mappings and 48 descriptive summaries. Corrections to the mechanical interpretation and CSV quoting were incorporated.

- **Next review:** When #36 gains suitable cells, qualified assays, and specialist input.

## D018: Keep regeneration exploratory pending cEDS-relevant functional evidence, 2026-12-03

- **Decision:** Complete the bounded #8 comparison without advancing donor-cell transfer or partial reprogramming as a cEDS treatment candidate. Retain ex vivo cell-state modulation as an exploratory hypothesis.
- **Evidence:** See [the assessment](regenerative-mechanisms-assessment.md). It compares conditional Col5a1 mouse transfer (E69), aged fibroblast reprogramming (E70, E73), mouse partial reprogramming (E71, E72), and a muscle-force counterexample (E74).
- **Uncertainty:** The donor-transfer paper conflicts on timing and shows granulation tissue after transfer. Other studies are not cEDS models. Scar reduction, RNA, aging markers, matrix staining, and migration do not establish durable connective-tissue function.
- **Alternatives and dependencies:** Do not create a compound shortlist or protocol task. Reassess after #36 obtains genotype-verified cells and qualified assays. Updated #48 with the exploratory capability check; #47 owns broader adult reversibility. Existing issues cover the actionable dependencies.
- **Priority effect:** T05 remains exploratory; track scores and allocation are unchanged. Issue #8 is complete as a bounded desk assessment and should close with the recorded null advancement decision.
- **Review:** Separate AI critical review verified the core interpretation and identified the transfer-timing conflict, scar-versus-closure tradeoff, and functional muscle counterexample. No laboratory work or clinical claim was made. Qualified specialist review remains pending.
- **Next review:** When #36 changes status or a genotype-confirmed regeneration result provides new evidence.

## D019: Separate adult maintenance from adult reversal, 2026-12-03

- **Decision:** Do not treat adult Col5a1 deletion or acute wound improvement as evidence that established cEDS tissue defects can be reversed.
- **Evidence:** Adult tendon studies report tissue- and endpoint-specific effects after collagen V reduction (E75–E77). A collagen IV mouse study improved one adult endpoint while other pathology persisted (E78). Postnatal OIM gene editing is not adult cEDS evidence (E79).
- **Uncertainty:** No reviewed study restored functional collagen V after an established cEDS-like adult tissue defect. This bounded search does not prove that no such study exists.
- **Priority effect:** No track scores changed. Keep #47 complete as a literature assessment; #36 remains blocked by validated cells and assays.
- **Alternative:** Adult matrix remodeling may still improve selected functions without restoring developmental architecture.
- **Review:** Independent AI review corrected wording for the inducible biallelic-deletion group and found no other material errors. Qualified specialist review remains needed before experimental interpretation.

## D013: Do not infer a collagen V restoration threshold from loss models, 2026-12-02

- **Decision:** Complete the bounded #42 review. Do not assign a therapeutic restoration percentage from current human fibroblast or animal tendon studies.
- **Evidence:** The [dose-function assessment](collagen-v-dose-function.md) compares human haploinsufficient fibroblast findings with constitutive and inducible mouse tendon models. Only one cited mouse study directly quantified collagen V protein, and it tested lifelong loss rather than restoration.
- **Uncertainty:** Mouse mechanics vary by tissue, sex, timing, and endpoint. RNA, genotype, secreted protein, matrix deposition, and function are not interchangeable. No dose-ranging restoration study was identified in genotype-confirmed cEDS models.
- **Alternatives and dependencies:** Retain the T01 restoration hypothesis. Set assay thresholds after measuring assay variance and directly relating assembled/deposited collagen V to prespecified matrix outcomes. Issues #36 and #38 capture model, assay, donor, and laboratory dependencies.
- **Priority effect:** T01 priority and track scores are unchanged. The result strengthens assay feasibility as a prerequisite; it does not rank a treatment. Issue #42 closed after PR #46 merged.
- **Review:** Independent review findings on cohort attribution and CSV field quoting were corrected. No restoration experiment or dose-response was identified. Human and qualified specialist review remain pending. No laboratory work was performed.
- **Next review:** Reassess when genotype-confirmed cells, validated protein assays, or direct restoration dose-response data become available.


## D020: Restore issue #39 to blocked after PMC Cloud audit, 2026-12-03

**Status:** Superseded by D021 after the preprint supplement lead was checked.

- **Decision:** Keep H8 conditional and block further computational targetome analysis until the missing fibroblast CLIP target list or sequencing data become available.
- **Evidence:** The official PMC Cloud listing exposed the publisher-supplied supplementary ZIP despite the publisher link returning HTTP 403. The ZIP contains a supporting-information DOCX and figure PDF, but no fibroblast CLIP target list, reads, gene-level enrichment table, or binding regions. The public bioRxiv `ABCvsNSA` workbook contains directly measured COL5A1/COL5A2 keratinocyte RNA-seq under inhibitor/control conditions, not CLIP membership. A Review Commons author response references nearly 170 CLIP targets not predicted by TargetScan or microT-CDS in “Suppl. File 1”; that table was not located in the workbook, and a separate public asset remains unverified. The article states CLIP NGS data are available upon request.
- **Uncertainty:** The figure S7 targetome enrichment summary does not identify the genes in the dermal fibroblast targetome. A target gene may not be inferred from its GO categories. This access audit does not establish absence of COL5A1/COL5A2 binding.
- **Priority effect:** No track score changes. Issue #39 returns to Blocked at P1 after one bounded public-access pass; reopen on authorized data release or response.
- **Alternatives and dependencies:** A prepared data-request draft identifies the missing fibroblast CLIP inputs and the referenced preprint target table. It has not been sent. Experimental follow-up remains dependent on #36.
- **Review:** Independent AI review verified the RNA-seq interpretation and corrected the workbook row count. It identified the preprint table location as a remaining lead. Targetome analysis was impossible. Specialist review remains pending.
- **Next review:** If the preprint “Suppl. File 1” is located or confirmed unavailable through public routes, or author data or a public targetome/read accession become available.


## D021: Complete the bounded miR-29 public-access audit, 2026-12-03

- **Decision:** Complete the public-access portion of #39 and close it after PR review. Keep H8 untested and conditional.
- **Evidence:** The official bioRxiv v1 supplement tab (S133) lists one item, “Suppl.File1,” linked to `media-1.xlsx`. That workbook contains 57,992 keratinocyte RNA-seq rows, not fibroblast CLIP membership. The final PMC supplement contains no CLIP target table. The author response says nearly 170 non-canonical targets were added to “Suppl. File 1.” The current listed workbook does not contain that table.
- **Uncertainty:** The reason for the mismatch is unknown. It could reflect file replacement or another repository copy. Missing public data do not establish absent COL5A1/COL5A2 binding.
- **Priority effect:** No track scores changed. Close #39 as a bounded access task, not as a negative binding result.
- **Dependencies:** The article makes CLIP NGS data available upon request. A data-request draft is documented but unsent. Laboratory follow-up remains dependent on #36.
- **Review:** Independent AI review verified workbook values and scope. Qualified specialist review remains pending. No laboratory work or author contact occurred.
- **Next review:** Reopen if the target table or CLIP data become publicly accessible, or an authorized author response provides them.

## D022: Integrate the independent miR-29 dataset cross-check, 2026-12-03

- **Decision:** Preserve the bounded #41 analysis in the main research record. Retain miR-29 regulation as an RNA-level hypothesis, without claiming functional rescue or ranking candidates.
- **Evidence:** Direct array measurements show lower collagen V transcripts after mimic and higher signals after knockdown in non-cEDS fibroblast contexts (E80–E81).
- **Uncertainty:** The datasets differ by tissue, reagent, platform, and sample unit. Neither tests cEDS cells, direct binding, assembled collagen V, or matrix function.
- **Priority effect:** No track score changes. H6 remains untested; H7 remains exploratory; H8 remains conditional. Issue #41 is complete.
- **Review:** Independent review reproduced mappings, sample units, and conclusions. It flagged reused-file timestamps. The acquisition script preserves prior retrieval times only when input hashes match.

## D023: Reject published composite TEM images for quantitative comparisons, 2026-12-05

- **Decision:** Complete the bounded #119 prototype as a technical feasibility no-go for group or treatment comparisons using published composite TEM figures.
- **Evidence:** Ten selected profiles matched provisional manual ellipses at the central threshold, but only six remained within 15% diameter range after small threshold shifts. See [the assessment](issue-119-tem-assessment.md).
- **Limitations:** The reference ellipses are not expert contours. Panels A and B depict different people, and panel B is not a clinical cEDS case. This is not biological validation.
- **Priority effect:** No track score changed. Keep #120 as the next unblocked issue by priority. Reconsider automated fibril measurements only with original-resolution calibrated fields and expert contours.
- **Review:** A separate AI reviewer found no material errors and confirmed the scoped no-go. Cutoff shifts do not test robustness to image rescaling, contrast changes, or acquisition differences. No laboratory work, outreach, or treatment inference occurred.

## D024: Separate collagen co-assembly from post-assembly repair, 2026-12-05

- **Decision:** Complete #120 as a bounded assessment. Do not interpret existing cell-free collagen I/V co-assembly results as repair of a mature matrix.
- **Evidence:** Purified-protein studies show collagen V-dependent assembly effects. A 2026 preprint also reports structural and indentation-modulus differences after co-assembly. See the [assessment](issue-120-cell-free-collagen-assessment.md).
- **Uncertainty:** Delayed collagen V addition has not been tested in the reviewed sources. Surface association during co-assembly does not establish late binding or mechanical benefit.
- **Priority effect:** No track score changed. Open blocked issue #122 for a narrowly defined early-versus-late timing test. It does not require patient cells.
- **Review:** A separate AI reviewer found no material scientific errors. Wording and the hydrogel-loading limitation were clarified. No laboratory work or resource commitment occurred.
- **Next review:** Reassess after genotype-verified functional evidence, accessible CLIP target data, or materially improved dataset availability.

## D023: Preserve the GSE149917 result as bounded RNA evidence, 2026-12-03

- **Decision:** Complete the targeted descriptive reanalysis and retain IL-33 as an exploratory T03 mechanism. Do not rank it as a treatment or alter track priorities.
- **Evidence:** GEO-processed GSE149917 arrays directly measure COL5A1 and COL5A2. Their group-mean differences are near zero under IFN-γ alone and positive under IFN-γ plus TGF-β (E82). Marker directions vary by context.
- **Uncertainty:** Three arrays per condition come from pooled normal fibroblasts. Processing metadata omit a stated log transform. Variability is high. The paper has an unresolved cytokine-exposure timing discrepancy between Results and Gene silencing Methods. This analysis does not reproduce the paper's separate qPCR or intracellular protein experiments.
- **Alternatives:** The descriptive context-specific differences may reflect sampling variation or broader fibroblast-state changes. More transcript is not evidence of assembled or functional collagen V.
- **Priority effect:** None. No candidate ranking, disease-model inference, or portfolio reprioritization.
- **Review:** Independent AI review reproduced all 11 differences and found no material errors. It noted that aligned replicate labels do not establish matched or blocked samples. Qualified specialist review remains required before experimental advancement.
- **Next review:** Reassess after review or after genotype-confirmed donor-level data include target engagement and functional matrix endpoints.

## D024: Keep public repurposing databases as context, not a candidate-ranking source, 2026-12-03

- **Decision:** Complete the bounded #63 audit without producing a drug shortlist or changing T02 priority.
- **Evidence:** Every Cure's public disease list contains generic cEDS and COL5A1/COL5A2-annotated records. Its enumerated public release products include disease/drug lists and a knowledge graph, but no inspectable MATRIX drug-disease prediction scores. Open Targets returns direct target associations for COL5A1 and COL5A2 under generic cEDS and no linked candidates in `drugAndClinicalCandidates` (E83).
- **Limitations:** The Every Cure KG has 77.17 million edges. Its viewer index was loading and exact disease filtering timed out, so graph membership remains unassessed. Open Targets scores summarize evidence heuristically and are not confidence, efficacy, or drug-repurposing scores. The cEDS disease term does not resolve COL5A1 haploinsufficiency from other mechanisms.
- **Priority effect:** No track score or issue priority changes. The evidence does not justify ranking compounds. Keep #1 and #2 parked unless a specific, inspectable score release or traceable graph relationship becomes available.
- **Alternatives and next actions:** Reopen after a public MATRIX score release, reliable exact filtering of KG edges, or a candidate relationship with traceable primary evidence. Require cEDS-relevant target engagement and functional matrix endpoints before experimental advancement.
- **Review:** Independent critical review found no material errors. It prompted clarification that the gene-attributed Every Cure labels are not flagged MONDO or Orphanet subtypes, and a more precise Open Targets source citation. The KG edge search remains incomplete. No drug shortlist or experiment was made. Qualified specialist review remains necessary before experimental or clinical interpretation.

## D025: Prioritize immediate, free symptom-support information, 2026-12-03

- **Decision:** Start P0 issue #65 as a cross-cutting supportive-care assessment. Use T03 as its closest portfolio label, without classifying symptom management as disease modification.
- **Rationale:** The request has immediate quality-of-life relevance. A bounded review can identify practical actions and accurate Swedish access and cost information at low resource cost.
- **Evidence:** 1177 provides publicly accessible EDS guidance, a care contact route, and short-term practical suggestions (E84). The clinical-trial base for rehabilitation is limited and concentrated in hEDS/HSD (E85). Fees vary by region (E89).
- **Priority effect:** This user-prioritized task is P0. No scientific track score changes. Existing blocked or parked issues remain unchanged.
- **Alternatives and limitations:** Do not create a drug or supplement shortlist. Avoid generic exercise or medication instructions. The user did not specify subtype, age, county, or current symptoms.
- **Review:** The guide is general information, not individualized clinical care. Independent AI review corrected source-ID mismatches and confirmed the revised citations. The reviewer identified one unsupported temperature warning, which was removed. Qualified clinical review remains necessary before patient-specific recommendations.

## D026: Expand issue #65 to include the full treatment landscape, 2026-12-03

- **Decision:** Reopen issue #65 as a P0 evidence review of available symptom treatments and supports, including prescribed, off-label, procedural, and experimental options.
- **Rationale:** The first guide focused on free self-management and did not answer the broader user question. Cost is relevant to access but should not restrict the evidence review.
- **Scope:** Cover major symptom domains, subtype differences, Swedish care access, treatment evidence, adverse effects, uncertainty, and clinical-trial availability. Separate EDS-specific evidence from extrapolated comorbidity care.
- **Priority effect:** Keep #65 at P0 and T03. No portfolio track scores change; this is a supportive-care review, not disease-modification evidence.
- **Limitations:** No diagnosis, personal treatment recommendations, prescribing, or clinical intervention. Experimental approaches are not recommendations for personal use.
- **Next actions:** Review primary clinical evidence and current Swedish care pathways. Build a symptom-by-treatment evidence matrix, verify trial status, and obtain independent critical review.

## D027: Complete independent review of the expanded symptom-treatment synthesis, 2026-12-03

- **Decision:** Complete the bounded evidence review in issue #65 after its PR merges. Keep the report provisional and request qualified Swedish clinical review before clinical translation.
- **Evidence:** The [expanded landscape](eds-symptom-treatment-landscape-sweden.md) separates cEDS, hEDS/HSD, and vEDS evidence; it includes prescription, off-label, procedural, and experimental options. Sources and claims are linked in registries.
- **Independent review:** No material treatment or access errors were found. Review identified wording that could imply vEDS prevention trials treated pain or function. That wording was corrected. Primary ARCADE results were added: 8/29 versus 15/28 composite events, HR 0.42 (95% CI 0.17–0.99), with 11 hypotension episodes and dose reduction in four participants.
- **Priority effect:** No track or issue priority changes. vEDS vascular-event prevention is distinct from cEDS/hEDS symptom care and does not demonstrate pain/function treatment.
- **Limitations:** The review is bounded and not a systematic guideline review. Evidence is subtype-skewed; many symptom treatments are extrapolated. No clinical advice or treatment was provided.
- **Next actions:** The bounded synthesis is complete. Seek qualified Swedish clinical review before adapting its access summary into local clinical guidance.

## D028: Complete the cross-track evidence synthesis without advancing candidates, 2026-12-03

- **Decision:** Complete the bounded synthesis in issue #67. Do not rank or advance a disease-modifying intervention from the reviewed evidence.
- **Evidence:** The [cross-track synthesis](cross-track-evidence-synthesis.md) separates direct cEDS evidence from adjacent human cells, animal models, and computational observations. It distinguishes restoration from compensation and records negative or conflicting findings.
- **Priority effect:** No track allocation scores change. T01 and T03 retain experimental relevance after shared model and assay gates. T02 remains data-gated. T04 remains variant-specific. T05 remains exploratory.
- **Information value:** Model provenance and functional assay qualification have the highest cross-track value. Existing #36–#38 track those blockers. Existing #39 and #48 track missing CLIP evidence and unverified cell access.
- **Review:** Independent AI review identified citation mismatches and requested context for conflicting miR-29 mouse findings. Citations and wording were corrected. The reviewer found no other material issue with the synthesis, model distinctions, or assay gates. Qualified human review remains required before experimental work or efficacy claims.
- **Limitations:** No new literature search, dataset analysis, source retrieval, outreach, or laboratory experiment was performed. The synthesis inherits limitations from its source assessments.
- **Next actions:** Integrate the report and close #67 as a bounded synthesis. Resume experimental planning only when cell access and assay qualification blockers change. No new issue was needed because existing issues track these dependencies.

## D029: Bound natural cis-regulatory evidence before proposing restoration targets, 2026-12-03

- **Decision:** Complete the targeted GTEx acquisition for issue #74. Keep COL5A2 fibroblast cis-eQTL evidence observational. Do not nominate a therapeutic intervention or claim COL5A1 cannot be regulated.
- **Evidence:** The public GTEx API returned 542, 576, and 565 significant COL5A2 fibroblast variant-gene rows in V8, V10, and V11. It returned no COL5A1 rows across selected fibroblast and skin tissues. GENCORD's source table reported one COL5A1 merged-exon association at 10% FDR, but no COL5A2 row in its reported exon-unit set. Its SuSiE file had no gene-level credible-set rows for either gene.
- **Alternatives:** Release overlap, linkage disequilibrium, cohort composition, population structure, and analysis differences may explain the release and resource differences. The observed associations may not change collagen V protein or function.
- **Priority effect:** No track score changes. Natural variation can inform cis-regulatory biology, but current evidence does not justify moving T01 or T04 priorities.
- **Limitations:** The GENCORD association lacks effect-allele coding and does not establish total-gene expression. Tissue selection was not formally preregistered. Remote indexed queries failed with seek errors and subsequent connection refusal; no regional result or null result is inferred. No colocalization, cEDS genotype, allele-specific rescue, or functional endpoint was assessed. GTEx V10 and V11 are not independent replication.
- **Review:** Independent AI review identified and corrected the exon-unit interpretation and source-license version. Qualified specialist review remains needed before experimental advancement.
- **Next actions:** Retry one GENCORD regional query per gene if remote access becomes available. Verify build, alleles, and LD before interpreting direction. Retain genotype-defined cell and functional assay requirements in issue #36.

## D030: Do not advance AZD4547 from opposing collagen V RNA directions, 2026-12-03

- **Decision:** Complete the bounded mechanism-first assessment in issue #76 without advancing AZD4547 as a cEDS treatment candidate.
- **Evidence:** In GSE167128, AZD4547 was associated with increased COL5A1 and COL5A2 RNA in one non-EDS dermal fibroblast run. In GSE246298, raw and normalized RNA were lower for both genes in fibrotic cardiac organoids treated with AZD4547. The cardiac paper reports COL5A1 downregulation and reduced pFGFR1 staining.
- **Interpretation:** Cell context, genotype, dose, exposure, and disease state differ. Neither dataset measured functional collagen V. Cardiac matrix reduction is not evidence of benefit in cEDS skin; fibroblast RNA elevation is not functional restoration.
- **Priority effect:** No track score or issue priority changes. Retain the FGFR response as an exploratory, falsifiable hypothesis pending issues #36–#38.
- **Limitations:** No DESeq2 refit was performed because DESeq2 is absent from the current R library. GEO's normalization annotation conflicts with the nine-sample size-factor recalculation. Sample matching and donor independence remain unknown. Qualified human review remains pending.
- **Review:** Independent review reproduced normalized target values and confirmed the no-advance decision. It requested pFGFR1 context and an orthogonal FGFR discriminator. Both are incorporated in the assessment.
- **Next actions:** Reconsider only when genotype-confirmed fibroblasts, target-engagement measures, an orthogonal FGFR perturbation, and qualified collagen V and matrix-function assays are available. No laboratory work or clinical advice occurred.

## D031: Complete local CellGemma feasibility without a cEDS benchmark, 2026-12-03

- **Decision:** Complete issue #79's local feasibility stage. Do not rank drugs from the Tahoe smoke or transfer its decoder to GSE167128.
- **Evidence:** The [local assessment](cellgemma-local-feasibility.md) records a pinned 4-bit MPS smoke, no collagen V residual tokens in its 50-token output, and no GSE167128 decoder [E130–E132].
- **Interpretation:** The two collagen values were mean-shift baselines, not Panobinostat effects. They are on the model-normalized log1p scale, not conventional log2 fold changes.
- **Priority effect:** No track score changes and no intervention advances. The GSE167128 assay is not matched to available CellGemma decoders.
- **Limitations:** Full 8,192-token inference was not attempted. Quantized accuracy is unbenchmarked. Compound exposure and split membership remain unverified in the inspected report and pinned repository [S224–S226].
- **Review:** Independent review caught the baseline-only interpretation and L1000 gene-coverage nuance. It also narrowed overlap claims to inspected sources. The report and machine-readable result were corrected; inference was not rerun.
- **Next actions:** Reopen benchmark work only with a matched decoder, held-out perturbations, verified training overlap, and adequate compute. Transcript prediction cannot establish functional collagen V or clinical efficacy.

## D032: Pause the research loop until a documented blocker changes, 2026-12-03

- **Decision:** Stop this research cycle after closing #79. No unblocked issue currently offers stronger information gain than its effort.
- **Evidence:** The [status handover](../STATUS.md#research-loop-handover) lists the open blocked and parked issues. The CellGemma assessment found no assay-matched decoder or verifiable GSE167128 compound split status.
- **Priority effect:** No track scores or issue priorities change. No new issue was created because remaining work repeats completed audits or depends on unavailable resources.
- **Resume triggers:** Human-access responses for #70 and #71; qualified cells, assays, resources, or specialist review for #36–#38; new cis-regulatory data for #74; or an identifiable dataset for #3.
- **Review:** No scientific claim changed in this queue reassessment. Existing blockers remain as recorded in GitHub.

## D033: Record the new Col5a1 haploinsufficient bone study without changing priorities, 2026-12-04

- **Decision:** Add the 2026 mouse bone study as a limited negative finding. Do not change T01–T05 priorities or create a treatment hypothesis from it.
- **Evidence:** The publisher abstract reports no detected differences across tested bone measures in Col5a1+/− and wild-type mice at 8 weeks and 6 months in both sexes, with minimal tibial bulk RNA-seq changes in 8-week-old males [E134].
- **Rationale:** The result challenges assumptions that Col5a1 haploinsufficiency necessarily causes a primary bone phenotype in mice. It does not challenge skin, tendon, or wound phenotypes and does not establish equivalence or human fracture risk.
- **Limitations:** Only the abstract and one-page supplement were accessed. Statistical precision, exact sample sizes, full methods, and RNA-seq data availability were not verified. No analysis or clinical inference was performed.
- **Priority effect:** None. No candidate advances and no issue was created because no public RNA-seq accession was identified in the sources checked and no treatment-relevant follow-up emerged.
- **Next action:** Reassess only if the RNA-seq becomes publicly available or genotype-confirmed human bone outcome data create a consequential research question.
- **Review:** Independent AI review confirmed the abstract-level claim and null interpretation. The reviewer did not inspect the supplement or full text; exact methods and data availability remain unverified. No laboratory work, purchase, or outreach occurred.

## D034: Evaluate a locked assay-specific CellGemma oracle representation, 2026-12-04

- **Decision:** Use the locked 55-condition intervention split, protein-coding Ensembl GRCh37 release 116 mappings, and existing DESeq2 primary-result caches for the #81 oracle reconstruction. Do not refit contrasts or expose held-out treatment outcomes to the global mean shift or target-depth estimate.
- **Method:** Scale per-well protein-coding counts to the median library depth from training treatment wells and qualified DMSO controls, then apply natural `log1p`. Estimate the global shift as the equal-weight mean training-condition response relative to same-run DMSO profiles. Use transcriptome-wide `padj < 0.05` cached DEGs as bulk-assay oracle tokens.
- **Rationale:** The official CellGemma report describes dataset-specific median-depth normalization, log1p transformation, and assay-specific decoders. It provides no GSE167128 depth target or bulk RNAtag decoder. This transparent adaptation preserves the locked holdout and uses the exact primary statistical results.
- **Uncertainty:** The original GSE annotation release is unreported. The CellGemma technical report describes rank-from-one and direction ±1; its published inference example uses zero-based ranks and direction 1/0. The assay decoder follows the executable inference example for compatibility and retains the discrepancy for sensitivity/review.
- **Results:** On 11 test conditions, ExpressionDecoder scored Pearson 0.2001 and RMSE 0.3277 versus mean shift 0.1972 and 0.3281. Paired bootstrap intervals were narrowly positive for both differences. Rank-to-effect and ridge scored Pearson 0.2955 and 0.2818, RMSE 0.3133 and 0.3146, and ECM/stress panel RMSE 0.3008 and 0.2956. ExpressionDecoder panel RMSE was 0.3833.
- **Decision:** Do not proceed to issue #82's end-to-end CellGemma benchmark. The decoder's tiny advantage over mean shift does not overcome the stronger, simpler baselines. This follows the issue's meaningful-improvement criterion and is a provisional no-advance decision pending independent review.
- **Limitations:** Oracle response rankings use measured outcomes. This evaluates decoder reconstruction only, not CellGemma's unknown-response predictions. The 11 test conditions come from one non-cEDS donor-derived line and runs represented in training. No treatment or cEDS inference follows.
- **Review:** Independent AI review reproduced the test Pearson and RMSE from saved predictions. It found no material split, leakage, singleton, or metric error. The analysis cache can be invalidated by editing its R script. Qualified human review remains pending.
- **Next actions:** Close #81 as a bounded feasibility result after recording the review. Keep #82 parked until an assay-matched prediction method beats simple baselines on a new locked test.

## D035: Add two fibroblast perturbation datasets without advancing a treatment, 2026-12-04

- **Decision:** Add GSE241261 and GSE253089 to the independent-data inventory. Do not change track scores or advance a treatment hypothesis.
- **Evidence:** Both GEO count resources directly include COL5A1 and COL5A2. GSE241261 is adult primary dermal fibroblast RNA-seq, but has three completely blank BPTES sample columns and no verified donor/lot diversity. GSE253089 has ten raw-count samples after EPHB2 esiRNA or control under TGF-β1, but donor mapping is unresolved [E138–E139].
- **Rationale:** These data improve fibroblast assay coverage, but neither establishes cEDS relevance or donor-independent validation. The EPHB2 study reports a migration and wound-closure tradeoff, which should constrain any future matrix-modulation hypothesis.
- **Limitations:** GSE241261 provides normalized counts, not raw counts suitable for DESeq2. The GSE253089 GEO titles say “KO,” but methods specify esiRNA. Model-training exposure remains unknown. No differential-expression test was run.
- **Review:** Independent AI review found no material scientific errors. It requested preservation of repeated GEO sample characteristics and one-to-one sample-title/count-column validation. Both checks are implemented and pass on the two accessions. Qualified expert review remains pending.
- **Next actions:** Resolve GSE253089 sample-to-donor mapping before donor-level analysis. Reconcile GSE241261's BPTES columns against SRA and the article before condition-level analysis.

## D036: Stop neural decoder tuning pending independent validation, 2026-12-04

- **Decision:** Preserve the bounded #87 ablation as exploratory. Do not continue hyperparameter tuning or advance the CellGemma benchmark without fresh, compatible held-out data.
- **Evidence:** All settings reduced response and panel RMSE against frozen comparators. All exceeded mean-shift Pearson, but only the lowest-penalty setting exceeded rank-to-effect Pearson. Each setting used three seeds on seven validation conditions from one non-cEDS donor-derived line.
- **Uncertainty:** Epoch count, batch size, and overprediction penalty changed in bundled settings. The results cannot attribute improvement to any one factor. Feature scaling was requested but not tested; further tuning on the reused validation set risks selection bias. COL5A1 has one validation oracle token; COL5A2 has none.
- **Methods:** The historical reference model and primary analysis remain unchanged. No test outcomes or DESeq2 contrasts were recalculated. The ablation is not a confirmatory or statistical-method replacement.
- **Priority effect:** No treatment candidate or track score changes. Defer more neural tuning until a fresh, compatible held-out dataset becomes available. The #83 datasets do not currently supply cEDS samples or donor-held-out confirmation.
- **Review:** Independent critical review confirmed the corrected Pearson comparison, explicit feature-scaling limitation, and checkpoint provenance. The reviewer verified hashes and train-validation isolation but could not rerun safe loading without the pinned packages. The primary environment passed four focused tests and a safe-load resume. Qualified human review remains necessary for validated scientific claims.
- **Next action:** Keep #87 blocked until a compatible fresh held-out dataset or genuinely untouched conditions become available. Independent review is complete and recorded on #87. The requested feature-scaling comparison remains untested; do not run it on the reused validation set or resume decoder tuning without new validation data.

## D037: Complete pricing-only Modal assessment without cloud execution, 2026-12-04

- **Decision:** Complete the bounded cost and platform review in issue #85. Do not run a Modal job or request payment setup. Offer a conditional 16-minute L4 smoke envelope at $0.24 nominal compute, with proposed $1 workspace usage and spend limits, for owner review. It is not cloud authorization.
- **Evidence:** The [assessment](modal-cost-assessment.md) records current public pricing, resource billing, startup/idle, GPU preemption, timeouts, budget and spend controls, region routing, local measurements, and transparent low/base/high sensitivities. It distinguishes decoder fitting from large-model inference.
- **Rationale:** Local decoder fitting took 4.079 seconds wall time and 2.586 CPU seconds. CellGemma lacks a defensible held-out benchmark. Therefore, a cheap projected run would not answer a sufficiently important scientific question.
- **Limitations:** No cloud runtime or GPU memory fit was measured. Sensitivity assumptions are not performance estimates. Exact second-Mac access and specifications, GSE167128 dataset-specific cloud rights, and exact pinned model compatibility remain unresolved. Prices and account entitlements may change.
- **Alternatives:** Continue local CPU work for the decoder. Resolve #84 and define scientifically valid holdout criteria before reconsidering CellGemma inference. Confirm data and model terms before any cloud upload.
- **Review:** Independent critical review is pending. No laboratory, clinical, cloud, or paid action occurred.
- **Next review:** After owner review, #84 resolution, or a valid held-out benchmark and data-rights assessment. Recheck prices and budget controls before any authorized pilot.

## D038: Reconcile GSE264169 groups without inferential treatment claims, 2026-12-04

- **Decision:** Preserve the cilengitide arm as a mapped preclinical comparator. Do not rank it as a collagen V restoration candidate or infer human cEDS benefit.
- **Evidence:** The [mapping audit](gse264169-mapping-audit.md) matches all 12 cilengitide count columns to GEO sample titles and reports directly measured day-14 `Col5a1` and `Col5a2` CPM summaries. Both CKO cilengitide group means are below CKO vehicle means [E140–E141].
- **Uncertainty:** Four animals per group; bulk wound tissue; no sex metadata; count-row CPM is descriptive; day-19 treatment fields and two raw-count sample identities remain unresolved. The model is acute adult biallelic conditional deletion, not human haploinsufficiency.
- **Methods:** No treatment contrast or statistical model was fit. No priority score or candidate status changed. A separate AI critical review found no material scientific or computational errors; qualified specialist review remains pending.
- **Next action:** Close the bounded public mapping audit in issue #1 with the two unresolved identities and day-19 fields retained as explicit exclusions.

## D039: Keep cilengitide transcript findings descriptive in the acute mouse model, 2026-12-04

- **Decision:** Preserve the single prespecified day-14 CKO cilengitide-versus-vehicle DESeq2 contrast. Do not advance cilengitide or change track priorities from this RNA result.
- **Evidence:** In the [analysis](gse264169-cilengitide-deseq2.md), `Col5a1` and `Col5a2` estimates were negative but neither had BH-adjusted `p < 0.05` [E142]. The multiple-testing set contains 19,392 annotated genes and one unannotated feature labeled `NA`.
- **Rationale:** The result quantifies uncertainty around lower descriptive CPM means. It cannot establish the absence of an RNA effect, a protein change, or a mechanism for wound closure.
- **Methods:** One three-group `~ group` model used four mice per group, raw integer counts, `rowSums(counts) > 1`, default independent filtering, and BH correction. Only one contrast was computed. The initial parser failure occurred before fitting and was fixed by preserving the literal `NA` gene symbol.
- **Limitations:** Bulk wound composition, unreported sex, small groups, and the acute biallelic mouse genotype constrain interpretation. The model and contrast are saved in an ignored cache with input, script, and software version hashes. No older GSE167128 fits were repeated.
- **Review:** Independent critical review found no material model, mapping, result-extraction, or interpretation error. It identified the unannotated `NA` feature, now documented in the report. Qualified specialist review remains necessary for translational interpretation.
- **Next action:** Issue #94 is closed after independent review. Reconsider only if better sample-level metadata, an independent replication, or a cell-composition-aware validation becomes available.

## D040: Do not infer GSE253089 donor units from accession numbering, 2026-12-04

- **Decision:** Preserve GSE253089 as a direct-measurement, non-cEDS fibroblast perturbation dataset. Do not fit an inferential expression contrast until the sample-to-donor or cell-line map is explicit.
- **Evidence:** GEO, NCBI BioSample, SRA, and ENA provide a one-to-one accession chain for ten libraries, but no donor or named cell-line fields. The article reports five RNA-seq samples per group. Related qPCR used matched NHDF lines, but those lines are not linked to the ten GEO accessions [E139; E143].
- **Alternative:** The `1`–`5` suffixes could refer to matched lines across conditions, but the public accessions do not establish this. Separate BioSample records do not prove independent biological donors.
- **Methods and limitations:** GEO/BioSample groups are labeled WT/KO, while the article identifies EPHB2 esiRNA and nontargeting esiRNA under TGF-β1. These labels do not indicate genomic knockout. Direct COL5A1/2 RNA counts remain available, but unverified biological units preclude donor-level inference. No differential-expression contrast was fit.
- **Priority effect:** No track score or candidate priority changed. The mapping audit remains a bounded T02/T03 P2 task and does not provide cEDS, drug, protein, matrix, or functional evidence.
- **Review:** Independent critical review found no material error. The reviewer confirmed that unique archive records do not establish donors or pairing and that deferring a new contrast is cautious, not evidence against the published effect. Wiley lists `art42858-sup-0015-Supinfo.doc` as Appendix S1. The #96 closure reports that the project owner reviewed the full appendix; its RNA-seq section reportedly confirms the TGF-β1-stimulated NHDF EPHB2-esiRNA/control comparison and GSE253089 but provides no library-to-donor/cell-line mapping, matched RNA-seq pairs, or donor term. Direct retrieval from this runtime returned HTTP 403; no local copy/checksum is retained. Qualified human review remains required for translational interpretation.
- **Next review:** Reassess only if an explicit public or authorized sample-to-line crosswalk becomes available.

## D041: Use public matrix proteomics for assay detectability only, 2026-12-04

- **Decision:** Treat PXD015057 and PXD026645 as technical references for type V collagen detectability and extraction planning. Do not use their group-level summaries to set cEDS thresholds or infer functional rescue.
- **Evidence:** PXD015057 reports unique-peptide identification metrics for both COL5A1 and COL5A2 in human dermal NaCl and GuHCl fractions. PXD026645 reports both proteins in human fibroblast-derived decellularized matrices with group-mean iBAQ molar percentages [E144–E145].
- **Rationale:** These processed summaries establish protein-level detection in relevant materials. They lack sample-level abundance, peptide sequences, and functional endpoints in the inspected tables. The groups are not cEDS.
- **Limitations:** The PXD015057 SDRF could not be retrieved. PXD026645 peptide-level search output is available in a 2.22 GB archive that was not downloaded. Reuse terms were not established from inspected metadata.
- **Review:** Independent AI critical review found no material error in the reported counts or values. It recommended grade C, flagged the selected-differences-table omission, and noted that independent experiments do not establish independent donors. Specialist review remains pending. No treatment ranking or track priority changed.
- **Next action:** Close the bounded dataset audit after independent review. Carry forward only detectability and extraction-method implications to assay qualification issue #36.

## D042: Classify the 2026 NNMT study as a separate-assay evaluation lead, 2026-12-04

- **Decision:** Preserve E-MTAB-15932 and E-MTAB-17206 as a high-value, non-cEDS dermal-fibroblast perturbation resource. Do not treat it as a compatible benchmark for existing #87 or #95 decoder results.
- **Evidence:** E-MTAB-15932 has four donor-matched siNNMT/siControl pairs under TGF-β. Both collagen genes are direct count features [E146]. The paper reports that NNMT knockdown attenuated TGFβ-induced COL5A1 RNA in four healthy donors [E148].
- **Rationale:** Direct target coverage, donor-matched perturbations, and primary dermal fibroblasts make this study useful for a separate, assay-calibrated target-level evaluation. Its RNA assays, perturbations, and disease context differ from GSE167128.
- **Alternative:** E-MTAB-9471 also measures both genes, but six scar-fibroblast samples lack donor identities and established pairing [E147]. The scPerturb index contains no human dermal-fibroblast dataset.
- **Limitations:** No expression model was fit for this audit. The paper reports COL5A1 attenuation after NNMT knockdown, but no inspected COL5A2 response. Archive metadata list seven inhibitor/control source pairs; the paper reports six donors, leaving one SSc source unresolved. No cEDS, collagen V protein, or matrix-function result is established.
- **Priority effect:** No track score changed. Independent review identified the omitted COL5A1 result and donor discrepancy; both are documented. Follow-up review found no remaining material issue. Consider a separate bounded response analysis only after sample provenance is reconciled.
- **Next review:** Reassess after inhibitor sample provenance is clarified or the bounded follow-up closes without clarification.

## D043: Treat Zhang's Figshare files as supplementary context, 2026-12-04

- **Decision:** Add the version 1 Figshare supplement to the evidence record. Do not treat it as raw data or human cEDS evidence [E149].
- **Evidence:** The deposited legends name NIH/3T3 and MC3T3-E1 reporter cells. The table lists mouse Col5a1 primers. The figure legends report n=3 but do not define its biological unit.
- **Rationale:** The deposit clarifies reporter context and primer sourcing. It does not provide raw replicate measurements, cEDS patient-cell results, collagen V assembly, or matrix function.
- **Priority effect:** No track score or intervention priority changed. The miR-29b lead remains conditional. Issue #70's fibroblast CLIP target list remains unavailable without the pending authorized response.
- **Review:** Independent critical review verified the repository linkage, file contents, species, and stated search limits. No material errors were found.
- **Next action:** Close #99. Update #71 with the supplement and retain its remaining access needs.

## D044: Preserve the paired NNMT result as a countervailing RNA signal, 2026-12-04

- **Decision:** Record the donor-paired decrease in both collagen V transcripts after NNMT knockdown as provisional evidence. Do not rank NNMT as a collagen-restoration intervention from this analysis [E150].
- **Evidence:** DESeq2 estimated log2 fold changes of -1.406 for COL5A1 and -0.338 for COL5A2 in four TGF-β-treated healthy dermal fibroblast donors. All donor-level normalized-count ratios were below one.
- **Rationale:** Direct gene-level effects in a donor-blocked model address the observed TGF-β/siNNMT condition and add COL5A2. This contrast does not estimate the TGF-β-by-siRNA interaction. The direction challenges a collagen-restoration rationale, while remaining compatible with other NNMT effects on fibrosis.
- **Limitations:** One small non-cEDS RNA-seq study cannot establish protein secretion, heterotrimer assembly, matrix deposition, tissue function, or benefit in cEDS. The independent NNMT inhibitor cohort remains excluded because its donor mapping is unresolved.
- **Review and priority:** Independent critical review found no material scientific or statistical errors. It recommended clarifying that the QC count sum includes only filtered features; this was corrected. No track score or intervention priority changed.
- **Next action:** Close issue #100. Do not infer functional rescue or disease modification.

## D045: Distinguish the NNMT TGF-beta interaction from baseline knockdown effects, 2026-12-04

- **Decision:** Record a provisional negative TGF-beta-by-siRNA interaction for both collagen V transcripts. Do not treat it as functional collagen rescue or cEDS efficacy [E151].
- **Evidence:** In the four-donor factorial model, interaction log2 fold changes were -0.747 for COL5A1 and -1.234 for COL5A2. All eight donor-level interaction ratios were negative.
- **Rationale:** The interaction distinguishes TGF-beta-specific response from baseline knockdown effects. It clarifies the #100 TGF-only result without repeating that contrast.
- **Limitations:** This is a small non-cEDS RNA-seq study. It measures neither collagen V protein nor matrix function. NNMT inhibition remains untested in this analysis.
- **Review and priority:** Independent critical review found no material error. It asked us to clarify that the SDRF “No treatment” label means no TGF-β stimulus; this clarification is incorporated. No candidate score or track priority changed.
- **Next action:** Close issue #101. Do not infer functional rescue or disease modification.

## D046: Preserve the NNMT inhibitor RNA decrease as a countervailing signal, 2026-12-04

- **Decision:** Record lower COL5A1 and COL5A2 RNA after NCGC00685960 in four healthy-labeled dermal fibroblast pairs. Do not rank it as a collagen-restoration intervention [E152].
- **Evidence:** One donor-blocked contrast estimated log2 fold changes of -0.212 for COL5A1 and -0.120 for COL5A2. All four donor-level normalized-count ratios were negative for both genes.
- **Rationale:** Pharmacologic evidence is directionally concordant with the prior siRNA results, but this cohort is unstimulated and uses a different assay. Neither gene passed genome-wide correction. COL5A2 was borderline after correction across the two targets.
- **Limitations:** Four healthy-labeled donors from one non-cEDS study; public disease fields are blank. The data are RNA-only and do not establish target engagement, protein, matrix function, or patient benefit. The unresolved SSc count discrepancy does not affect the selected healthy subset.
- **Review and priority:** Independent AI critical review found no material error. Qualified human specialist review remains pending. No score or priority changed.
- **Next action:** Close issue #102. Do not infer functional rescue or disease modification.

## D047: Do not fit DESeq2 to incomplete RSEM gene estimates, 2026-12-04

- **Decision:** Preserve GSE317322 as a directly measured but currently non-inferential resource. Do not fit the planned DESeq2 contrast from the merged gene matrix [E153].
- **Evidence:** GEO labels the matrix as RSEM STAR gene quantification. It contains fractional estimates and no sample-specific transcript estimates or effective lengths. The inspected Bioconductor guidance recommends tximport for RSEM-derived gene-level inference.
- **Rationale:** Rounding estimates or reconstructing length offsets would alter the prespecified method or require unsupported assumptions. The alternative requires processing about 55 GB of raw reads for three samples per group from one cell line.
- **Limitations:** No effect direction or null result was estimated. This no-go is not evidence that II559 has no COL5A1 or COL5A2 response.
- **Review and priority:** Independent critical review confirmed the sample mapping and RSEM limitation; it found no material error. No track score or intervention priority changed. No human-access request was made.
- **Next action:** Close issue #103 as a documented data-feasibility result. Reassess only if compatible transcript-level quantification becomes available or the resource becomes decision-critical.


## D048: Measure a bounded Metal 2-bit CellGemma path, 2026-12-05

- **Decision:** Continue the open P1 hardware task #84 with one prespecified 2-bit Metal MPS feasibility run on the 24 GB M5. Do not attempt full BF16 or 8-bit on this machine under the current 14 GiB MPS budget.
- **Evidence:** Existing M5 4-bit CellGemma generation reached 13.62 GB post-generation MPS allocation and system free memory fell to 22% during loading. Official Transformers documentation exposes a Metal affine 2-bit path on Apple Silicon; official CellGemma docs caution that 4-bit accuracy has not been formally benchmarked.
- **Rationale:** A bounded low-bit check can resolve whether a documented path is practically compatible and may reduce pressure. It does not answer model accuracy. The test stops at 14 GiB MPS, 20% system-free memory, or 180 seconds. The first low-bit attempt loaded the model but failed on first forward because Transformers 5.25.1 requested Metal kernel v1, which has no Torch 2.15 build; kernel v2 did have one. Memory free reached 21% and swap reached 6374 MiB (about 6.23 GiB), then recovered after exit. No token output or quality result was obtained.
- **Alternatives and dependencies:** Deferring #84 and pursuing #74 regulatory variation has higher direct biological relevance but does not use the newly verified RAM capacity. The 2-bit result must not alter candidate ranking or track scores. #74 remains in the queue.
- **Review:** No scientific hypothesis or treatment conclusion is being advanced. Independent review will be proportional to any material result; no qualified human review is implied.
- **Next review:** After a Transformers or Metal-kernel release provides a compatible Torch 2.15 path, or after an independently verified local runtime is prespecified.


## D049: Pursue a bounded MLX-LM compatibility check for CellGemma, 2026-12-05

- **Decision:** After the Transformers Metal kernel-version mismatch, pursue a bounded MLX-LM loader/tokenizer compatibility check before considering conversion or generation.
- **Evidence:** Current upstream MLX-LM contains a `gemma4_text` implementation with per-layer input and shared-KV handling that aligns with the pinned CellGemma config and weight names. The local snapshot contains the standard `tokenizer.json`; the current quickstart uses explicit Gemma turn tokens.
- **Rationale:** This is a credible local alternative that could help assess the 24 GB machine's bounded inference capacity. A source-level architecture match does not establish exact weight loading, tokenizer equivalence, output compatibility, memory fit, or useful runtime.
- **Limitations at decision time:** MLX had not yet been installed or run. Subsequent execution is recorded in D050; the prior Metal attempt reached 21% system-free memory and about 6.23 GiB swap.
- **Next action:** Completed the pinned tokenizer/load/one-step check. Exact prompt IDs matched, but a decoder step crossed the 25% free-memory stop with both default and 512-token prefill chunks. Do not retry under the same 24 GB resource conditions; reassess only if hardware, memory availability, or a separately justified lower-memory checkpoint path changes.


## D050: Stop the MLX CellGemma one-step path at the memory floor, 2026-12-05

- **Decision:** Preserve the MLX-LM check as a bounded resource no-go under the current 24 GB M5 conditions. Do not retry with smaller prefill chunks or lower the 25% free-memory threshold.
- **Evidence:** MLX-LM loaded the local checkpoint; the MLX and frozen Hugging Face tokenizers matched all 4,128 prompt IDs and inspected special-token IDs. One-step prefill reached 19% free at the default 2,048-token chunk and 21% with a 512-token chunk. Processes exited; free memory recovered to 85%.
- **Rationale:** The threshold stop occurred before a generated token. The check did not establish decoder-output compatibility or prediction utility; repeated lower-chunk attempts did not remain within the agreed memory margin.
- **Limitations:** No token was produced; no throughput, validity, accuracy, or biological inference is available. Model load plus prompt prefill may be responsible; the samples do not isolate the precise allocation source.
- **Next action:** Keep measured 4-bit MPS as the only completed M5 inference configuration. Reassess MLX only if a validated lower-memory load/quantized checkpoint path or materially more available unified memory can be evaluated without violating the same safety margin.


## D051: Retain the M5 4-bit/BF16 50-token path as the bounded local recommendation, 2026-12-05

- **Decision:** For local CellGemma execution on the 24 GB M5, retain the pinned explicit-MPS, 4-bit/BF16, 50-token configuration with active memory/swap and wall-time stops. Close #84 as a bounded hardware/runtime assessment; do not infer task accuracy.
- **Evidence:** The original M5 quickstart completed in 22.22 s. Two repeats completed in 14.25 and 15.14 s with identical response text and 25 valid signed Tahoe genes. The corrected repeat captured a 25% minimum system-free-memory sample, 9.80 GB post-load MPS allocation, 13.62 GB post-generation MPS allocation, and 8.19 GB peak process RSS. The original run reached 22% free memory. Metal 2-bit failed on a kernel-version mismatch; MLX one-step prefill crossed the 25% stop even with 512-token chunking.
- **Rationale:** The 4-bit path is the only completed full M5 inference configuration within issue #84's original 20%/14 GiB/180 s limits. Shorter repeated runtimes are observations from uncontrolled conditions, not evidence that cache warmth or a software change caused the difference.
- **Limitations:** The example has no independent accuracy benchmark; the output did not include gene-specific COL5A1/COL5A2 residual tokens. Full BF16, released compatible Metal alternatives, controlled warm-start timing, and separate prefill throughput remain unmeasured. No treatment or cEDS conclusion follows.
- **Review:** Runtime-only conclusion; no independent scientific review was required. The bounded result is not specialist-validated and supports no efficacy claim.
- **Next action:** Close #84. Reassess local quantization only if Transformers ships a Torch-compatible Metal kernel or a demonstrably lower-memory MLX checkpoint path becomes available. Do not retry under current MLX memory conditions.


## D052: Treat GTEx V10 COL5A2 fine-mapping as a broad population cis signal, 2026-12-05

- **Decision:** Complete the bounded GTEx V10 SuSiE extraction for COL5A2 cultured fibroblasts. Retain the 44-variant credible set as observational evidence; do not nominate one causal variant, advance an intervention, or change T01/T04 priority.
- **Evidence:** The official V10 archive contains one reported 44-variant set for ENSG00000204262.14. Its maximum PIP is 0.230783, tied by rs72912286 and rs7564429; the prior V8 fibroblast lead rs62182421 also appears at PIP 0.004975. All three are exact GRCh38 REF/ALT overlaps with the existing GTEx/GENCORD lead comparison. The API returned no records for the exact gene/release/tissue filters although the archive contains the set.
- **Alternatives:** The signal may reflect a linked haplotype or unresolved multiple-variant structure. GTEx V10/V11 share WGS data; GENCORD's COL5A2 gene-level p_beta is not significant at 0.05. The API/archive disagreement may be endpoint coverage or query behavior and remains unexplained.
- **Priority effect:** No track score changes; the result adds resolution to natural cis-regulatory evidence but does not support allele-selective cEDS restoration or functional collagen V improvement.
- **Limitations:** Non-EDS population fibroblasts; no cEDS GWAS/QTL colocalization, causal validation, genotype-defined cells, allele-specific effect, protein assembly, matrix function, or treatment outcome. The maximum PIP is not high enough to select one variant. Independent AI review found no material extraction/crosswalk issue; specialist review remains pending.
- **Next actions:** No further GTEx/GENCORD mining without a new decision-relevant question. Preserve the archive/API discrepancy. Reassess if compatible cEDS genetics, independent fibroblast fine-mapping, or functional validation data become available.
## D053: Inspect only PXD026645's CC0 search-output archive, 2026-12-05

- **Decision:** Reopen issue #97 for one bounded extraction of the processed `txt.zip` SEARCH archive. Do not download the archive's raw `.raw` spectra or re-run proteomic searches.
- **Evidence:** The official PRIDE Archive V2 API now explicitly lists the project license as CC0 and identifies `txt.zip` as 2,223,391,428 bytes with a SHA-1 checksum. The file is search-engine output, not raw spectra. Earlier issue #97 work stopped because terms were not established and explicitly excluded bulk raw-file downloads.
- **Rationale:** Processed protein/peptide tables may resolve whether chain-specific sequences and sample-level abundance/replicate structure are present. This could improve technical detectability and extraction planning for #36, but cannot resolve cEDS effects or donor-level biological variance.
- **Alternatives:** The supplementary group summaries remain sufficient for a narrow detectability reference. Do not proceed if source checksum or license cannot be verified or if relevant tables cannot be selectively extracted.
- **Limits:** No biological effect estimate, assay qualification, cEDS claim, intervention recommendation, paid compute, or external contact. Multiple injections or matrix preparations must not be counted as independent donors.
- **Next actions:** Complete the targeted transfer, verify the published size and SHA-1, inspect only relevant search outputs, obtain independent critical review, and retain the dataset as a non-cEDS technical reference unless stronger metadata support otherwise.


## D054: Retain PXD026645 as a run-level technical reference with unresolved provenance, 2026-12-05

- **Decision:** Preserve the extracted COL5A1/COL5A2 run-level search results as a technical detectability and extraction-planning reference. Do not treat run labels as independent donors or use the measurements to infer cEDS effects, assembled collagen V, or function [E158].
- **Evidence:** The official size and SHA-1 matched the CC0 archive inventory. `proteinGroups.txt` contains two target groups; `peptides.txt` contains 59 COL5A1-only and 65 COL5A2-only entries marked unique by MaxQuant. Per-run Intensity, LFQ, and iBAQ columns are present. Of 54 distinct run labels in `summary.txt`, 36 match the official 36-file raw inventory. Eighteen labels belong to GueCla and HLF4, not named by the project description or present in the official raw inventory.
- **Rationale:** The processed output provides additional run-level signal and reported peptide assignments beyond the published group summary. However, the extra source groups and injection metadata conflict prevent confident biological-unit attribution.
- **Limitations:** PRIDE metadata name the searched 2018 human SwissProt subset and contaminants, but that FASTA is absent from `txt.zip`; MaxQuant uniqueness flags were not independently revalidated. Metadata describe triplicate injections in one passage and duplicate injections in another. No donor mapping is established. This non-cEDS study does not qualify an assay or establish absolute abundance, trimer assembly, matrix function, or therapeutic benefit.
- **Review:** Independent critical review verified the checksum interpretation, extraction counts and flags, and run-label reconciliation. It identified two stale statements in the report, now corrected, and found no other material scientific or provenance error. No qualified specialist review, experiment, outreach, or candidate prioritization occurred.
- **Next action:** Close the bounded follow-up and keep #36 blocked on its existing model and assay prerequisites. Revisit the missing crosswalk or search FASTA only if they become decision-relevant.


## D055: Retain the pre-quantized MLX CellGemma path as a runtime-feasible option, 2026-12-05

- **Decision:** Preserve the pinned third-party pre-quantized MLX 4-bit CellGemma run as a feasible 24 GB M5 runtime path for the 50-token official Tahoe quickstart. Do not rank or validate the generated genes. Keep issue #106 open because a same-prompt greedy MPS comparator could not remain above the memory floor.
- **Evidence:** Candidate and official tokenizers have identical full vocabulary mappings and identical 4,128 prompt IDs. All weight-shard and tokenizer hashes matched the Hub revision; the safetensors index matched all 1,181 tensor entries. The MLX run completed in 5.805 s with 50 tokens, 25 valid signed genes, 10.789 GB peak MLX memory, and a 39% minimum sampled system-free-memory value. The matched greedy 4-bit/BF16 MPS run was interrupted at 22% free during its first forward under the 25% stop rule. See E159 and [the result report](cellgemma-mlx-prequantized-results.md).
- **Rationale:** A pre-quantized checkpoint now provides a local runtime path after the full-precision MLX attempt crossed the system-memory limit. This removes one hardware/runtime barrier but does not measure scientific accuracy or output fidelity.
- **Alternatives:** Do not substitute the existing stochastic MPS response for a greedy comparator. Do not lower the threshold or retry with a shortened prompt. Reassess comparison only on another authorized system that can preserve the same prompt and resource safeguards.
- **Limitations:** The candidate is a third-party quantized derivative; its card reports gene-rank drift versus BF16 using self-reported tests on a 64 GB M5 Pro. The present MPS comparator generated no token, so cross-implementation concordance is unknown. The Tahoe prompt is not cEDS evidence.
- **Priority effect:** No treatment ranking or track score changes. T02 accuracy work remains under its separate dataset-validation gates.
- **Review:** Runtime and provenance finding only; no independent scientific review required. No clinical or experimental claim is supported.
- **Next action:** Complete or explicitly park the output-concordance question if a compatible high-memory reference becomes available; retain the bounded MLX path only as a technical execution option.


## D056: Close the CellGemma cross-implementation comparison as infeasible, 2026-12-05

- **Decision:** Close issue #106's bounded concordance comparison as infeasible on the currently authorized 24 GB M5. Retain the pre-quantized MLX 4-bit result solely as a runtime-feasibility observation. D056 supersedes D055's instruction to keep the comparison open.
- **Evidence:** The official 4-bit/BF16 greedy MPS reference crossed the prespecified 25% system-free-memory floor at 22% during its first forward and produced no token. The post-exit free-memory sample recovered to 80%. The issue's completion criteria permit closure when a safeguarded reference cannot be obtained on authorized hardware. No other compatible authorized system is currently available.
- **Rationale:** Lowering the memory floor or shortening the prompt would change the predeclared comparison. The existing stochastic MPS output and the community card's self-reported result on a 64 GB M5 Pro are not substitutes for the matched greedy reference.
- **Limitations:** Cross-implementation output agreement remains unknown. Runtime success does not establish prediction accuracy, cEDS biology, or treatment relevance.
- **Review:** Bounded runtime decision; no material scientific inference is made and independent scientific review is not required.
- **Next action:** Reopen only if an authorized compatible system can run the exact reference with the same prompt and safeguards. Otherwise retain the MLX result as a technical option and do not rank its gene output.


## D057: Do not reanalyze the 2026 Col5a1 bone transcriptome without sample-level data, 2026-12-05

- **Decision:** Close the bounded public-data feasibility check in issue #107 as a no-go. The publisher's accessible one-page supplement contains only a group-level bone-parameter table, and no sample-level tibial RNA-seq files or metadata were located in exact-title/identifier searches of GEO, SRA, and ENA.
- **Evidence:** The abstract reports minimal RNA-seq changes in 8-week-old male tibiae and no detected differences in listed bone measures across ages and sexes. Europe PMC records no accession cross-reference; exact GEO/SRA `zjag110` searches returned zero records; the ENA exact-title `read_study` search was empty [E160].
- **Limitations:** The full article body and data-availability statement were not available in the public page view. The search was bounded; a non-linked/unindexed deposit cannot be excluded. No sample design, library count, raw reads, normalized values, or sample map were available. Abstract-level non-significance does not establish equivalence, and mouse bone findings do not establish human fracture risk.
- **Priority effect:** No treatment candidate or track score changes; no 24 GB compute was needed.
- **Review:** Access and metadata feasibility finding only; no differential-expression analysis or material biological inference was made.
- **Next action:** Do not repeat searches unless an accession, public full-text data statement, or author-provided public link becomes available.

## D058: Retain the COL5A1-derived peptide as an adjacent exploratory lead, 2026-12-05

- **Decision:** Classify the 2025 hCOLVp paper as adjacent non-cEDS matrix-modulation evidence, not collagen V restoration or cEDS functional compensation. Do not advance it as a treatment candidate.
- **Evidence:** In normal human dermal fibroblast systems, a recombinant COL5A1-derived fragment was associated with collagen I-gel contraction, SEM appearance, and gel-hardness changes; reconstructed skin showed generic collagen staining and barrier-marker changes. The small clinical arm enrolled 20 healthy women. No cEDS cell model or collagen V assembly/deposition endpoint was used [E161].
- **Rationale:** These endpoints introduce a distinct matrix-modulation comparator, but cannot establish replacement of functional collagen V or rescue of a cEDS defect. The clinical trial also has unresolved allocation and paired-analysis limitations.
- **Alternatives:** Keep H3 exploratory; do not merge this with full-length collagen V replacement or with the previously assessed collagen III/fibronectin supplementation results.
- **Limitations:** The peptide supplement is linked but its DOCX did not load in this runtime, so exact optimized sequence strings were not independently checked. All authors are affiliated with the company that developed and supplied the peptide. No qualified human review, experiment, or author contact occurred.
- **Priority effect:** No track score, candidate ranking, threshold, or experimental plan changes. The existing #36 model/assay gate remains.
- **Review:** Independent AI critical review confirmed the interpretation and identified the trial’s contradictory “randomized/allocated” table wording versus a narrative nonrandomized design; this is recorded in the assessment. This is not qualified human specialist review.
- **Next action:** Close the bounded assessment. Revisit only if independent, genotype-defined cEDS results with a prespecified functional endpoint become available.


## D059: Extend the integrin hypothesis to renal injury while retaining context limits, 2026-12-05

- **Decision:** Update #40 to classify cilengitide/integrin blockade as a context-specific preclinical tissue-injury hypothesis supported by related skin and kidney conditional-loss models. It remains neither a cEDS treatment candidate nor collagen V restoration evidence.
- **Evidence:** In adult `Col1a2CreERT;Col5a1fl/fl` mice, fibroblast-specific conditional Col5a1 loss worsened kidney function and fibrosis after adenine injury; cilengitide over the injury period improved BUN/creatinine and fibrosis. A separate UUO model supported the knockout-associated fibrosis phenotype but did not test cilengitide rescue [E162].
- **Rationale:** Renal function outcomes add a second tissue and outcome to the earlier wound study. The studies share authors and use the same general inducible fibroblast-specific conditional-loss strategy, so this is a related-group extension, not independent replication. The deletion model differs from lifelong heterozygous cEDS; cilengitide blocks both αvβ3 and αvβ5, began during injury, and was not assessed for fibroblast survival.
- **Alternatives and dependencies:** Benefit may depend on kidney or skin injury context, non-fibroblast populations, αvβ5, acute adult deletion, or treatment timing. The human CKD associations are observational and not cEDS-specific. GSE290663 and GSE290664 are same-study datasets and do not provide independent validation.
- **Priority effect:** No treatment ranking or T03 score changes. Add H17 as an exploratory, model-specific hypothesis; retain the shared cell/assay and receptor-specificity gates.
- **Review:** Independent AI critical review confirmed the model, timing, dual-receptor limitation, group overlap, and GEO sample designs. No material correction was needed. Qualified human specialist review remains pending.
- **Next action:** Close the bounded assessment. Revisit only with independent target-specific evidence or genotype-confirmed cEDS functional data.


## D060: Retain Zhang et al. as abstract/supplement-only pending lawful full text, 2026-12-05

- **Decision:** Keep the Zhang et al. article unresolved under #71. The PubMed abstract and DOI-linked CC BY supplement remain useful for limited experimental context; neither substitutes for the full methods and results.
- **Evidence:** The publisher landing page was not accessible from this runtime. OpenAlex labels the record closed and reports no repository full-text location. A targeted Oita University repository search surfaced a same-title conference abstract, not the journal article. The linked Figshare deposit contains plotted reporter figures, figure legends, and a primer table, not a full article or raw replicate values [S19, S266, S307].
- **Rationale:** Full-text access could resolve experimental design and replication details, but no verified authorized copy was found in the bounded search. An incomplete index result is not proof that no author manuscript exists.
- **Priority effect:** No track score or biological conclusion changes. Continue to request lawful publisher/library access or a confirmed author/institutional copy; do not purchase or rely on unverified third-party PDFs.
- **Limitations and review:** This is an access/provenance result, not a new mechanistic appraisal. Repository coverage is incomplete. No independent biological review is required for the access check; the underlying evidence remains abstract/supplement-only.
- **Next action:** Reassess only if a verified full text becomes available; keep Zhang pending in #71.


## D061: Treat the renal single-cell follow-up as a per-sample feasibility no-go, 2026-12-05

- **Decision:** Do not claim that the day-14 fibroblast ECM response to cilengitide persists at the animal level. Close the bounded #110 analysis as a feasibility no-go; retain only the explicitly approximate per-GEO-sample target summaries.
- **Evidence:** GSE290664 provides 11 separately titled filtered matrices with condition labels, but the inspected GEO sample metadata do not establish a one-matrix-to-one-animal crosswalk. The author fibroblast annotation and exact 18-gene Figure 7D set were unavailable. At the marker-high candidate cluster, per-sample `Itgav` CPM was directionally lower after treatment across tested Leiden resolutions, while `Itgb3` was sparse and `Itgb5`/`Col5a1` results were not stable across cell-cluster resolutions [E164].
- **Rationale:** The explicit stop criterion in #110 requires verified biological-unit grouping and an interpretable population/module comparison. Cells cannot substitute for animals, and a reconstructed cluster or hand-picked ECM panel cannot reproduce the published module.
- **Limitations:** The small marker-high cluster is an approximation, includes myofibroblast signal, and varies in cell count across libraries. No inferential test or genome-wide DE was performed. These same-study data are not independent validation, do not establish receptor engagement, and do not support cEDS treatment inference.
- **Priority effect:** No change to H17, T03 scoring, or treatment ranking.
- **Review:** No independent biological review was requested because the conclusion is a bounded access/feasibility decision with no material mechanistic inference.
- **Next action:** Reopen only if a verified sample-to-animal crosswalk, author cell annotations, and the exact Figure 7D gene list become accessible.


## D062: Pause new task selection after blocked-queue reassessment, 2026-12-05

- **Decision:** Complete #121 and pause creation of a new issue. The current open queue has no unblocked task with a credible path to consequential information.
- **Evidence:** #121 found no validated longitudinal skin-extensibility endpoint in genotype-defined cEDS; POSAS responsiveness remains preliminary and scar-specific. The #112 CellGemma experiment increased token coverage but worsened both decoders and failed its prespecified improvement rule. Its report recommends against broader screening without independent validation.
- **Alternatives considered:** T01 and T03 experimental work remains dependent on qualified cells, assays, reagents, or laboratory access (#36, #38, #122). T02 disease-signature and decoder work remains blocked by missing identifiable or independent held-out data (#3, #87). T04's variant-specific lead lacks endogenous patient RNA and intervention evidence (#37). T05 remains exploratory, with no new decision-relevant evidence.
- **Priority effect:** No track scores or scientific claims changed. No speculative issue was added. Existing blocked issues retain their documented resumption triggers.
- **Review and limitations:** This is a bounded queue and effort reassessment, not a systematic search for every possible research direction. Recent work showed diminishing returns in accessible public data. Continue when a named external dependency changes or genuinely new decision-relevant evidence appears.
- **Next review:** Reassess upon a qualified dataset, lawful access, lab partnership, or new cEDS functional study; otherwise review by the existing portfolio date.


## D063: Update research classification after the 2026 EDS consensus publications, 2026-12-05

- **Decision:** Preserve cEDS as the mission umbrella and maintain the COL5A1 haploinsufficiency focus. For research stratification, follow the proposed 2026 dyadic framework when phenotype and causal variant are established. It does not replace clinical diagnosis or variant interpretation. Keep historic cohort labels and mechanism uncertainty explicit.
- **Evidence:** The 2026 dyadic framework retains COL5A1- and COL5A2-related cEDS and pairs clinical diagnosis with molecular diagnosis [E174]. The COL5A1 review describes haploinsufficiency and dominant-negative variants separately [E175]. The COL5A2 review reports only 37 literature cases and cautions that gene-specific differences remain uncertain [E176].
- **Alternatives:** Do not reclassify older study participants without sufficient phenotype and variant evidence. Do not exclude historic cEDS literature; record its gene, variant mechanism, phenotype detail, and limitations separately.
- **Priority effect:** No treatment candidate, hypothesis, or track score changes. Issue #123 records the bounded appraisal. The updates improve future study stratification without creating new therapeutic evidence.
- **Review:** Independent critical review verified the sources and core interpretation. It requested clearer language that the dyadic framework is a proposal, not universally adopted clinical nomenclature. These publications are classification and expert reviews, not intervention studies. Exact open-access reuse licenses were not verified.
- **Next review:** Reassess when major classification resources update or new genotype-confirmed cEDS datasets become available.


## D064: Keep T05 exploratory after the hEDS secretome pilot, 2026-12-05

- **Decision:** Retain T05's exploratory status. Do not advance DB2Q or infer cEDS benefit from the hEDS pilot.
- **Evidence:** The single-site, open-label, nonrandomized study reported subjective symptom changes in ten people with hEDS. It used variable dosing and an unvalidated questionnaire, with no matrix or collagen V endpoints [E106]. The cited Phase 3 trial is for ARDS [E177]. FDA guidance states no exosome products are FDA-approved in the United States [E178].
- **Rationale:** An uncontrolled symptom signal in hEDS does not establish causal benefit, functional matrix change, disease modification, cEDS efficacy, or long-term safety. The pilot has no molecularly characterized cEDS cohort. The product's ongoing trial in another indication does not bridge this evidence gap.
- **Priority effect:** No hypotheses, treatment candidates, or track scores changed. Issue #124 completes the independent critical appraisal and closes the review gap in existing E106.
- **Review and limitations:** Independent critical review found no material errors. The US FDA statement is not a determination of authorization in other jurisdictions. The report does not reproduce participant-level data.
- **Next review:** Reassess T05 if independent controlled studies or genotype-defined cEDS functional evidence emerge.


## D065: Pause task selection after the post-#124 queue reassessment, 2026-12-05

- **Decision:** Pause new task selection. All eight open issues are blocked, and the bounded reassessment found no new autonomous task with a credible path to consequential information.
- **Evidence:** T01 and T03 tasks require qualified cells, assays, reagents, or laboratory support (#36, #38, #122). T02 needs a defensible disease contrast or independent held-out data (#3, #87). T04 requires genotype-specific patient material for its validation task (#37). The new hEDS secretome study does not supply cEDS evidence [E106]. The 2026 classification assessment changes research stratification, not treatment evidence [E174–E176].
- **Alternatives considered:** Rechecked current issue statuses, recent findings, unresolved hypotheses, available perturbation datasets, and the under-covered T05 lead. The hEDS pilot was already catalogued; its fuller review found no cEDS advancement basis. No new candidate screen or speculative issue was added.
- **Priority effect:** No hypotheses, compound rankings, track scores, or scientific conclusions changed. Close completed issues #123 and #124; retain blocked issues with their existing resumption triggers.
- **Limits and review:** This is a bounded queue reassessment, not an exhaustive search of all literature or datasets. No new mechanistic conclusion requires separate review.
- **Next review:** Resume after a documented dependency changes, a qualified independent dataset appears, or new controlled genotype-defined cEDS functional evidence becomes available.


## D066: Do not advance FOXF2/MKX as collagen V restoration leads, 2026-12-06

- **Decision:** Keep FOXF2 and MKX as low-priority scar-biology context. Do not rank either as a cEDS treatment candidate or change track priorities.
- **Evidence:** In GSE182515, COL5A1 and COL5A2 RNA estimates were modestly negative across FOXF2 and MKX knockdown. All four adjusted P values exceeded 0.55, and their approximate 95% intervals spanned zero [E179–E182].
- **Rationale:** These are knockdown experiments in three cultured non-cEDS scar-fibroblast aliases. They do not measure type V collagen protein or function. FOXF2 knockdown also reduced MKX, complicating attribution of its broad expression changes.
- **Alternatives considered:** FOXF2 knockdown produced fixed-panel changes in matrix-modifying and inflammatory genes. This may inform scar maintenance, but it does not identify a collagen V-specific effect or justify inferring benefit from FOXF2 activation.
- **Priority effect:** No hypotheses, compound rankings, or track scores changed. Do not create a duplicate issue; the relevant genotype-defined experiment is already blocked on laboratory resources.
- **Review:** Independent critical review found no material analytical error. It emphasized the small non-cEDS dataset, cross-target suppression, and unresolved mapping between count aliases and published patient numbers.
- **Next review:** Reassess only when genotype-defined cEDS fibroblasts and collagen V protein, fibril, or functional measurements become available.

## D067: Treat GSE246562 as adjacent mechanobiology context, 2026-12-06

- **Decision:** Complete the bounded paired analysis. Keep T01 and T03 priorities unchanged. Do not advance a collagen V restoration hypothesis or candidate.
- **Evidence:** In three normal donors, both collagen V estimates were modestly negative on stiff substrates. Their approximate intervals were wide, and adjusted P values were 0.9997 [E183–E184]. In three keloid donors, both genes were negative in all donors. Neither result survived adjustment [E185].
- **Rationale:** These are acute RNA responses in non-cEDS fibroblasts. The study does not measure functional collagen V, and separate assay cohorts limit cross-endpoint interpretation [E186].
- **Alternatives considered:** The keloid direction may motivate follow-up only with cEDS-relevant donors and collagen V protein or fibril-function outcomes. No new issue is needed because #36 and #38 already cover blocked experimental validation.
- **Review:** Independent critical review verified the mapping, model, estimates, and limitations. The report was fit to integrate after clarifying that comparator-panel composition followed count inspection. No priority score or candidate ranking changed.
- **Next review:** Reassess after independent review or when genotype-defined cEDS cells and qualified functional assays become available.

## D068: Keep pulmonary stiffness-secretome findings as adjacent evidence, 2026-12-06

- **Decision:** Complete the bounded GSE282384 audit. Retain the study as adjacent T01/T03 mechanobiology evidence. Do not advance an intervention or change track priorities.
- **Evidence:** GEO directly measures COL5A1/COL5A2 RNA in 12 IMR-90 samples. Publisher supplementary tables directly report both chains in soluble secretome DIA-MS. Combined MetaFC values are positive for plastic versus 2 kPa, but COL5A1 is significantly negative in MS experiment 3 [E187–E190].
- **Rationale:** Doxorubicin-treated pulmonary fibroblasts do not model cEDS. Soluble abundance does not establish trimer assembly, matrix incorporation, fibril function, or patient benefit. The pooled result hides directional heterogeneity.
- **Alternatives considered:** The RNA results were retained by dose stratum. The combined MS result was not interpreted alone; individual experiment tables were checked. No candidate issue was created because existing cEDS cell and assay work remains blocked.
- **Review:** Independent critical review confirmed the direct protein rows, positive pooled contrast, experiment-specific reversal, and limits. No patient data, experiments, outreach, cloud resources, or paid services were involved.
- **Next review:** Revisit when genotype-defined cEDS data with direct matrix-associated collagen V and assembly/function measurements become available.

## D069: Treat cyclic-stretch results as exploratory adjacent evidence, 2026-12-06

- **Decision:** Complete the bounded GSE58389 analysis. Keep T01 and T03 priorities unchanged. Do not advance collagen V restoration, compensation, or a candidate.
- **Evidence:** One COL5A2 probe showed a 24-hour decrease (log2FC −.199, 95% CI −.325 to −.072, q=.034). COL1A2 decreased at 5 hours (log2FC −.132, q=.043). No COL5A1 probe passed adjustment; its three probe estimates disagreed at 24 hours [E191–E192].
- **Rationale:** These are RNA measurements in non-cEDS fibroblasts under acute mechanical stretch. The COL5A2 estimate relies on one unique probe design and is not a restoration effect. The matrix nearly reproduces the full platform feature set even though the paper reports filtering about 42% of probes. Original feature quality flags and filtered-feature list are unavailable. Protein, fibril assembly, matrix function, and cEDS benefit were not measured.
- **Alternatives considered:** The signals may reflect mechanical response, probe-specific behavior, cross-hybridization, or features that failed the paper's original QC. None can be resolved from the deposited matrix. Do not select probes by nominal significance.
- **Priority effect:** No hypotheses, compound rankings, or track scores changed. Do not create a duplicate laboratory-validation issue; existing cEDS cell and assay prerequisites remain documented in #36 and #38.
- **Review:** Independent review reproduced all four outputs exactly and found no material error. It confirmed the design, contrasts, intervals, adjustment, mapping, donor pairing, and limitations; the feature-QC uncertainty remains a material caveat.
- **Integration:** PR #133 merged into main at `51bdf0f`; issue #130 closed.
- **Next review:** Reassess if original quality flags or the filtered-feature list become available, or if genotype-defined cEDS experiments provide paired functional endpoints.

## D070: Keep the queue blocked after the #138–#140 audit cycle, 2026-12-06

- **Decision:** Do not create a new scientific issue or change track priorities. All open issues remain blocked; retain their existing resumption triggers.
- **Evidence:** PR #141 closed #138, and PR #142 integrated the #140 metadata stop. Issue #140 still requires a verified count-column-to-GSM crosswalk and reconciled exposure duration. Issue #139's authorized local audit is complete; its findings remain private under the task boundary.
- **Alternative check:** NCBI SRA E-utilities searches for `miRNA-29 skin repair` and `miRNA-29` surfaced no matching 2025 skin CLIP record. The broader query returned three unrelated studies. This bounded index check does not establish absence from other repositories ([query](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=sra&term=miRNA-29%5BAll%20Fields%5D)).
- **Alternatives considered:** No new compound screen or broad dataset survey was started. Recent bounded searches found diminishing returns; existing P1 work still requires access, qualified models, assays, or laboratory support.
- **Priority effect:** No track score, candidate ranking, or scientific conclusion changed. No separate follow-up issue was created without a credible authorized data path.
- **Review and limits:** This is a bounded queue reassessment, not an exhaustive search. No new mechanistic conclusion requires independent scientific review.
- **Next review:** Resume after a documented issue blocker changes, a relevant authorized dataset becomes available, or new controlled genotype-defined cEDS functional evidence emerges.

## D071: Keep phenylbutyrate as a conditional, unranked mechanism lead, 2026-12-06

- **Decision:** Do not advance PBA as a COL5A1/cEDS candidate or propose a cEDS experiment from the current evidence. Retain only a conditional question for variants with demonstrated retained mutant collagen V.
- **Evidence:** PBA changed selected protein-quality proxies in two COL3A1 glycine-substitution vEDS fibroblast lines (E198). COL5A1 signal-peptide cases suggest a separate secretion mechanism, with key patient-cell data not shown (E199). An analogous Col4a1 model improved one endpoint while matrix mechanical resilience worsened (S128). No direct COL5A1 PBA study was located in the bounded search (E200).
- **Alternatives considered:** Generalizing from collagen III folding stress was rejected because chain composition, mechanism, and functional endpoints differ. Broad transcriptional or HDAC effects and increased secretion of harmful mutant chains remain viable alternatives.
- **Priority effect:** No track score, candidate ranking, or laboratory issue changed. Existing cell and assay prerequisites #36 and #38 remain as recorded.
- **Review and limits:** An independent reviewer found no material error and prompted dose-specific wording for the control-cell viability effect. The literature search was bounded, not systematic. No experiment, data request, patient access, or drug recommendation occurred.
- **Next review:** Reassess if genotype-resolved COL5A1 data demonstrate retained mutant protein, or if a directly relevant public functional dataset becomes available.

## D072: Park research-loop execution until an external blocker changes, 2026-12-06

- **Decision:** Make no new issue or priority change. Stop this bounded loop after integrating #143 because no open task can currently proceed on its documented prerequisites.
- **Evidence:** GitHub currently lists nine open issues, all labeled Blocked. P1 items #36–#38 and #70–#71 require qualified materials, laboratory or human access; #87 requires a suitable decoder-training diagnosis; the remaining P2 tasks require an unresolved sample crosswalk and exposure timeline, independent data, or laboratory work. Issues #112 and #113 are complete. The c.1774-95C>T primary report is already assessed in `research/allele-aware-strategies.md` and does not resolve its endogenous patient-RNA blocker.
- **Alternatives considered:** Repeating the #37 source appraisal, expanding CellGemma screening after its bounded negative result, or creating another broad dataset search would duplicate existing work or lack a decision-changing evidence path. A publisher-listed hCOLVp supplement could not be retrieved after its download returned HTTP 403; this does not change the report's no-advance decision or justify requesting author access.
- **Priority effect:** No scores, candidate rankings, or hypotheses changed. Do not alter #36 or #38. No new issue was created.
- **Review and limits:** This is a bounded queue and source reassessment, not a systematic literature review. No patient data, experiments, external outreach, cloud jobs, or purchases were involved.
- **Next review:** Resume when a documented blocker changes, the missing #140 crosswalk becomes available, authorized genotype-resolved COL5A1 functional data appear, or another primary source provides a credible unblocked experiment or analysis.

## D031 — Use GEO CEL filenames for GSE56741 pairing

**Date:** 2026-12-06. **Decision:** Treat sample filenames embedded in GEO supplementary-file URLs as an explicit within-line crosswalk, after verifying the file treatment labels against title and sample characteristics. Analyze paired differences descriptively, not inferentially. **Evidence:** GSE56741 metadata provides `C1`–`C6`/`P1`–`P6` identifiers plus `AA`/`CTROL` labels in filenames. GEO flags healthy C7 as not analyzed and both UCMD P4 arrays as publication outliers. **Alternative considered:** Treat title suffixes as replicate numbers and avoid pairing. Rejected because filename crosswalk is explicit metadata independent of those suffixes. **Limitations:** Pair IDs are GEO supplementary filenames, not a separately described donor key; report this provenance. Cohort discrepancy with publication remains unresolved. No priority change; GSE56741 is UCMD evidence and cannot inform cEDS efficacy directly.

## D073: Do not advance ZNF469 as a selective collagen V restoration lead, 2026-12-06

- **Decision:** Complete the bounded #144 comparison. Do not rank ZNF469 activation as a cEDS restoration lead or change track priorities.
- **Evidence:** In two public perturbation datasets, COL5A1 and COL5A2 decreased descriptively, but each response was smaller than the median absolute fibrillar-collagen comparator response. The skin comparison confounds doxycycline with knockdown and uses technical libraries. The hepatic data are one HSC001 source with unclear replicate units. Neither dataset measures functional collagen V.
- **Review:** Independent review verified source hashes, sample crosswalks, mappings, normalized values, and the no-selectivity conclusion. It identified and corrected a rank calculation that had excluded the other collagen V target. The reviewer did not rerun DESeq2 or establish independent HSC biological replication.
- **Priority effect:** No track score, candidate ranking, or priority changed. Keep #36/#38 blocked. No separate follow-up issue is justified without a matched control design or authorized functional data.
- **Next review:** Reassess if donor-resolved hepatic metadata, doxycycline-matched skin controls, or genotype-defined functional evidence become available.

## D074: Keep FAK inhibition as non-cEDS mechanistic context, 2026-12-07

- **Decision:** Complete the descriptive two-donor GSE167339 analysis without ranking FAK inhibition as a cEDS intervention.
- **Evidence:** Both donor-level Strain + FAKI versus Strain + DMSO contrasts show lower normalized COL5A1/COL5A2 and collagen I/III RNA abundance. EGR1, MFGE8 and MMP1/3/10 RNA abundance increased. Donor 2's sample-specific sensitivity checks preserved these directions. GEO labels its strain samples “v1” and “repeat” but does not resolve their preparation relationship. The matched response gate was descriptive and met in both donors (E201; sources S368–S370). Article title and metadata wording were corrected after independent review.
- **Limitations:** The dataset uses non-cEDS fibroblasts and has two biological donors. RNA abundance does not establish matrix function. The article reports reduced collagen-gel remodeling/contraction under FAKI. Donor 3 condition labels remain unresolved.
- **Alternative:** A coherent mechanotransduction RNA-abundance response may still be useful context for matrix-remodeling hypotheses, but it does not demonstrate therapeutic benefit or cEDS relevance.
- **Priority effect:** No track score, candidate ranking or priority changes. No separate issue is warranted. A verified donor 3 hashtag crosswalk is the dataset-specific resumption trigger.
- **Review:** Independent review reproduced all primary and donor 2 sensitivity summaries for 14 genes and found no remaining material issue after corrections. The reviewer did not recalculate secondary contrasts or inspect the donor 3 workbook. GEO publishes no authoritative hashes. No experiment, outreach, patient data, cloud job or purchase was involved.

## D075: Treat GESTALT age effects as non-material calibration, 2026-12-07

- **Decision:** Complete issue #146 without changing treatment rankings, T01 priorities, or blockers #36/#38.
- **Evidence:** Published sex and batch-adjusted RNA estimates show COL5A1/COL5A2 20-year intervals inside the provisional 0.80–1.20 region. The protein refit shows the same pattern (E202–E204).
- **Interpretation:** Healthy GESTALT fibroblasts support low age-related variation in measured RNA and intracellular protein abundance. These data do not establish cEDS effects, causality, or functional collagen V.
- **Alternatives and limitations:** Smaller effects remain possible. RNA batch cannot be independently refit without the published crosswalk. Protein confidence intervals use a factor-coded sensitivity model because the paper does not explain covariate coding. Both layers are the same cohort.
- **Review:** Independent AI review reran extraction and protein models and found no material error. It requested clearer separation of published protein coefficients from factor-coded refit intervals; the report now distinguishes them. Qualified specialist review remains pending.
- **Next review:** Reassess when genotype-defined cEDS cohorts or functional collagen V age measurements become available.

## D076: Stop the loop after the unblocked queue is exhausted, 2026-12-07

- **Decision:** Make no speculative issue or priority change. Stop after integrating #146 because the remaining nine open issues are blocked.
- **Evidence:** Live issue review found prerequisites involving human access, qualified cells and assays, an unresolved GSE266914 sample crosswalk, or a specific computational diagnosis. #146 was the only unblocked task.
- **Alternatives considered:** Repeating existing dataset surveys or expanding unrelated analyses would lack a credible path to changing a treatment or experiment decision. The age-calibration result does not resolve any documented blocker.
- **Next review:** Resume when an issue's documented blocker changes or new primary, authorized evidence opens a decision-relevant analysis.

## D077: Close the bounded dermal baseline audit without priority change, 2026-12-07

- **Decision:** Complete issue #148 as a descriptive dataset assessment. Keep T01 and T03 priorities unchanged; keep #36 blocked.
- **Evidence:** GSE109822 shows mixed papillary-reticular deposited-value ratios for COL5A1 and COL5A2 across three donors. Several collagen comparators also vary. GSE104318 directly maps both genes, but its three-patient design conflicts with repeated six-donor protocol text. See E210–E213.
- **Alternatives considered:** The 184 single cells come from one donor and cannot supply independent replication. GSE104318 target values were not analyzed because donor and replicate units remain unresolved. No additional issue duplicates this metadata dependency.
- **Review and correction:** Independent AI review reproduced aggregates and confirmed the restrained interpretation. It identified a temporary violation of the donor-level data boundary and an incorrect missing-accession description. Donor-level output was moved to ignored local storage, the pushed branch history was rewritten, and a dated plan correction was recorded. Remote retention of unreachable Git objects or caches cannot be verified.
- **Priority effect:** No track score, candidate ranking, or treatment hypothesis changed. No outreach, experiments, patient access, cloud job, or purchase occurred.
- **Next review:** Resume only if authoritative metadata resolve GSE104318 donor and replicate units, or a normalized GSE109822 spatial matrix becomes available.

## D078: Pause the research loop after closing issue #148, 2026-12-07

- **Decision:** Pause new task selection. All nine remaining open issues are labeled Blocked; no unblocked issue remains.
- **Evidence:** Live GitHub queue lists #3, #36–#38, #70–#71, #87, #122, and #140. Issue #148 is integrated at `29db774` and closed. The GSE109822 result does not establish selective collagen V regulation or resolve experimental prerequisites [E210–E213].
- **Alternatives considered:** Repeating dataset discovery, screening candidates, or opening another crosswalk issue would lack a credible path beyond existing blockers. No new source or decision-changing lead emerged.
- **Priority effect:** No track score, candidate ranking, or priority changed. No additional issue was created. No open PR remains.
- **Review and limits:** This is a bounded queue reassessment. No patient access, external outreach, experiment, cloud job, or purchase occurred.
- **Next review:** Resume when a listed blocker changes or relevant authorized genotype-defined functional evidence becomes available.

## D079: Stop after completing the passage-baseline audit, 2026-12-07

- **Decision:** Complete #149 without changing treatment rankings or track priorities. Stop until a blocker changes or new evidence opens a worthwhile task.
- **Evidence:** GSE297406 shows lower COL5A1 and COL5A2 RNA at p15, alongside other fibrillar collagens (E214–E216). The analysis does not establish preferential regulation or function.
- **Alternatives:** The nine remaining open issues are labeled Blocked. Repeating dataset surveys or expanding this analysis lacks a specific path to a treatment or experiment decision.
- **Review and limits:** A separate AI reviewer reproduced the model and multiplicity results. Donor identity, batch pairing, qualified clinical review, and functional endpoints remain unresolved.
- **Priority effect:** No score, candidate ranking, or priority changed. No follow-up issue or open PR remains.
- **Next review:** Resume when a recorded blocker changes or donor-identified passage data become available.

## D080: Keep EDS Atlas synchronization blocked pending audience authorization, 2026-12-07

- **Decision:** Do not publish or change access for the existing Atlas. Keep operational issue #150 open and Blocked.
- **Evidence:** Sites inspection found version 9 with custom owner-only access, no external viewers or groups, and no attached Page. No public destination is authorized.
- **Owner action:** Approve the intended audience and destination, or designate an existing authorized public route. Reassess #150 after that change.
- **Priority effect:** No scientific track score, candidate ranking, or priority changed. No public content was published.

## D081: Use tissue-matched baselines for cEDS fibroblast assays, 2026-12-07

- **Decision:** Complete the bounded GSE320602 tissue-origin assessment. Use dermal fibroblasts as primary controls for dermal cEDS assay comparisons.
- **Evidence:** Dermal COL5A1 and COL5A2 point estimates exceeded the 20% threshold versus oral and lung fibroblasts, but all nominal intervals included zero (E217–E218).
- **Interpretation:** COL5A2 effects did not exceed the median fibrillar-collagen comparator effect. The dataset does not establish selective collagen V regulation or a causal tissue effect.
- **Alternatives:** The observed pattern may reflect tissue biology, donor composition, culture history, or their combination. GEO and the paper do not resolve donor matching or replicate type.
- **Review:** An independent AI reviewer reproduced the estimates and found no material error. Qualified human review remains pending.
- **Priority effect:** No track score, candidate ranking, or treatment priority changed. Do not create a follow-up issue without donor- and replicate-resolved provenance or a stronger standardized dataset.
- **Next review:** Reassess if authoritative sample provenance clarifies donor and replicate units, or a larger donor-resolved multi-tissue baseline panel becomes available.

## D082: Stop task selection after issue #151, 2026-12-07

- **Decision:** Pause new research task selection because the live open queue contains ten blocked issues and no open pull requests.
- **Evidence:** Issue #151 is integrated and closed. The remaining issues are #3, #36–#38, #70–#71, #87, #122, #140, and #150.
- **Alternatives:** Repeating dataset discovery or extending the fixed panel lacks a credible path to changing a treatment or experiment decision.
- **Priority effect:** No track score, candidate ranking, or scientific priority changed.
- **Resume when:** A listed access, cell, assay, validation, metadata, or publication-authorization blocker changes, or new authorized genotype-defined functional evidence appears.

## D083: Retain miR-29b inhibition as an untested hypothesis after full-text review, 2026-12-08

- **Decision:** Do not advance miR-29b inhibition as a treatment candidate or change track priorities. Retain the mechanism as a falsifiable T01 restoration hypothesis.
- **Evidence:** Zhang et al.'s full text supports sequence-dependent mouse `Col5a1` reporter regulation and RNA plus whole-cell protein responses in two mouse cell lines. It does not test COL5A2, human cEDS cells, secreted or assembled collagen, matrix function, or selectivity. Bouma et al. directly document one familial COL5A1 splice-null mechanism and its RNA, secretion, and fibril observations. Viglio et al. confirm a qualitative response to exogenous collagen V in three pediatric cEDS fibroblast strains, without migration-specific or tissue-function evidence.
- **Rationale:** These full texts strengthen mechanistic context and clarify experimental replication. They do not remove the need for genotype-confirmed donor cells, allele-specific RNA, both collagen chains, assembly, matrix, and functional endpoints. No new candidate-screening or experiment issue is warranted.
- **Alternative:** A local Zoppi PDF was not available. The institutional repository copy remains restricted, and a third-party copy has unverified distribution rights. The PubMed abstract remains the verified evidence until authorized access is supplied.
- **Priority effect:** No track score, therapeutic ranking, or experimental gate changed. Keep #36 and #38 blocked. Keep #71 open and blocked on the remaining Zoppi access question.
- **Review:** An independent AI reviewer checked the local PDFs, PubMed records, genotype and model details, replication, endpoints, microscopy discrepancy, and hashes. No material scientific error or overstatement was found. The reviewer did not verify Crossref licensing; Crossref was checked separately. Qualified human specialist review remains necessary.
- **Next action:** Update #71 with the partial completion and remaining Zoppi dependency, then reassess the live issue queue.

## D084: Keep the EDS research queue paused after the 2026-12-09 reassessment

- **Decision:** Do not start another research task in this bounded check. Keep all ten open issues Blocked and make no priority changes.
- **Evidence checked:** The live queue contains #3, #36–#38, #70–#71, #87, #122, #140 and #150; each has the Blocked label. No open PR exists. The newly noticed hCOLVp paper is already assessed in #108 and D071; its normal-skin models and small healthy-adult study do not establish cEDS benefit or remove assay and donor prerequisites. A newly indexed COL5A1-related cEDS review (PMID 43122513) is management and natural-history guidance, not a new intervention study or public-data lead; only its PubMed record and abstract were checked.
- **Alternatives considered:** Reopen the hCOLVp assessment or repeat broad dataset discovery. Both duplicate completed work without a new access route or decision-changing evidence.
- **Priority effect:** No track score, candidate ranking, or experimental gate changed.
- **Resume when:** A listed issue's documented access, model, assay, data-identifiability, validation, or destination blocker changes; or a new primary study supplies accessible, decision-relevant cEDS evidence.

## D085: Do not advance ER-proteostasis transcript screening from GSE117680, 2026-12-09

- **Decision:** Do not create a new analysis or candidate issue from the ER-homeostasis/autophagy hypothesis. Keep disease-signature issue #3 blocked and the chemical-chaperone assessment #143 closed.
- **Evidence:** The original GSE117680 article frames ER homeostasis and autophagy as possible contributors. Its four cEDS fibroblast samples are case/scan-date-confounded against controls. Within cases, two samples are reported COL5A1 haploinsufficient, while two structural-variant cases mix COL5A1 and COL5A2. These groups cannot identify a mechanism-specific effect. D143 further establishes that selected proteostasis transcripts are not direct evidence of ER stress, mutant collagen retention, or PBA response.
- **Alternatives considered:** A case-only two-versus-two expression comparison could describe these four samples but cannot separate variant mechanism, gene, donor, or other sample effects. It would not change the required protein and functional assay gate.
- **Priority effect:** No track score, candidate ranking, or experimental gate changed.
- **Resume when:** Independent, genotype-resolved samples or direct patient-cell measurements of collagen V retention, assembly, or autophagic flux become available.

## D086: Keep collagen cross-link modulation unadvanced, 2026-12-09

- **Decision:** Do not create or reopen an issue for LOX or THBS1 modulation. Keep the cross-link route exploratory under completed assessment #43.
- **Evidence:** Col5a1-haploinsufficient mouse skin shows increased `Lox` transcript and altered type I collagen cross-link profiles. Thbs1-null mouse skin shows reduced cross-linking and altered proLOX abundance and processing, but its cross-link pattern differs from the Col5a1 model. These observations do not test an intervention or demonstrate improved tissue function. See S15, S97, E62–E63, and [the matrix assessment](matrix-compensation-assessment.md).
- **Alternatives considered:** Increasing cross-linking might compensate for matrix weakness, but could also increase stiffness or alter fibril organization. The evidence does not establish a beneficial direction or a qualified cEDS assay.
- **Priority effect:** No track score, candidate ranking, or experimental gate changed.
- **Resume when:** A primary cEDS intervention study measures type-specific cross-links and a prespecified mechanical or wound-function endpoint.

## D087: Treat the new COL5A1 minigene report as diagnostic evidence, 2026-12-09

- **Decision:** Add the c.2089-7_2089dupGTACACAG minigene result as adjacent evidence for issue #37. Do not treat it as patient-cell validation or splice correction.
- **Evidence:** A single de novo variant in a child described as cEDS produced an 8-nt exon 22 extension in a Flp-In-293 minigene. Transcript sequence was verified, and a frameshift was predicted [E224].
- **Limitations:** Patient RNA, collagen V protein, matrix function, and corrective intervention were not tested. This differs from c.1774-95C>T.
- **Alternatives considered:** Create a new issue or advance a treatment hypothesis. Both would duplicate the blocked splice-validation work without a usable model or functional endpoint.
- **Review:** Independent review confirmed the variant, construct, splice product, and endpoint limitations. No material error was found.
- **Priority effect:** No track score, candidate ranking, or experimental gate changed. Issue #37 remains blocked.
- **Next action:** Link the source in #37. Reassess after donor-authorized endogenous RNA or collagen-function data become available.

## D088: Prioritize a bounded tendon endpoint appraisal, 2026-12-11

- **Decision.** Assign [#162](https://github.com/lurifaxel/eds/issues/162) to the research queue as P2, T03. The outcome could change how the portfolio measures adult functional compensation.
- **Evidence.** A human cEDS training pilot measured tendon mechanics before and after intervention. Selection and lack of concurrent controls limit interpretation. [Lead check](lead-exploration.md#2026-12-11-adult-tendon-mechanics-after-resistance-training)
- **Alternatives.** Restoration and splice correction still require qualified models. Repurposing lacks a defensible disease contrast, and the secretome studies lack a cEDS functional endpoint.
- **Provisional scores.** Impact 2, plausibility 2, computational feasibility 3, information value 2, experimental testability 2, resource feasibility 3. Total 14/18 for the appraisal.
- **Review.** Research lead, 2026-12-11. Reassess after #162 verifies genotype reporting, measurement reliability, clinical endpoints and replication.

## D089: Use the human CAM study as a limited assay precedent, 2026-12-11

- **Decision:** Add the Kawecki et al. fibroblast-sheet study to the #36 laboratory checklist as a co-measurement precedent. Do not treat it as a cEDS assay or evidence for collagen-V-specific strength.
- **Evidence:** The paper measured peptide-detected COL5A1 and COL5A2 chains and separate mechanical sheet outcomes across 21 donors. Both chain signals correlated with hydroxyproline; only COL1A1 was reported to correlate with strength [E232].
- **Limitations:** The donors had end-stage renal disease, and no cEDS model was studied. Proteomics and mechanics were not documented as same-specimen measures. The paper reports conflicting strength-hydroxyproline coefficients, nominal p-values without stated multiplicity correction, and no accessible donor-level matrix.
- **Alternatives:** Omit the row because renal disease and unmatched specimens limit transfer. Retaining a clearly labeled co-measurement precedent may still inform assay design alongside #97 and #160.
- **Priority effect:** No track score, therapeutic ranking, or experimental gate changed. Keep #36 and #38 blocked.
- **Review:** Independent AI critical review found no material scientific error. It requested association-focused wording and an explicit statement that the study had no intervention arm; both corrections are incorporated. Reassess the checklist entry if donor-resolved paired values, a cEDS validation, or a source correction becomes available.

## D090: Retain corneal outcomes as exploratory and tissue-specific, 2026-12-11

- **Decision:** Retain corneal morphology and mechanics as exploratory outcomes in ocular research. Do not use them as validated longitudinal endpoints or markers of repair elsewhere.
- **Evidence:** Segev et al. report cross-sectional corneal thinning in seven COL5A1 haploinsufficient participants and one COL5A2 splice case. Villani et al. report corneal differences in 50 clinically labeled cEDS patients, but accessible metadata do not establish molecular ascertainment. Col5a1-haploinsufficient mice show structural and biomechanical differences.
- **Limitations:** No genotype-defined cEDS repeatability or prospective response evidence was found in a bounded search. Segev eye-level analysis is unclear. Kling et al. have a relaxation sample-count discrepancy and unclear eye-to-animal mapping. Rupture-related selection may affect mechanical summaries.
- **Alternatives:** Corneal measures may reflect stable development, device or loading effects, and local tissue biology. Shared matrix biology does not establish response transfer to skin, tendon, or wounds.
- **Priority effect:** No treatment candidate or track priority changed. The single most decision-changing evidence would be a repeated, genotype-resolved human cEDS dataset with standardized ocular measurements, patient-relevant visual outcomes, and person-level analysis.
- **Review:** Independent AI critical review found no material error; reviewer clarifications are incorporated. Qualified ophthalmology or clinical-methods review remains pending. See [the #165 assessment](issue-165-corneal-outcome-assessment.md).

## D091: Park cEDS transfer of the muscle CALCR mechanism, 2026-12-11

- **Decision:** Retain the conditional mouse result as a tissue-specific mechanistic precedent. Park CALCR-directed treatment as a cEDS hypothesis; no candidate advances.
- **Evidence:** Satellite-cell-specific Col5a1 deletion and elcatonin rescue affect mouse stem-cell quiescence/self-renewal measures [E234]. Independently labeled human atlas counts detect CALCR and type V collagen transcripts in some donors, but support descriptive compatibility only.
- **Limitations:** The mouse deletion is not systemic heterozygous cEDS. Human cEDS biopsy data are resting measures with incomplete genotype ascertainment, and the atlas has no cEDS participants or regeneration challenge. The human aging atlas uses CALCR in its state definition.
- **Alternatives:** Human atlas signals may reflect donor, muscle site, cell composition, dissociation, or dropout. The mouse phenotype may depend on cell-autonomous deletion or injury context.
- **Most decision-changing evidence:** A genotype-resolved human cEDS muscle regeneration study measuring satellite-cell state and functional repair after a defined challenge.
- **Review:** Independent AI critical review found no material error in the sources, script, normalization, or interpretation. The reviewer did not independently recalculate local output values. Qualified muscle-specialist review remains appropriate before experimental or clinical interpretation.
- **Priority effect:** No treatment ranking changed. Keep #36 and #38 blocked.
- **Next action:** Close #166 after independent review; reassess the queue and preserve the human-data and laboratory prerequisites.

## D092: Use local mechanics conditionally, not as a universal cEDS assay gate, 2026-12-11

- **Decision:** Retain local or cell-response readouts for future #36/#38 work only when the hypothesis concerns cell-adjacent mechanics or mechanosensing. Do not treat AFM indentation alone as tissue strength or cell-perceived load.
- **Evidence:** In Col5a1+/− mouse meniscus, PCM and adjacent ECM both showed altered micromechanics; finite-element scenarios suggested a substantial local PCM contribution to cell strain. A human dermal-equivalent study found indentation did not predict fibroblast behavior in the tested collagen gels [E235].
- **Limitations:** Meniscus is specialized fibrocartilage; its local ECM comparison is not whole-tissue tension. The dermal study is non-cEDS. Its hydrogels lack intact dermal composition. Cell, site, fibril, animal, and culture units are nested.
- **Alternatives:** A local indentation difference may mark matrix composition or hydration without representing cellular traction or meaningful tissue function. Cell responses may be mechanistically informative without predicting repair.
- **Most decision-changing evidence:** Donor-resolved COL5A1-haploinsufficient dermal models jointly measuring local matrix mechanics, cell-generated strain or response, and tissue-relevant function under a controlled intervention.
- **Review:** Independent AI critical review found no material error. Qualified biomechanics or laboratory review remains pending before any instrument or assay is selected.
- **Priority effect:** No track score, treatment ranking, or experiment gate changed. Keep #36 and #38 blocked.
- **Next action:** Close #167 after independent review and update the lab-review checklist with this conditional comparator.

## D093: retain proliferative and remodeling stages as reference points, 2026-12-11

- **Decision:** Preserve both wound day 7 and day 30 as normal reference stages for later genotype-defined studies when feasible. Do not select either as a treatment or efficacy endpoint from RNA alone.
- **Evidence:** In three healthy donors, donor-paired fibroblast pseudobulk CPM ratios for COL5A1 and COL5A2 were lower at day 1 and higher at days 7 and 30. Other matrix genes changed broadly alongside them [E236].
- **Limitations and alternatives:** No cEDS sample or intervention was included. The broad fibroblast labels may change subtype composition. The 59-barcode difference between GEO matrices and the published pre-filter total remains unexplained; all annotated cells nevertheless map to the matrices.
- **Priority effect:** No candidate, track score, or experiment gate changed. Day 7 represents proliferation and day 30 remodeling; future functional measurements must establish the useful stage.
- **Review:** Independent AI critical review re-read all twelve matrices and recalculated all 27 fixed-panel ratios and directions. It found no material error. Qualified wound-healing and laboratory review remains appropriate before experimental stage selection.
- **Next review:** Reassess after genotype-defined cEDS wound data or qualified matrix-function assays become available. Keep #36 and #38 blocked under their recorded prerequisites.

## D094: treat PXD052154 as a protein-timing feasibility result, 2026-12-11

- **Decision:** Do not calculate or retain a day-7-versus-baseline collagen V protein estimate from PXD052154 yet. The dataset provides accession-level rows, but the stage map does not match the publication.
- **Evidence:** The article reports D0/D1/D7 in 14 donors. The workbook and community SDRF use Day1/Day2/Day7 labels; the SDRF identifies an agentic annotator. The workbook SHA-1 matches the archived digest. Both COL5A1 and COL5A2 accessions occur in the matrix [E237].
- **Alternatives:** Treat Day1 as D0 or Day2 as D1 based on label order. Reject this because no source-authored channel key verifies either mapping. Use the paper's Supplementary Table S3a/b if it becomes publicly accessible, while retaining the distinction between published and recalculated estimates.
- **Limitations:** The workbook's scale and peptide-to-protein-group evidence remain unavailable. Accession-level rows do not prove chain-unique peptide support. Bulk skin from aged healthy donors is not fibroblast-specific or cEDS evidence.
- **Review:** Independent AI review identified and corrected a checksum-algorithm misinterpretation. It independently verified the SHA-1 match, sample counts, accession mappings, stage mismatch, and no-ratio decision; no material error remains.
- **Priority effect:** No track score, candidate ranking, or experimental gate changed. The assessment completes #169 as a feasibility audit. Keep #36 and #38 blocked.
- **Resume when:** Supplementary Table S3a/b or a source-authored channel/stage key and processing record becomes available. No outreach or experiment is authorized by this decision.

## D095: retain both COL5A1 transcript-reference categories pending verified sample and end evidence, 2026-12-11

- **Decision:** Keep site-retaining and no-mapped-site COL5A1 transcript references available for future assay design. Do not select one as the dominant cultured-fibroblast end or claim cEDS isoform use.
- **Evidence:** GTEx metadata verifies cultured skin fibroblast tissue for six IDs, but not preparation or perturbation condition. Exploratory counts from those columns were excluded from primary evidence. Neither GENCODE counts nor FLAIR exon models establish sample-matched complete transcript ends [E238].
- **Alternatives:** Treat GENCODE counts as proof of full-length long transcripts, or treat short FLAIR models as true proximal cleavage products. Neither is supported because transcript assignment and completeness remain unresolved.
- **Limitations:** No verified eligible baseline columns; six non-cEDS donor-derived lines; repeated/protocol libraries; 3′ bias; no position-resolved end validation, binding, protein, matrix function, or variant stratification.
- **Priority effect:** No track score, candidate ranking, or experiment gate changed. Keep #36, #38, and #70 blocked.
- **Review:** Provisional. Independent review identified the unverified sample-condition field and missing count-header order check. The report now records a protocol deviation, excludes these columns from primary evidence, and the script validates exact column order. A further independent review remains pending.
- **Resume when:** An authoritative sample-to-condition and replicate crosswalk identifies eligible baselines; position-resolved evidence is still required to distinguish complete transcript ends from truncated molecules.

## D096: separate scaffold response from cell identity and functional protection, 2026-12-11

- **Decision:** For cEDS compensation hypotheses using scaffolds, separate scaffold effects from cell or intervention effects. Measure a prespecified function relevant to the claimed protection. Record host-cell recruitment and adverse remodeling separately.
- **Evidence:** Healthy-volunteer studies report cell-source-associated skin features and a collagen/PMMA-associated host response. The abstract reports both scaffold conditions. GEO integrates three scaffold-treated libraries with historical cell-only samples. Participant matching and endpoint comparators remain unclear [E239]. Independent review corrected an overstatement about clinical controls.
- **Alternatives:** Treat added firmness, thickness, or collagen signal as proof of functional protection, or attribute all changes to transplanted-cell identity. Neither is supported by the available contrasts.
- **Limitations:** No cEDS model, genotype, collagen V assembly or tissue-injury endpoint; endpoint-level denominators and the GEO historical-cohort matching remain unresolved.
- **Priority effect:** No treatment, track score, or laboratory prerequisite changed. Keep #36 and #38 blocked.
- **Review:** Provisional pending independent critical review. The 2026 full article was not accessible; claims rely on its abstract, official GEO metadata, and clearly labeled institutional information.
- **Next review:** Reassess if a source-authored cohort crosswalk establishes contemporaneous paired controls or genotype-defined cEDS functional data become available.

## D097: prioritize a measurable functional deficit and partner access, 2026-12-17

- **Owner** Luna with research-lead oversight. Provisional allocation requested by the project owner. Reassess after #175, upon material change or by 2027-03-17.
- **Evidence** The [synthesis](cross-track-evidence-synthesis.md) and [access brief](collaboration-resource-brief.md) identify missing models and measurements. D094 through D096 recorded further limits without clearing these dependencies.
- **Decision** Follow [#172 through #176](strategy.md) before the P1 backups unless evidence changes. Preserve independent compensation and restoration questions. Keep #36 and #38 blocked at P0.
- **Scores** In [framework](prioritization.md) order, T01 3/3/2/3/2/1 (14), T03 3/2/2/3/2/2 (14), T04 3/2/1/2/1/1 (10), T02 2/2/3/1/2/3 (13), T05 2/1/1/1/1/1 (7).
- **Alternatives** Further broad screening offers less immediate decision value while validation is unavailable. Waiting for one partner leaves independent evidence and access routes unexplored.
- **Allocation** T01 35%, T03 30%, T04 20%, T02 10%, T05 5%. Protect a bounded genetic review despite delivery uncertainty. Override targets for stronger opportunities.
- **Uncertainty** No new access, assay qualification or efficacy finding. #174 will test whether every existing prerequisite applies to each compensation claim. No experimental gate changes here.
- **Review** Operational planning only. #175 will challenge the allocation. Material findings require independent review and experimental planning requires qualified specialists.


## D098: recommend Ghent as the first cEDS partner inquiry, 2026-12-17

- **Decision:** Recommend human review of an unsent feasibility inquiry to Ghent. Retain Baylor as the strongest alternate.
- **Evidence:** Ghent documents current EDS research using patient cells and animal models. Baylor documents current type V cEDS work in patients and models. Penn provides tendon mechanics expertise. USF has relevant historical mouse dermal-fibroblast work, but current group status is uncertain [E240].
- **Alternatives:** Begin with Baylor, or prioritize Penn for function. Ghent is the closest current fit to human cEDS and dermal assay questions. Baylor is the backup if Ghent cannot contribute. Penn is relevant if a tendon endpoint is chosen.
- **Limitations:** No source confirms permissioned COL5A1-haploinsufficient human cells, donor-level controls, external assay access, or collaboration. The older Ghent collagen-V electrophoresis method performed poorly as routine diagnosis.
- **Priority effect:** No track score or experiment gate changed. Keep #36 and #38 blocked. Issue #173 is next in the current strategy, subject to leadership reassessment.
- **Review:** Provisional pending independent critical review. No outreach, purchase, transfer, or experiment occurred.

## D099: retain no public reanalysis contrast for cEDS baseline, 2026-12-17

- **Decision:** Preserve existing human cEDS functional findings as descriptive assay precedents. No public dataset qualifies for donor-level reanalysis of a genotype-defined COL5A1-haploinsufficient dermal contrast [E241].
- **Evidence:** Wenstrup et al. report matrix and fibril abnormalities in COL5A1-haploinsufficient dermal fibroblasts. Viglio et al. report scratch-repair observations in three patient strains. Nielsen et al. report tendon stiffness differences in clinically diagnosed cEDS.
- **Alternatives:** GSE117680 is accessible but measures RNA. The tendon studies have clinical or selected pilot cohorts, not a fully mapped COL5A1-haploinsufficient dermal contrast. Keep those signals distinct from the target baseline.
- **Missing evidence:** Donor-level functional measurements linked to the exact COL5A1/COL5A2 mechanism, independent culture replicates, and matched controls, with lawful reuse terms.
- **Priority effect:** No track score or experiment gate changed. Revisit only when a verified dataset or sample crosswalk becomes available. No outreach or new issue is warranted.
- **Review:** Independent critical review found no material scientific issue. Reviewer confirmed that author-held data availability remains unknown. No experiment or external contact occurred.

## D100: separate functional endpoint claims from restoration status, 2026-12-17

- **Decision:** A qualified functional change can be described without measuring native collagen V assembly. It cannot establish restoration status or compensation independent of restoration when endogenous functional collagen V is unmeasured [E242].
- **Evidence:** Existing assay and interpretation reviews distinguish RNA, chain abundance, native assembly, matrix deposition, and function. Human supplementation and tendon studies support limited endpoints, not general restoration or mechanism claims [S32; S33; S38; S406; S407].
- **Alternatives:** Retain #38's endpoint-specific question, but separate it from the stronger “without restoration” claim. If assembly is unavailable, classify restoration status and mechanism as unknown.
- **Blockers:** Keep #36 and #38 blocked. This review does not satisfy donor, control, assay qualification, resource, or specialist-review prerequisites.
- **Priority effect:** No new experiment, candidate, or issue. #175 should assess this claim-specific distinction when the lead review selects it.
- **Review:** Independent critical review found no material issue. The reviewer confirmed that functional change can be described separately from restoration status and causal mechanism. No issue body or blocker was changed.

## D101: retain D097 allocations after the first three staged reviews, 2026-12-17

- **Decision:** Retain the provisional 35/30/20/10/5 allocation to T01/T03/T04/T02/T05 and the existing scores. Prioritize a measurable model and endpoint; do not broaden repurposing screens [E243].
- **Evidence:** #172 documented capability without access. #173 found no public donor-level functional contrast. #174 separated functional change from restoration claims. The #112 CellGemma output-cap comparison increased coverage but worsened predictive metrics. A CHST14 gel assay is an adjacent method precedent, not cEDS evidence [S463; S464].
- **Alternatives:** Raise T02 because computation is accessible, or lower T01/T03 because models are unavailable. Neither changes the next decision while there is no validated model or assay. Maintain bounded T04 work because an allele-aware review may change future model criteria.
- **Reversal triggers:** Change scores if qualified donor access, independent cEDS functional data, a validated candidate-to-assay path, or a mechanism-relevant intervention result changes feasibility or value of information. Reassess T02 only when predictions could alter a specific validation choice.
- **Next:** Complete unsent staged planning in #176. Use #177 or #179 as fallback if model or endpoint feasibility remains the limiting uncertainty. No track total is an efficacy ranking.
- **Review:** Independent critical review found no material issue. The reviewer noted that dimension-level rationales remain qualitative judgments. No experiment, outreach, purchase, or external commitment occurred.

## D102: stage any academic collaboration around verified model and assay access, 2026-12-17

- **Decision:** Start with public and already-authorized data review, then require model and assay feasibility before considering functional work. Keep the collaboration request unsent [E244].
- **Evidence:** No public, donor-level COL5A1-haploinsufficiency functional dataset qualifies for reanalysis. Ghent and Baylor document relevant capabilities but not external model access. Public core rates are method-specific, not project quotes [E240; E241; E244].
- **Cost:** Existing rates provide partial anchors only. The Coriell price is for a structural-variant line excluded from the intended baseline. No total budget can be estimated without a qualified partner, sample count, assay plan, and written quotes.
- **Stop and fallback:** Stop if identity, permissions, independent units, a suitable functional assay, or full costs cannot be documented. Use #177 if model access is decisive or #179 if endpoint selection is decisive.
- **Blockers:** Keep #36 and #38 blocked. This draft does not authorize contact, purchase, transfer, data sharing, or experiments.
- **Review:** Independent critical review found no material issue. The reviewer agreed that missing access and assay costs justify leaving the project total unestimated. No external commitment occurred.

## D103: no qualifying fallback access verified in bounded search, retain Col5a1+/− mouse conditionally, 2026-12-17

- **Decision:** Do not select an unverified cell line or mouse strain as an accessible fallback. The constitutive Col5a1+/− mouse is the closest conditional nonhuman model if a permitted colony is documented [E245].
- **Evidence:** Human cEDS fibroblast expression data are not functional assays. GSE117680 contains two publication-classified COL5A1-haploinsufficient cases and distinct COL5A1 and COL5A2 dominant-negative cases. Current cell access is unconfirmed. Published Col5a1+/− mice have relevant skin and fibroblast phenotypes, but MGI lists zero IMSR strains for the two named alleles [S1; S3; S468; S469].
- **Alternatives:** The acute fibroblast-lineage conditional knockout models injury-time deletion, not lifelong heterozygous loss. vEDS COL3A1 iPSCs provide only adjacent platform precedent [S5; S470].
- **Claim boundary:** A mouse result could test a mechanism in that model. It cannot establish human rescue, a human dose threshold, clinical efficacy, or cross-variant transfer.
- **Priority effect:** No track score changes. Keep #36 and #38 blocked. Issue #179 can choose endpoints using this explicit model boundary.
- **Review:** Independent review required bounded wording, explicit separation of human functional literature from model access, and accurate GSE117680 mechanism counts. Follow-up review verified corrections and found no material issue remaining. No access request, purchase, transfer, or experiment occurred.

## D104: retain tensile ring strength as a conditional endpoint candidate, 2026-12-17

- **Decision:** Rank donor-level ultimate tensile strength in a self-assembled dermal fibroblast ring as the leading conditional function endpoint. Keep maximum tangent modulus secondary. Do not select an immediate pilot endpoint or fallback because model access, independent donor replication, assay precision, capacity, and costs remain unverified [E246].
- **Evidence:** The ring study measures de novo matrix tensile function but reports normal juvenile fibroblasts and does not establish donor replication or type V detection [S398]. Donor-assembled sheets demonstrate substantial variation but use an ESRD cohort and show no reported COL5A1 or COL5A2 association with strength [S418]. Meniscus AFM addresses local fibrocartilage micromechanics, while SNAP calibration addresses technical error [S428; S429; S472].
- **Alternatives:** Do not substitute local AFM for construct-scale tensile function. Scratch closure may address a separately prespecified cell-behavior question, but not construct mechanics. Matrix sheets remain an adjacent measurement precedent, not a cEDS fallback. Mechanical loading can change engineered-skin strength and requires control when relevant [S471].
- **Priority effect:** No track score changes. Keep #36 and #38 blocked. Corrected the published GSE117680 mechanism classification in the lab checklist, baseline report, and collaboration brief.
- **Review:** Independent critical review confirmed that construct-scale mechanics are distinct from native tissue and that the baseline-difference gate is limited to M2 or defect-correction claims. It found no material issue in the corrections. No experiment, data download, outreach, or purchase occurred.

## D105: no downstream compensation route is ready for cEDS functional testing, 2026-12-17

- **Decision:** Do not advance a downstream compensation candidate or change track priorities. Integrin blockade has the closest cEDS-like acute-wound intervention signal; fibromodulin provides an adjacent strength-and-scar measurement precedent [E247].
- **Evidence:** Cilengitide improved closure in an adult fibroblast-specific conditional Col5a1 knockout, but dosing began before injury, the model is not lifelong heterozygous cEDS, and treatment-associated strength, scar, and survival were not assessed. The paper has a day-10 versus day-14 wound-size discrepancy [S5; S79; S82]. FMOD studies report smaller scars and higher strength in acute rodent and porcine wounds, but share authors and patent/company interests and do not test cEDS [S473; S474]. GSE167339 reports RNA changes under FAK inhibition in two non-cEDS donor-level contrasts; the same paper separately reports reduced collagen-gel contraction, but does not map that assay to those sequenced donors [S369; E201].
- **Alternatives:** Collagen III and fibronectin supplementation lack qualified cEDS functional evidence; extracellular collagen V is replacement of a deficient matrix component, not independent downstream compensation. Global TGF-β or THBS1/LOX direction remains unresolved [E62; E63].
- **Claim boundary:** Wound closure, matrix staining, RNA, and scar size do not alone establish stronger or healthier connective tissue. Any future claim must match function and adverse-remodeling outcomes to the intended tissue and mechanism.
- **Priority effect:** No track score changes and no new issue. Keep #36 and #38 blocked. Existing #40 and #6 cover the integrin and wound appraisal; #38 owns matrix supplementation prerequisites.
- **Review:** Independent critical review verified the dosing schedule, FAK contraction claim, and pig sample description. It prompted source and endpoint corrections, FAK donor-unit separation, timing-discrepancy wording, and prespecified falsification thresholds. No material issue remains. The reviewer could not verify the 2017 FMOD full text or exact genotypes in the human αvβ3-survival study. No experiment, new data download, outreach, purchase, or transfer occurred.

## D106: park comparative COL5A1 restoration ranking pending allele-to-function evidence, 2026-12-17

- **Decision:** No restoration strategy merits comparative validation investment until intervention effects connect productive intact-allele output to native assembled or matrix-incorporated collagen V and a relevant function in genotype-confirmed haploinsufficiency [E248].
- **Evidence:** Existing strategy reviews identify reporter, transcript, and adjacent disorder evidence but no direct cEDS rescue. PXD010747 provides single-line cell-lysate peak areas with PDGF-BB-only group ratios below one for both chains. PXD041678 reports reduced secreted COL5A1 alongside multiple ECM proteins after TANGO1/cTAGE5 inhibition; it is a broad negative-direction secretion precedent, not cEDS or restoration evidence [S11; S12; S475; S476].
- **Alternatives:** Advance miR-29 site protection based on reporter evidence, promoter activation based on target transcript, or sequence-specific editing based on design plausibility. None currently establishes endogenous allele selectivity, native collagen V output, or function in cEDS haploinsufficiency.
- **Limitations:** PXD041678's SDRF maps three samples per condition, but its replicate annotations are not author-verified. The project record shows no dataset-specific reuse license. No raw files were downloaded. Dataset and source restrictions may constrain future reuse.
- **Priority effect:** No track score changes and no new issue. Keep #36 and #38 blocked. #70 may inform endogenous site occupancy only if its CLIP controls and position-resolved evidence qualify. Do not infer protein rescue from occupancy.
- **Resume when:** A donor-resolved, genotype-confirmed intervention dataset or authorized model-and-assay access can assess productive allele output, both chains, assembly or matrix incorporation, and a prespecified function.
- **Review:** Independent AI critical review found no material error that changed the decision. It requested describing PXD041678's n=3 per group as reported sample counts without implying independent donors; this correction is incorporated. No raw files were examined. No experiment, outreach, data transfer, or treatment recommendation occurred. Qualified human review remains pending.

## D107: keep rehabilitation outcomes separate from cEDS matrix reversal, 2026-12-18

- **Decision:** Preserve new hEDS and existing EDS/HSD rehabilitation findings as supportive symptom/function evidence. Do not treat them as cEDS disease modification or collagen V matrix reversal [E249].
- **Evidence:** A 25-person nonrandomized hEDS study reported improved exercise capacity and selected outcomes after a nine-week program, with some gains at six months. The Swedish registry study of 406 mixed EDS/HSD cases found largely comparable change across chronic-pain diagnosis groups; neither study isolates cEDS [S158; S477].
- **Alternatives:** Extrapolate the studies to cEDS or discard them because they do not address genotype. The bounded conclusion retains their patient-function relevance while limiting subtype and mechanism claims.
- **Limitations:** The hEDS study used a sequential control period, had attrition, and measured no matrix function. The registry could not validate subtype, had no untreated comparator, and only 40% of EDS/HSD participants returned at one year.
- **Priority effect:** No track score, candidate, or experiment gate changed. Keep #36 and #38 blocked. No separate issue is warranted.
- **Resume when:** A controlled longitudinal cEDS source measures a documented functional deficit before intervention and repeats the same relevant function afterward.
- **Review:** Independent AI critical review found no decision-changing scientific error. The author attribution for the wound study, unverified reuse license for the hEDS rehabilitation article, and registry missing-data sensitivity caveats were corrected. Qualified human review remains pending.

## D108: prioritize gastrointestinal symptom mapping, 2026-12-18

- Owner Luna. Review after [#183](https://github.com/lurifaxel/eds/issues/183) or by 2027-03-17. Provisional P1 within T03, M2/M3. Allocations unchanged.
- [Scoping sources](lead-exploration.md#2026-12-18-abdominal-pain-and-bowel-function) support checking whether cEDS symptoms have objective functional correlates. Transfer from hypermobility cohorts remains uncertain.
- Task scores in rubric order are 2/2/3/2/1/3 (13). Public comparisons are feasible. Direct validation lacks a qualified model.
- Prefer this review over repeating #65 or awaiting #36. Require a direct controlled cEDS association before prioritizing a measure. Record missing evidence otherwise.

## D109: separate unexplained abdominal pain from bowel physiology, 2026-12-18

- Owner Luna. Review after [#184](https://github.com/lurifaxel/eds/issues/184) or by 2027-03-17. P1, T03, M2/M3. Allocations unchanged.
- Start #184 first given owner priority and the [reported cEDS symptom](lead-exploration.md#2026-12-18-unexplained-abdominal-pain). Restricting review to #183 could miss pain without bowel dysfunction.
- Provisional task scores in rubric order are 2/2/3/2/1/3 (13). Public scoping is feasible. Direct comparisons and consistent pain definitions remain uncertain.
- Require evidence discriminating competing explanations before prioritizing one. Otherwise record missing contrasts and continue #183.

## D110: prioritize relief of eating difficulties and abdominal pain, 2026-12-19

- Owner Luna. Review after [#185](https://github.com/lurifaxel/eds/issues/185) or by 2027-03-17. P1 within T03. Track allocations unchanged.
- Start #185 before #184 and #183 given owner priority. Neither existing task compares symptom relief against maintained intake. See [sources](lead-exploration.md#2026-12-19-eating-difficulty-and-meal-related-pain).
- Provisional rubric scores 2/2/3/2/1/3 (13). Public comparisons are feasible. Direct paired outcomes in cEDS remain uncertain.
- Report single-outcome evidence separately. If combined benefit cannot be assessed, record missing measures and resume #184.

## D111: collapse the two remaining cEDS gastrointestinal reviews into one, 2026-12-19

- **Decision:** Re-scope [#184](https://github.com/lurifaxel/eds/issues/184) to own both the pain-phenotype and the bowel-physiology axis, and close [#183](https://github.com/lurifaxel/eds/issues/183) as subsumed by it. Lead the re-scoped review with the patient-level published supplement of the Brescia cEDS cohort rather than a further narrative pass. Supersedes the separation directed by D108 and D109; D110 is unaffected and discharged.
- **Evidence:** #185's extraction of [Ritelli et al. 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7393722/) establishes from the accessible text that no GI investigation is described and no symptom pair is reported within individuals, so #183's functional-correlate question and #184's pain-discrimination question are both unanswerable from the narrative text of the only molecularly confirmed cEDS GI source. [Additional file 1](https://pmc.ncbi.nlm.nih.gov/articles/instance/7393722/bin/13023_2020_1470_MOESM1_ESM.xls), "Clinical and molecular features of all cEDS patients" (455 KB xls, CC BY 4.0), and Additional file 2, "Multisystemic features in the cEDS patients' cohort by sex and age", are listed as free direct downloads and have been deferred by all four prior scopings. See the [leadership pass](lead-exploration.md#2026-12-19-in-loop-leadership-pass-after-185-collapse-the-two-remaining-gi-issues-onto-one-unexploited-dataset).
- **Alternatives:** Run both reviews in sequence as written, which would produce the same fallback deliverable twice from the same four or five papers; keep #183 and close #184, rejected because STATUS.md and D109 hand off to #184 and the new dataset bears on its question; open a separate issue for the supplement extraction, rejected as duplicate backlog growth; pursue attachment to an existing instrumented EDS cohort, rejected as an access and partnership task with outreach unauthorized.
- **Limitations:** The columns of Additional file 1 are unverified; it may contain no GI items, in which case both questions close through the documented fallback route. The file is sample-level data on 75 people from one referral centre, 31 of them relatives, so under AGENTS.md only aggregates may be published and re-identification risk limits reporting. The 2013 and 2020 Brescia cohorts are plausibly overlapping, so neither replicates the other, and the replication requirement remains unmet. Collapsing two questions into one review risks conflating them; the issue requires the two axes to be reported separately with no inference between them.
- **Priority effect:** No track score or allocation changes. #184 stays P1 within T03, M2/M3; rubric scores in order 2/2/3/3/1/3 (15), raised from 13 on information value because a patient-level input can now change the answer. One open unblocked issue remains instead of two. Keep #36 and #38 blocked. Open no further cEDS GI symptom review after #184 without new primary data.
- **Resume when:** A prospective molecularly confirmed cEDS cohort pairs symptom instruments with objective physiology; or authorized access to patient-level data beyond the published supplements is documented; or an independent molecular cEDS GI cohort appears. Any combined eating-and-pain outcome specified under D110 should name intake, an ARFID fear-of-eating screen and pain together, per #185.
- **Review:** Owner Luna. Review after #184 or by 2027-03-17. Provisional leadership decision by `research-lead` in in-loop mode; no independent scientific review of this decision, and no substantive extraction was performed. Qualified human review remains required before any patient-facing use.

## D112: restore relief as first priority and separate mechanism comparisons, 2026-12-20

Owner Luna. Review after #185 or by 2027-03-17. [Scoping inputs](lead-exploration.md#2026-12-20-relief-and-specific-comparisons). Provisional task scores follow rubric order.
The owner requested practical relief and four focused comparisons. Waiting for #184 would delay the missing Swedish work without improving that comparison.
D111 still governs broad symptom mapping. The following specific comparisons can proceed independently. No track reallocation.

| Issue | Decision | Scores | Total |
|---|---|---|---|
| P0 #185 | Complete Swedish comparison, harms and verification. | 2/2/3/3/1/3 | 14 |
| P1 #184 | Keep D111 supplement audit. | 2/2/3/3/1/3 | 14 |
| P1 #186 | Distinguish gastric measures and real meal tolerance. | 2/2/3/2/1/3 | 13 |
| P1 #187 | Distinguish visceral pain from sensation and compliance. | 2/2/3/2/1/3 | 13 |
| P2 #188 | Test whether autonomic measures inform pain and intake. | 2/1/2/2/1/3 | 11 |
| P2 #189 | Assess added discrimination of abdominal wall evidence. | 2/1/2/2/1/3 | 11 |

D111's six scores sum to 14 despite the printed 15. Direct cEDS comparisons remain uncertain. Preserve negative results and stop when evidence is indirect only.

Independent AI review verified E264, adult guidance and cohort summaries. The warning signs are now marked as examples. Six registry tests passed. Clinical review remains outstanding.

## D113: distinguish symptom relief from food intake and prioritize a separate autonomic comparison, 2026-12-20

Owner Luna. Review after #188 or by 2027-03-17. Preserve D112 allocations and provisional task scores.
The [#185 follow-up](issue-185-eating-intake-relief.md#2026-12-20-follow-up-to-the-original-review) supports separate pain, intake and avoidance measures. No treatment selected.
Independent AI review prompted correction of a within-arm comparison. The reviewer could not independently verify both registry responses. The primary researcher checked both API records directly.
Six registry tests and seven #187 arithmetic tests passed. No full-suite claim. Qualified clinical review remains necessary.

Choose #188 (11) before #186 (13) within P2 despite the older scores. [#184](issue-184-ceds-gi-phenotype.md) lacked early satiety measures.
[#187](issue-187-visceral-sensitivity-instrument-appraisal.md) did not qualify a bowel measure. #188 tests a distinct posture comparison without requiring a bowel instrument.
This is a sequencing judgment. It does not imply autonomic causation. Keep #189 at P3 pending discriminating evidence.
A second AI review verified three survey abstracts and prompted clarification of screening versus diagnosis and reported nutrition support versus need.

## D115: rank a human COL5A1 3' UTR dosage appraisal above the remaining queue, 2026-12-21

Owner Luna. Review after [#191](https://github.com/lurifaxel/eds/issues/191) or by 2027-03-21. Provisional leadership decision by `research-lead` in in-loop mode; no independent scientific review of this decision, and no substantive research was performed. Scoping inputs in [lead-exploration.md](lead-exploration.md#2026-12-21-in-loop-leadership-pass-after-the-issue-70-seed-site-report-a-human-dosage-route-that-needs-no-cells).

**Numbering.** D114 was recorded on the then-unpushed branch `research/issue-70-mir29-seed-sites` and was not on `main` when this entry was written, so this entry is numbered D115 to avoid a collision. That branch merged on 2026-12-21 and the entry now stands as **D120**; its constraints are treated as in force here.

- **Decision:** Make [#191](https://github.com/lurifaxel/eds/issues/191) the next task, at P1 within T01 with T04 relevance, ahead of [#192](https://github.com/lurifaxel/eds/issues/192) (P2), [#188](https://github.com/lurifaxel/eds/issues/188) (P2), [#186](https://github.com/lurifaxel/eds/issues/186) (P2), [#193](https://github.com/lurifaxel/eds/issues/193) (P3) and [#189](https://github.com/lurifaxel/eds/issues/189) (P3). Unblock [#150](https://github.com/lurifaxel/eds/issues/150) at P3 and keep it operational and subordinate.
- **Reason:** The decision at stake is the one ROADMAP names as T01's: on what evidence a COL5A1 restoration threshold could ever be set, given its own instruction not to set one from mouse loss-only studies. [collagen-v-dose-function.md](collagen-v-dose-function.md) answers that no transferable threshold exists and tabulates only loss models. The human COL5A1 3' UTR common-variant literature runs in the opposite direction, pairs a reported mRNA-stability difference with an in vivo mechanical measurement, and is absent from every registry and document here. It is also the only identified route to a human COL5A1 dose-to-function signal that needs no patient cells, no laboratory, no purchase and no outreach, which is what makes it runnable while [#36](https://github.com/lurifaxel/eds/issues/36) and [#38](https://github.com/lurifaxel/eds/issues/38) stay blocked.
- **Implications of each result:** Favourable — a surviving direction of effect gives the first non-mouse, non-loss input to threshold setting and argues that a partial restoration target deserves specifying. Negative — the associations do not survive appraisal, the route closes on the record, and the project is protected against later leaning on a widely cited candidate-gene literature. Inconclusive — name the single missing comparison, most likely a powered genotype-stratified tendon or skin measurement, and stop. **A negative is the more likely outcome** and is explicitly a completion.
- **Strongest competing use of the same effort:** #192, the short-3' UTR isoform credibility check. It is cheaper and is the step the #70 report itself ranks first, but its ceiling is lower: only its unfavourable direction decides anything, and what it would decide is whether to retire a caveat on an analysis that already concludes reference sequence supports neither direction of the COL5A2-over-COL5A1 asymmetry. It is ranked second, not dropped.
- **Alternatives considered and rejected:** Queue the #70 report's step 1 as written — rejected because #75 and #170 both attempted it and #170 concluded the question is not answerable from public data and that more counts would not help; re-scoped into #192 instead. Widen the seed-site comparison genome-wide (#70 step 3) — rejected on the report's own power arithmetic, since nothing reaches significance under the composition-matched null even at a 7-0 split. Open a separate issue for eQTL, Mendelian randomisation or gnomAD constraint work — rejected as backlog growth; folded into #191 as tiered optional extensions. Leave #150 blocked — rejected because its stated missing capability has been supplied and verified.
- **Provisional task scores, rubric order (impact / plausibility / computation / information / testability / resources):** #191 3/2/2/3/2/3 = 15. #192 2/3/3/2/2/3 = 15. #193 1/3/3/2/1/3 = 13. The two leading totals are equal and the ordering between them is a judgement on which uncertainty is more consequential, not an arithmetic result. #191 wins it because its question is in T01's core and its outcome bears on how every future restoration target is argued, whereas #192's bears on the standing of one report.
- **Effect on D113 and the owner's GI comparisons:** D113's choice of #188 before #186 within P2 **stands**; nothing found here bears on it, and it was a sequencing judgement that remains reasonable. What changes is that both now sit below two T04/T01 issues. The reason is the one the [2026-12-20 pass](lead-exploration.md#2026-12-20-in-loop-leadership-pass-after-184-does-the-new-four-issue-gi-queue-clear-d111s-end-condition) recorded: #186 and #188 appraise non-cEDS measures whose terminal answer #184 and #187 have already established, so their expected information gain on any cEDS decision is near zero, while #191 and #192 can still change a T04 or T01 decision. **Neither is closed**, because D112 records the owner as having requested all four comparisons; they are re-ordered, not withdrawn. #189 stays P3.
- **Limitations:** Exercise-genomics candidate-gene associations have a poor replication record, and the available meta-analysis reached significance only after outlier treatment with pre-outlier heterogeneity up to I² = 86%; that is the central reason for doubt and #191 is required to weight it accordingly. The reporter evidence compares whole patient-derived 3' UTR clones, so the allele effect is confounded with everything else differing between them, and a luciferase readout is not endogenous COL5A1 output. The mechanical association is 80 healthy males at several contraction intensities with three variants and no stated multiplicity handling. None of this is cEDS or COL5A1 haploinsufficiency; it is common-variant modulation in healthy people, and no numerical restoration threshold may be derived from it. This session reached only NCBI and GitHub hosts, so the GWAS-scale and constraint checks that would most strengthen or sink the lead may not be reachable.
- **Priority effect:** No track allocation or track score changes. T01 and T04 each gain one unblocked task, which is the first unblocked work in either track for some time. #36, #38, #122, #37, #71, #140, #87 and #3 stay blocked; the access blockers recorded in D114 are unchanged and no reply has arrived. Open issues rise from 13 to 16, of which eight are now unblocked: #191, #192, #70, #186, #188, #193, #189 and operational #150.
- **Resume or revisit when:** A biobank-scale association for the COL5A1 locus with a musculoskeletal trait is published; genotype-stratified human tendon or skin mechanical data become available; a reply from Ghent, Brescia or Manchester changes M1; or a public dermal-fibroblast dataset with sample-matched complete 3' ends is deposited.
- **For the repository owner:** D114's two open questions are unchanged and are not an agent's to settle — whether to push the issue-70 cleanup commits that the safety classifier refused, and what use Dr Kurinna permits for her workbook. Nothing in this pass depends on either. Separately, whether the new static atlas is meant to discharge #150 in full or only to supply its route is the owner's call; the re-reading placed on that issue is a lead judgement.
## D116: record the #191 COL5A1 3′ UTR dosage appraisal as Negative, 2026-12-21

Owner Luna. Review after independent review of [the #191 report](issue-191-col5a1-utr-dosage-anchor.md) or by 2027-03-21. Provisional: an independent review of the first version (09816e6) has been answered by this revision, which has not been re-reviewed, and qualified human genetics review is pending. The outcome label was "negative-to-inconclusive" in the first version and is now **Negative**, to match the rule stated in the issue and the report; the first version's argument that the biobank result concerned a different phenotype narrowed the rule's "contradicted by biobank data" limb after the fact and is withdrawn.

**Numbering.** D115 (the leadership pass that opened #191) and this entry were written on separate branches and are now both on `main`, in that order. D114 existed only on the then-unpushed branch `research/issue-70-mir29-seed-sites`; that branch merged on 2026-12-21 and the entry now stands as **D120**, so the D114 slot stays empty.

- **Decision:** Treat the human COL5A1 3′ UTR common-variant literature as **not establishing a dose-to-function anchor**. No provisional human dose direction is carried into T01 threshold discussion, and no numerical threshold is derived. Threshold setting stays blocked on #36 and #38. Close the route on the record rather than leaving it open.
- **Evidence:** One reporter study on whole 3′ UTR clones that differ at about seven linked sites; seven in vivo studies of rs12722 split three concordant (Kirk, Kubo, and Lim 2015 at low weight) and four null (Foster, Miyamoto-Mikami, Beckley 2022, Kim 2014), where Beckley's knee-hyperextension finding is for a composite of four genotypes and not rs12722 alone; three injury meta-analyses that share a sign for rs12722 but differ on heterogeneity, model choice, rs13946 and tendon versus ligament, one reaching uniform significance only after post hoc outlier removal; a UK Biobank plus Kaiser Achilles GWAS (null for rs1134170, a published COL5A1 3′ UTR marker from Abrahams 2013) and a rotator-cuff GWAS with no COL5A1 locus; and GTEx V10 fine-mapping with no 3′ UTR variant in any COL5A1 credible set. Registry rows S530–S551 and E288–E309.
- **Correction to the lead pass:** the scoping text understated that Pabalan's pre-outlier rs12722 homozygous model was already significant and homogeneous (OR 0.69, p = 0.003, I² 21%) and that the recessive model was nominally significant (p = 0.04) but heterogeneous by Pabalan's own cut-off (Q p = 0.05). The doubt stands because the dominant and codominant models were heterogeneous (I² 69% and 75%), the tendon-only subgroup was null before outlier removal, and the other two meta-analyses disagree; Pabalan's leave-one-out analysis found the two significant pre-outlier models robust, which is recorded as a counterweight. The framing "opposite direction to every mouse study" is also corrected, but only so far: the dose range is opposite (increase versus decrease), while on the stiffness endpoint the mouse record is split rather than concordant. Of the five mouse studies in research/collagen-v-dose-function.md that report a stiffness or modulus endpoint, two are concordant (Taylor 2026, Carlson 2023), one runs the other way (DiStefano 2022) and two show no stiffness change at all (Leiphart 2025; Eekhoff 2025, modulus in developmental nulls only). An earlier version of this entry said the sign matches "most" mouse loss studies, which the report withdrew and this entry did not; two of five is not most.
- **Mapping:** the lead pass was right that rs13946, rs12722 and rs3196378 sit outside every mapped miR-29 site. One qualification: the rs16399 ATCT repeat begins on the last A of the 8mer at UTR 1079–1086. dbSNP lists four alleles (zero to three copies; two is the reference). The one-, two- and three-copy alleles keep the 8mer; the zero-copy allele (`NC_000009.12:134843386:CTATCTATCT:CT`, `NM_000093.5:c.*1086_*1093del`) loses the A1 base and downgrades it to a 7mer-m8. The first version said all alleles keep the 8mer and mislabelled the deletion HGVS as the reference span. The frequency of the zero-copy allele is not established (dbGaP_PopFreq lists 0 of 7,988 chromosomes; other sets are biallelic). This is not miR-29 evidence.
- **Confidence:** low for the direction claim. The central uncertainty is that the reporter result is not endogenous output and the allele cannot be attributed to rs12722 alone.
- **Single missing comparison:** genotype-stratified tendon or skin mechanics with endogenous COL5A1 mRNA or protein from the same tissue and resolved haplotypes, or rs12722 summary statistics from a biobank musculoskeletal GWAS (not reachable in this session).
- **Limits:** eight papers appraised at abstract level because they are not in PMC and publisher hosts were refused, and the cEDS comparator S407 is a ninth (Beckley 2022, Edmonds 2026 and Lim 2015 were first recorded as unreachable but have open PMC full text and were read in the revision; the count was stated as seven in that revision and missed Brown 2011); no LD, GWAS Catalog, gnomAD or TargetScan data; frequencies from dbSNP aggregates.
- **Priority effect:** none to track allocations or scores. Next in the queue per D115 is #192.

## D117: partially downgrade the #70 short-3′ UTR COL5A1 caveat on structural grounds, 2026-12-21

Owner Luna. Review by 2027-03-21. Two independent reviews of [the #192 report](issue-192-col5a1-short-utr-transcript.md) are complete; the second found no material issue and its wording fixes are applied. Qualified human review is still pending. This supersedes the first draft of this entry, which kept the caveat at full weight.

**Numbering.** D114 was recorded on the then-unpushed branch `research/issue-70-mir29-seed-sites` and now stands as **D120** after that branch merged on 2026-12-21; D115 and D116 are on `main`. This entry follows D116.

- **Decision:** Partially downgrade the #70 short-UTR caveat on structural grounds: the short model cannot be "the transcript that matters" for functional collagen V output, because its protein stops after residue 762 of 1,838, inside the triple-helical region, and encodes none of the C-terminal region (so no chain selection or trimerisation). Do not close the miR-29-site-protection line for COL5A1; nothing shows skin or fibroblast use. Annotation support is not expression and nothing here is an expression result. The caveat is weakened because the model cannot matter for functional output, not because it is lowly expressed.
- **Evidence:** The model is `ENST00001122498.1` (Ensembl 116, second-hand values from the committed #75 responses, accessed 2026-12-03; live hosts refused 2026-12-21): translated, not MANE Select (`NM_000093.5` / `ENST00000371817.8` is), not canonical, new since Ensembl 108, CDS 2,472 nt, 99-nt 3′ UTR, 3′ end chr9:134,769,539, terminal exon inside an intron of the long models. Same frame from the same ATG as ENST00000371820, with all 25 earlier exons shared with it. Domain arithmetic (report §1a): 762 shared codons end at mRNA 2671 of the `NM_000093.5` frame (CDS 386..5902); the UniProt-propagated triple-helical region is 2060..5095, so 204 of its 1,012 residues are present and the C-terminal region after it is absent. NCBI Gene lists no such transcript and none of four linked RefSeq RNAs has a UTR shorter than 2,194 nt. Rows S552–S556 and E311–E315.
- **Not established (unresolved):** transcript support level, basic and CCDS status (Ensembl refused; recorded lookup fields are empty even for the canonical transcript); any PolyASite skin cluster at the 3′ end (atlas not held; the committed #75 output kept only sites inside the long UTRs, so it is silent, not negative; the atlas is GENCODE 42, which lacks this transcript).
- **Alternatives considered:** Keep at full weight (the first draft) — rejected on review: the structural result refutes the caveat's premise without any expression claim, and the "decisive items" claim for TSL and 3′-end evidence was asserted, not argued. Full downgrade — rejected, TSL and 3′-end evidence unresolved. Close the line — rejected, no support for skin or fibroblast use. Re-run the dominant-isoform question — excluded by #192.
- **Change for #70 on merge:** append one identifying clause stating the structural partial downgrade (see the report).
- **Resume or revisit when:** Ensembl access allows reading support level and flags, or the PolyASite atlas can be re-supplied for a look-up of chr9:134,769,539. Neither would show expression. #170's resumption triggers are unchanged.
- **Priority effect:** none to track allocations or scores.

## D118: discharge #193's dependency, re-scope it, and make it the last substantive task of this cycle, 2026-12-21

Owner Luna. Review after [#193](https://github.com/lurifaxel/eds/issues/193) or by 2027-03-21. Provisional leadership decision by `research-lead` in in-loop mode; no independent scientific review of this decision, and no substantive research was performed. Scoping inputs in [lead-exploration.md](lead-exploration.md#2026-12-21-in-loop-leadership-pass-after-192-the-conservation-residual-and-the-end-of-the-unblocked-queue).

**Numbering.** D114 was recorded on the then-unpushed branch `research/issue-70-mir29-seed-sites`; that branch merged on 2026-12-21 and the entry now stands as **D120** at the end of the log, so the D114 slot stays empty and the log on `main` runs D113, D115, D116, D117, D118, D120. Its constraints are treated as in force here.

- **Decision:** Make a **re-scoped [#193](https://github.com/lurifaxel/eds/issues/193)** the next task and promote it from P3 to **P2** within T04. Its stated dependency on [#192](https://github.com/lurifaxel/eds/issues/192) is **discharged**, not merely satisfied: #193 was ranked subordinate on the reasoning that "conservation of sites on an unexpressed UTR is moot", and [D117](#d117-partially-downgrade-the-70-short-3-utr-col5a1-caveat-on-structural-grounds-2026-12-21) resolved that in the direction which leaves the long-3′ UTR models as the only ones that can bear on functional collagen V output. Open no new issue. Close nothing.
- **Reason:** #193 is now the only unblocked task in the queue whose terminal answer is not already determined by work already on `main`, and it is reachable with the hosts this session actually has. The five human sites are mapped twice over and no conservation assessment exists for any of them; #75 asked for one and it was never done. It is also the one task in the remaining queue that can reach a defensible completion inside the window the owner set, because it is pure computation over records that E-utilities serves.
- **Four re-scope items, each a correction to the issue as written.** (1) The dependency clause is discharged, as above. (2) The issue instructs reuse of `scripts/analyze_issue70_mir29_seed_sites.py`; **that file is not on `main`** — it exists only on the unpushed `research/issue-70-mir29-seed-sites` branch. The reusable implementation on `main` is [`scripts/analyze_col5a1_mir29_sites.py`](../scripts/analyze_col5a1_mir29_sites.py) from #75, whose `parse_genbank` CDS extraction and `scan_seed_sites` scanner are what the task needs; the #70 branch must not be touched. (3) The deliverable "an addition to the #70 seed-site report" is likewise unreachable: the report is on that branch. The deliverable becomes a standalone companion, with the one-clause change for the #70 report recorded for application on merge, exactly as #192 did. (4) The orthology source must be prespecified differently from what the issue implies: `elink` with `gene_gene_orthologs` returns an empty linkset for COL5A1 (GeneID 1289), and `api.ncbi.nlm.nih.gov`, which serves the NCBI Datasets ortholog endpoint, is refused by this session's proxy. Both checked 2026-12-21. The available route is a prespecified species list with RefSeq mRNA records retrieved by gene symbol and organism through `esearch`/`efetch` on `eutils.ncbi.nlm.nih.gov`, which is reachable and was confirmed to return mouse `Col5a1` RefSeq records. The resulting orthology assertion is **symbol-and-organism based, not an alignment-based orthology call**, and that limitation must be stated in the deliverable rather than glossed.
- **Implications of each result:** *Conserved to therian or deeper, especially the two 8mers* — the sequence observation is upgraded from "a match exists in the human reference" to "a match under apparent purifying constraint", a materially better footing for any future functional test of H8, though still not evidence of function. *Not conserved beyond primates* — the five-site count becomes a human-reference curiosity, the #70 comparison weakens further, and the miR-29 line in T04 is recorded as weaker still; this is the decisive direction and it mainly compounds an existing negative. *Mixed across the five sites* — report per site, do not average, state which survive. *No conservation source reachable* — a documented refusal is a completion, as the issue already says.
- **Strongest competing use of the same effort:** [#188](https://github.com/lurifaxel/eds/issues/188) (P2, posture and autonomic symptoms after meals), the highest-ranked remaining unblocked task on the GI axis. Rejected for this slot on the ground the [2026-12-20 pass](lead-exploration.md#2026-12-20-in-loop-leadership-pass-after-184-does-the-new-four-issue-gi-queue-clear-d111s-end-condition) established and nothing since has disturbed: #184 and #187 jointly determined the terminal branch of all four GI issues, because the sole molecularly confirmed cEDS GI cohort documents no objective GI investigation of any kind (S499), so the missing comparison #188 would document is already written out in #184's Decision section. Its expected information gain on any cEDS decision is near zero. It is not closed — D112 records the owner as having requested all four comparisons — and it keeps P2.
- **Alternatives considered and rejected:** Re-scope #193 into something larger, such as adding a positional alignment or a constraint estimate — rejected, UCSC, Ensembl, EBI and TargetScan are all refused by this proxy, so the stronger methods cannot be run and promising a wider scope would set up a task that cannot complete in the window. Close #193 as overtaken by #192 — rejected on the opposite reading: #192's structural result makes the long UTR the relevant one and so makes the conservation question live rather than moot. Close #186, #188 or #189 as overtaken — rejected, they are the owner's requested comparisons and re-ordering is the correct instrument, not closure. Open a new issue on the two items #192 left unresolved, transcript support level and independent 3′-end evidence — rejected as backlog growth with no reachable input: both depend on Ensembl or the PolyASite atlas, and D117 already records them as resume triggers, which is the cheaper mechanism. Open a new issue for anything in T01 — rejected, nothing was found that reaches M1 without human cells, and that has now been the finding of four consecutive leadership passes. Declare a documented stop now instead of running #193 — rejected, but narrowly, and only because #193 is genuinely completable and genuinely unclosed; see the end-condition note below.
- **Provisional task scores, rubric order (impact / plausibility / computation / information / testability / resources):** re-scoped #193 1/3/3/2/1/3 = **13**, unchanged in total from [D115](#d115-rank-a-human-col5a1-3-utr-dosage-appraisal-above-the-remaining-queue-2026-12-21) because the re-scope changes what the task does, not how much it could tell us. #188 2/1/2/2/1/3 = 11. #186 2/2/3/2/1/3 = 13, but its information rating is carried from D112 and overstates it after #184 and #187; read against those results it is a 1, giving 12. #189 2/1/2/2/1/3 = 11. Totals are a discussion aid; the ordering here rests on which terminal answers are already determined, not on the arithmetic.
- **End condition, stated plainly.** After #193 the unblocked queue contains no task with material information gain that is not already determined. #36, #37, #38, #71, #87, #122, #140 and #3 are blocked on model, assay or human access that no agent may obtain. #70 is blocked on two owner decisions, neither an agent's to settle. #186, #188 and #189 have terminal branches established by #184 and #187. #150 is operational and is discharged for this pass by the atlas rebuild recorded in STATUS.md. **#193 is therefore the last substantive task of this cycle, and the correct action after it completes and is reviewed is a documented stop, not another task.** This is recorded here so the next pass does not have to re-derive it and does not invent work to fill the queue.
- **Limitations:** The miR-29 seed `AGCACCA` is itself deeply conserved, so site conservation would be unsurprising and is weak evidence standing alone; the #70 report's own composition analysis is the standing contrary consideration, since the target string is four-sixths G+C in a 3′ UTR that is 48.7% GC, so matches arise readily by chance and an orthologue-presence call inherits that problem. Presence in an orthologous UTR is weaker than positional alignment, and only the latter would support a constraint claim. Nothing in this task is an expression result and nothing in it bears on skin or fibroblast use, which D117 records as unresolved. This decision rests on a queue inspection and four reachability checks, not on new scientific evidence.
- **Priority effect:** No track allocation or track score changes. #193 moves P3 to P2 and becomes first in the work order; #186, #188 and #189 keep their labels and sit below it; #150 stays P3 and operational. D113's ordering of #188 before #186 stands, unexamined here and undisturbed. Open issues stay at 14, of which six are unblocked: #193, #70, #186, #188, #189 and operational #150. #36, #38, #122, #37, #71, #140, #87 and #3 stay blocked and no access reply has arrived.
- **Resume or revisit when:** Ensembl, UCSC or TargetScan becomes reachable, which would allow the positional-alignment and constraint methods #193 cannot use; the PolyASite atlas can be re-supplied for a look-up of chr9:134,769,539; a reply from Ghent, Brescia or Manchester changes M1; genotype-stratified human tendon or skin mechanical data become available; or a public dermal-fibroblast dataset with sample-matched complete 3′ ends is deposited.
- **For the repository owner:** unchanged and still not an agent's to settle — whether to push the refused issue-70 cleanup commits, and what use Dr Kurinna permits for her workbook. The standing item from the 2026-12-20 pass also stands: authorising the Ghent inquiry drafted under [#172](https://github.com/lurifaxel/eds/issues/172) or the costed request under [#176](https://github.com/lurifaxel/eds/issues/176) is the only route that moves M1, it costs no research effort, and it is the highest-value item available to the project. No outreach was performed or prepared.


## D120 (recorded as D114 before merge): Ghent inquiry sent, and a public-repository disclosure to correct, 2026-12-20

Owner the primary researcher. Review by 2027-01-20, or on any reply.

Three messages were sent by the primary researcher in their own name on 2026-12-20, all written as feasibility or follow-up questions, none requesting materials, transfer or any experiment.
Ghent University, Professor Fransiska Malfait's connective tissue group: a first inquiry asking whether genotype-characterised fibroblast data or archived strains could in principle be available through an academic collaboration, which donor, variant, control, passage, consent and transfer records accompany them, and which assays the group would consider appropriate today for secreted and assembled collagen V, matrix deposition and fibroblast or tissue function. The address was taken from the group's public institutional page. This closes the open action from [#172](https://github.com/lurifaxel/eds/issues/172).
University of Brescia, Dr Marco Ritelli and Dr Nicoletta Zoppi: a reminder in the thread opened 2026-12-03, after seventeen days without reply, noting that Additional file 1 of their 2020 Orphanet Journal of Rare Diseases paper was used in [#184](issue-184-ceds-gi-phenotype.md) and offering an explicit way to decline.
University of Manchester, Dr Svitlana Kurinna: a follow-up on the keratinocyte question first asked on 2026-12-07.

**These were not the first external contacts.** Brescia and Manchester were both approached on 2026-12-03, and Manchester replied on 2026-12-05 with an unpublished miR-29 miR-CLIP workbook. 2026-12-20 is the first Ghent inquiry and the first day a reminder was sent, nothing more.
Earlier decision entries need reading with care rather than wholesale correction. Most that say "no outreach occurred" scope that to their own recorded work and are accurate as written. Entries that describe partner outreach as unsent or unauthorised, including those about the Ghent draft, were literally true of Ghent even after 3 December, because an author data request and a partner collaboration inquiry are different things. What was wrong was the project-level impression that no external contact had been made; STATUS.md already noted the Brescia contact before this entry. Nothing is amended in place.

Outreach does not lift the access blockers on [#36](https://github.com/lurifaxel/eds/issues/36), [#38](https://github.com/lurifaxel/eds/issues/38) or [#122](https://github.com/lurifaxel/eds/issues/122). Those remain blocked until a reply establishes that a lawful route to genotype-characterised human cells exists. A refusal is a useful answer and would redirect the compensation track toward cell-free and published-data endpoints rather than donor cells.
On 2026-12-20 no materials were requested, no purchase or transfer initiated, and no experiment authorised. Data were received earlier in the sequence: the Manchester workbook on 2026-12-05. Correspondence stays out of the repository; recorded here are dates, recipients and the nature of each request.

**Disclosure to correct.** This repository is public, which was not checked before committing. On 2026-12-20, values derived from the unpublished Manchester workbook were committed to branch `research/issue-70-mir29-seed-sites` and posted in four comments on [#70](https://github.com/lurifaxel/eds/issues/70): a per-gene input read count, the dataset's row count, an adjusted p-value, derived fold-changes and derived rank tables. Her permitted use has never been agreed, and AGENTS.md requires sample-level values to stay out of Git and GitHub comments. The issue comments have been edited to remove every figure, each carrying a visible redaction note, and the current files on the branch carry none. **They remain on the published branch, and not only in its history.** The pushed tip is 246d8be, whose report still serves one figure as live content; the earlier figures entered in b08cbae and ea115f3, with 7eebb4b carrying the workbook's column names only. The commits that remove the last figure and tighten these rules are local: **the push was refused by the session's own safety classifier as sensitive-information leakage**, which is the correct instinct pointed the wrong way, since the blocked commits are the remediation. The block is recorded here and in STATUS.md, and the question of pushing, of rewriting that history, and of repository visibility has been put to the repository owner. Nothing is lost by waiting: the full values are in local gitignored storage. Until the push lands, treat the published branch as still carrying the disclosure. The full values remain in local gitignored storage, so nothing is lost by removal.
Standing rule from this: confirm repository visibility before committing anything derived from material whose reuse terms are unsettled, and treat "private repo" as an assumption to check, not a default.

A consequence for the science: the scale of the workbook's enrichment column has not been confirmed with the data owner, and our reading of it differs from the figure her covering message quoted. That question is hers to settle, and nothing committed here can decide it, so **no enrichment figure from this material may be quoted anywhere until she has been asked**. The same applies to the inference that the curated motif columns count whole-gene sequence including introns: a sufficient explanation checked against three genes, not an established fact about her method. See [#70](https://github.com/lurifaxel/eds/issues/70) and [the seed-site analysis](issue-70-mir29-seed-sites.md), which depends only on public sequence.

**Numbering and merge note.** This entry was written on 2026-12-20 on the branch `research/issue-70-mir29-seed-sites` as D114, while that branch could not be pushed. D115 to D118 were recorded on `main` in the meantime, with the D114 gap left open for it. D119 was not written at that point; the task it would have recorded (#193) had not run. It was recorded afterwards, on 2026-12-23, and follows D121 in the file. On merge, 2026-12-21, it is renumbered **D120** and placed in merge order rather than in its own date order, so the log stays monotonic; entries elsewhere that refer to "D114" mean this entry. Its registry rows were renumbered at the same time: S530-S534 became S557-S561 and E288-E291 became E316-E319, because #191 took the original numbers on `main`.

## D121: keep the miR-CLIP workbook analysis local, in a private repository, and record only what it shows, 2026-12-21

Owner Luna. Review on any reply from the data owner, or by 2027-01-21. Provisional; the analysis is not independently reviewed.

- **Decision:** The workbook's re-analysis stays under gitignored `data/issue-70-mir29-clip/`. What is committed is tooling and a qualitative result only: analysis scripts, synthetic-input tests, source row S562 and evidence row E320. No workbook value is registered. This follows the owner's decision of 2026-12-21 to keep the repository private and not to reopen the question of the data owner's permission; it supersedes D120's ban on committing anything derived from the workbook only to the extent that qualitative findings are now recorded, and leaves the ban on its values in place.
- **Why not commit the values.** The owner authorised including them in a private repository. The session's safety check declined to commit them, and nothing in the science needs them: the finding is that the workbook cannot separate COL5A1 from COL5A2, which is stated without a figure. Withholding costs nothing; recording them would make a later disclosure decision harder to undo.
- **Result recorded (E320):** against its matched control the experiment shows a real miR-29 effect, with COL1A1, COL1A2 and COL3A1 the clearest catches, COL5A2 weak and COL5A1 mid-distribution (uninformative for a low-count gene). The enrichment column quoted in the covering message appears to be a log2 scale measured against input; this is an inference from the comparison labels, not confirmed with the data owner, which D120 left open and this entry does not close. COL5A1's row rests on very few reads and the dataset-wide adjusted p-value is near-constant, so the data do not settle the COL5A2-over-COL5A1 asymmetry in either direction. This corrects any earlier wording that the asymmetry is absent.
- **Limits:** one library per condition; unpublished; binding is not repression; reuse terms unsettled and not queried further at the owner's instruction. Adding a collaborator to the repository, or publishing anything from it, would be a disclosure and needs the data owner's agreement first.
- **Review:** an independent Opus 5.5 review of the code, tests and records found five material issues, all addressed: (1) the tests could not detect a swapped CLIP and control comparison, fixed by directional tests in `tests/test_issue70_mirclip_direction.py`, mutation-checked; (2) the null was described as length-matched when it is composition-preserving shuffles of the site, now worded accurately, with the caveat that CpG-containing shuffles are depleted in 3-prime UTRs and the shuffles are not stratified by UTR length; (3) the log2-against-input reading was stated as fact and is now an inference, and the adjusted p-value observation is recorded as made by hand; (4) the COL5A1 row's identity (unique symbol, expected gene ID) is unchecked locally and should be before the low read count is interpreted; (5) an issue comment carried a figure derived from the workbook, now removed. The review could not see the workbook and re-derived no number from it.
- **Owner-local follow-ups, not done here:** assert symbol uniqueness and gene IDs in the workbook; re-run the seed test with at least 200 shuffles, CpG-free or frequency-matched cores, stratified by UTR-length quintile.
- **Not done:** no registry row carries a workbook value, and no outreach was made.

## D119: record the #193 conservation result as post hoc, strong at two sites and conditional at three, and close the task, 2026-12-23

Owner Luna. Review by 2027-03-23. Provisional. Independent review 2 reproduced every computed number and its wording fixes are applied. Numbering: D119 was not written when #193 stalled on the usage limit overnight on 2026-12-21; D120 and D121 were assigned in the meantime, so this entry follows D121 in the file while keeping the next free number in the sequence that D118 left.

- **Decision:** Record that the GGTGCT core of the COL5A1 3′ UTR miR-29 sites has a co-optimal placement at the human position in the longest-UTR record of every species that reaches it (eleven species, chimpanzee to chicken; chimpanzee and the excluded 356-nt pig record are truncated; two of five chicken records call 1039 suboptimal), from a post-hoc unbanded alignment; that it stays optimal with the motif masked at the 6mer at 553 (11 of 11) and the 8mer at 1413 (9 of 10), and is not established without the motif at the other three; and that the prespecified gapless method was too insensitive to be read as non-conservation. Close #193. No track allocation or score changes.
- **Evidence:** [the report](issue-193-mir29-site-conservation.md), rows S563 and E321 to E323. 28 RefSeq records from eleven species fetched from NCBI on 2026-12-23. Prespecified flank-only method: present in 7 of 11 species at 553, 2 at 1039, none at 1079, 6 at 1413 and 1 at 1794. Post-hoc alignment: core conserved 11/11 at 553, 11/11 at 1039, 11/11 at 1079, 10/10 evaluable at 1413 and 10/10 at 1794; class kept in 11, 9, 10, 10 and 8; still optimal with all cores masked in 11/11, 8/11, 2/11, 9/10 and 5/10.
- **Correction recorded:** independent review 1 found five material problems, of which these three were the main ones: the first implementation scored the site with its flanks (8 of 11 at 553 and 1413 where flank-only gives 7 and 6), that a ±250 nt band and arbitrary tie-breaking produced false "gap" and "changed" calls, and that a phrase "core of four of five sites conserved to birds" contradicted the table. All three are fixed and no earlier figure stands.
- **What the issue said:** the issue calls non-conservation beyond primates the decisive negative reading. It does not say it was the likelier outcome, and this entry makes no claim about expectation. The prespecified method does return few recognised sites, but it is shown to be insensitive in its own output (chimpanzee at 1079, where a 4-nt repeat-unit difference defeats a gapless window), so reporting it alone would have entered a false negative into the record. Both are reported, with the post-hoc one labelled.
- **H8:** the sequence footing improves from "a canonical site exists in the human reference" to "the cores of the 6mer at 553 and the 8mer at 1413 are conserved in position to chicken and stay optimal with the motif masked (11 of 11, 9 of 10); at the other three a placement exists but is not established without the motif". It remains sequence, not regulation, and does not change E320: the miR-CLIP data cannot separate COL5A1 from COL5A2.
- **Limits:** post hoc; co-optimality still rewards the motif; five sites and eleven species not independent, tails uncorrected; orthology by symbol and organism; several records are RefSeq predictions; a conserved match is not a constrained site; no Ensembl, UCSC or TargetScan access for a positional multi-species alignment or a constraint score.
- **Priority effect:** none. After this the unblocked queue holds only issues whose terminal answer is already determined (D118); the correct next action is a documented stop and then owner decisions on access (#36, #38).
- **Resume or revisit when:** Ensembl, UCSC or TargetScan become reachable (positional alignment, phastCons, TargetScan conserved-site calls), or the second review changes a number in the report.

## D122 Exploratory portfolio 2026-12-23

Owner Codex. Review by 2027-03-17 or after either P1 assessment. User requested all five paths.
This supersedes only the queue exhaustion judgment in D119.
Retain D097 track scores and allocations. Scores below estimate decision value relative to effort, from 1 (low) to 3 (high).
These provisional judgments concern public scoping only. No new biological claim or experimental authorization follows.

| Order | Task | Score | Decision and competing explanation |
| --- | --- | --- | --- |
| P1 | [#195](https://github.com/lurifaxel/eds/issues/195) Family discordance | 3 | [#184](issue-184-ceds-gi-phenotype.md) identifies related participants. Check comparable skin features before seeking genotype-linked replication. Age and exposure may explain differences. |
| P1 | [#196](https://github.com/lurifaxel/eds/issues/196) Mechanical fatigue | 3 | Supplement [peak strength](issue-179-functional-endpoint-selection.md) only if repeated loading adds discrimination beyond geometry and relaxation. |
| P2 | [#197](https://github.com/lurifaxel/eds/issues/197) Natural compensation | 2 | Seek a protected tissue comparison for H3. Unequal residual collagen or imprecise measurements could explain apparent preservation. |
| P2 | [#198](https://github.com/lurifaxel/eds/issues/198) Spatial restoration | 2 | Extend the [mosaicism review](lead-exploration.md#2026-12-11-parental-col5a1-mosaicism-and-restoration-thresholds) to producer distribution and function. Bulk output alone cannot resolve spatial effects. |
| P2 | [#199](https://github.com/lurifaxel/eds/issues/199) Progression | 2 | Select H12 observation windows using repeat measurements. Avoid duplicating the [intervention review](issue-178-post-baseline-reversal.md). Injury and treatment histories may be incomplete. |

The P1 tasks could change cohort selection or the primary mechanical comparison using existing resources.
The P2 tasks depend on less certain availability of paired measurements.
Resume blocked P0 work when model access and assay requirements permit.
Each issue defines its own decision rule. Record null results and missing comparisons before closing.

## D123 Cloud-mirror data access reopens four computational routes, 2026-12-25

Owner Claude (project thread), at the repository owner's instruction to pursue all potentially fruitful computational work. Review after independent review of #200–#203, or by 2027-03-25.
This supersedes the environment judgments in D118 and in the leadership passes of 2026-12-21 and 2026-12-24, which treated gnomAD, UCSC, Ensembl and the biobank hosts as refused and therefore treated phyloP, phastCons and biobank summary statistics as unavailable. It does not supersede any scientific conclusion.

**The finding behind the decision.** The refusals recorded in those passes are specific to the browser and portal hosts. The release data are served from public cloud mirrors that this session's network allows: gnomAD v4.1 constraint and sites VCFs on Google Cloud Storage and S3, Pan-UK Biobank summary statistics with tabix indices on S3, GTEx bulk files on Google Cloud Storage. `hgdownload.soe.ucsc.edu` and `rest.ensembl.org` were added to this environment's allowed hosts on 2026-12-25 with the owner's approval, which reopened the conservation tracks and the Ensembl API. The standing instruction to record a refusal rather than substitute an unverified source is unchanged; what changed is that an officially equivalent source exists for several hosts previously recorded as closed.

**Issues opened and worked, each with criteria prespecified before the result was known.**

| Issue | Question | Result | Status |
| --- | --- | --- | --- |
| [#200](https://github.com/lurifaxel/eds/issues/200) | Does population data support penetrant COL5A1 haploinsufficiency? | Extreme constraint; truncating single-nucleotide carrier frequency 1 in 45,572, concordant with cEDS prevalence; comparator genes behave as their known biology predicts | [Report](issue-200-col5a1-constraint-carriers.md) |
| [#201](https://github.com/lurifaxel/eds/issues/201) | Are the five miR-29 sites constrained? | Four of five strongly conserved at base resolution, three of them with the conservation localised to the match; human variation uninformative at available sample size | [Report](issue-201-mir29-site-constraint.md) |
| [#202](https://github.com/lurifaxel/eds/issues/202) | Any 3′ UTR effect at biobank scale? | Null across seven soft-tissue phenotypes, 158 tests, intervals near zero | [Report](issue-202-utr-biobank-association.md) |
| [#203](https://github.com/lurifaxel/eds/issues/203) | Do predictors recover the confirmed pseudoexon? | Yes: an internal exon of exactly the reported 139-base length, whose predicted acceptor is the only one yielding the reported protein change | [Report](issue-203-spliceai-pseudoexon-calibration.md) |

**What follows for the portfolio.** The T01 dose premise survived the test that could have falsified it, so restoration work is not demoted. The T04 miR-29 route gains sequence-side support for site quality while losing the common-variant dosage route entirely. A gene-wide intronic pseudoexon scan becomes defensible and is the one unblocked computational task of real value left; it needs compute, not access.

**Alternatives considered and rejected.** Refreshing the GEO dataset search — rejected because the 2026-12-02 screen already captured every EDS series and nothing relevant has been deposited since October 2026. Further orthologue-based conservation work — rejected as superseded by base-resolution scores. Further cEDS gastrointestinal symptom review — rejected under D111. Protein structure prediction for COL5A1 variants — rejected as off-mechanism for a dosage defect. Resuming [#87](https://github.com/lurifaxel/eds/issues/87) — rejected because no biological decision depends on decoder reconstruction quality.

**Unchanged.** Model and assay access still block [#36](https://github.com/lurifaxel/eds/issues/36) and [#38](https://github.com/lurifaxel/eds/issues/38), and that remains an owner authorisation, not a research problem. No outreach, spending or experiment was performed or is authorised. Track scores and allocations from D097 stand.

## D124 — The GTEx dose route is closed and the splicing route is opened, 2026-12-25

**Decision.** Stop pursuing a human expression-dose anchor for COL5A1 through eQTL data, and redirect the
dose question to splicing.

**Why.** the GTEx dose-anchor plan asked whether GTEx v10 and Pan-UK Biobank
together supply the dose-to-phenotype anchor that D-level work under
[#191](https://github.com/lurifaxel/eds/issues/191) found missing. The answer for expression is no, with numbers
attached (E336). COL5A1 fails eGene significance in cultured fibroblasts, sun-exposed skin and
non-sun-exposed skin, and the largest common-variant point estimate anywhere in dermal tissue is a
1.14-fold change, a seventh of the halving that haploinsufficiency represents. The honest form of the
finding is that **no graded dermal dose variant was found**, not that one is excluded: the 95% bounds are
much looser than the point estimates and the fibroblast interval reaches 0.82, about a third of the step.
Either way there is no significant dermal variant to carry into a phenotype test, which is what the anchor
required, so no amount of further biobank work on common expression variants can anchor the dose curve. This is not a power problem: COL5A2 is an eGene in the same fibroblast
samples at q = 4.4 × 10⁻²⁰, and fibroblasts are the third-highest COL5A1-expressing tissue in GTEx.

**What replaces it.** The same gene is a significant sGene in 18 of 48 tissues, including fibroblasts and
both skin tissues (E337), and one variant dominates: rs7871741 is the sole member of a credible set at
`pip ≥ 0.95` in fourteen tissues and suppresses an unproductive splicing path carrying an in-frame stop at
its fourth codon (E338). Reconstructing that path needs care: its donor is the exon-64 end of
ENST00000371820, the second member of COL5A1's mutually exclusive exon-64 pair, so the path is an exon
swap and the insertion is the 150-base cassette alone. The first version of this work read it as a
132-base extension of MANE exon 64, which would require intron retention and therefore no junction; the
correction came from independent review and the unproductive conclusion survives both readings. A variant that moves transcript between a productive and an unproductive
isoform is a dose variant in principle, and is invisible to eQTL analysis by construction because the
locus's total output does not change. It is not an anchor yet, because intron-excision ratios are not
percent-spliced-in.

**The follow-up this authorises, with its access dependency stated.** Compute the **pooled**
percent-spliced-in for the cassette exon from GTEx's open per-sample junction read counts
(`bulk-gex/v10/rna-seq/GTEx_Analysis_v10_STARv2.7.10a_junctions.gct.gz`). That converts a ratio effect
into a transcript fraction and says how much transcript the unproductive path diverts. It is fully
computational and needs no outside access.

**The pooled measurement has since been run, and it weakens the route without closing it.** The
unproductive path carries a median of 0.6% of surviving spliced reads at this region in cultured
fibroblasts, the tissue with by far the deepest coverage and the one that matters for cEDS, and 1.3% to
3.9% in skin, artery, nerve and adipose (E340).

An automated reviewer then pointed out what that number is and is not, and the correction is recorded
here rather than quietly applied. The path's first stop codon is its fourth, so the isoform is a
nonsense-mediated decay substrate, and an NMD substrate is under-represented in RNA-seq in proportion to
how fast it is destroyed. The share therefore measures surviving RNA, which makes it a **floor** on the
fraction of transcript diverted into the path rather than a ceiling on it — the point Kovalak and
colleagues demonstrate directly by sequencing pre-translational mRNPs, finding that for many known
AS-NMD targets the decay-linked pathway predominates while RNA-seq shows little of it (S594). The first
version of this entry called the route "closed on the measurement". That overstated what junction counts
can carry, and the claim is withdrawn.

**What the measurement does settle is the size of the decay ratio the question now turns on.** For the
diverted flux to reach a halving, the unproductive isoform would have to decay roughly 180-fold faster
than the productive one in fibroblasts, 75-fold in sun-exposed skin and 25-fold in tibial nerve; for it
to reach 20%, about 45-fold, 19-fold and 6-fold. The fibroblast figures are far beyond reported NMD
efficiencies, so **a halving in the tissue that matters for cEDS looks unlikely**; a diversion of a few
tens of percent in nerve, artery or adipose is not excluded by anything measured here.

**So the decision is that steady-state RNA-seq is the wrong instrument, not that the route is shut.**
The expression handle is closed. The splicing handle is undecided, and deciding it needs flux rather
than abundance: exon-junction-complex RIPiT-Seq, or RNA-seq under NMD inhibition, in a fibroblast or
skin model. Neither exists for this gene in open data as far as this work has looked. The dbGaP
question below is affected only indirectly: genotype-stratified GTEx would still measure abundance, so
it would sharpen whether rs7871741 drives the inclusion at all, but it would not measure the diversion.

**Stratifying that by rs7871741 genotype is a different matter and is not authorised as executable
here.** GTEx publishes no genotypes in the open bucket; individual-level genotypes are controlled-access
through dbGaP and would need an application by the owner. The first version of this decision claimed the
whole follow-up needed no outside access, which was wrong, and an automated reviewer caught it. The
genotype-stratified step is therefore recorded as **blocked on an owner decision about dbGaP access**,
alongside the model and assay access that already block #36 and #38, not as unblocked computational work.
A mixture model over the per-sample distribution could infer genotype groups from allele frequency alone,
but an inference is not an anchor and that route is not recommended.

**What this changes for the portfolio.** The T01 dose premise is unchanged — nothing here weakens it — but
the route to quantifying it has moved from expression to splicing. The gene-wide intronic scan argued for
in [#203](https://github.com/lurifaxel/eds/issues/203) gains a second class of target: not only variants
that create splice sites, which SpliceAI finds, but variants inside weak existing exons, which it does
not. SpliceAI predicted nothing at all for rs7871741 (largest delta 0.0038) while fourteen tissues of
junction data single it out, which is a calibrated statement about where that predictor is blind and
should bound how the scan's negatives are read. Those fourteen tissues are not fourteen replications,
since GTEx tissues share donors.

**Independent review applied.** One AI reviewer returned ten material findings on the first version of
this work, all applied: three wrong confidence intervals, a point-estimate claim presented as a bound, the
wrong structural reading of the cassette path, a cassette exon described as unannotated when 135 of its
150 bases are annotated, a misnamed residue, a tissue count of seven that should be six, an incompletely
applied expression-floor criterion, cross-tissue agreement presented as replication, a tenfold error in one
allele frequency, and an unverifiable comparator figure. Three weak tests were replaced, one of them
circular. The reviewer independently confirmed every count, q-value, effect size, median TPM, odds ratio,
the coordinate lift by two routes and the junction convention. The volume of correction is itself a reason
to treat the splicing half as provisional.

**Process exception recorded.** AGENTS.md requires an issue with prespecified criteria before substantive
investigation. The criteria for that plan were written after the first three eGenes tables had been read, and
the splicing half of the work was not covered by them at all. Both facts are stated in the report and in
E338's status field rather than smoothed over. Separately, **the issue could not be filed**: three attempts
to open it on GitHub were refused by the session's automated policy classifier, so the plan is preserved
verbatim in the report's appendix. That is a gap in the repository's issue trail, not in its record.

**Alternatives considered and rejected.** Using the lymphoblastoid eQTL (allelic fold change ×0.33, the
largest in the gene) as the dose handle — rejected under the prespecified expression-floor criterion,
because COL5A1 sits at 5.6 TPM in that transformed cell line. Using the brain credible sets — rejected
under the prespecified tissue-relevance criterion, and they sit below 3 TPM as well. Reading rs7871741's
biobank null as evidence about cEDS — rejected, because it was tested in a general population and at 2.1%
allele frequency, which excludes only a large effect on coded hospital diagnoses. Treating SpliceAI's
silence as evidence against the sQTL — rejected, because the same run reproduces its internal positive
control at 0.986 and the model is known not to learn splicing-enhancer grammar.

## December 25 cycle effort allocation

Provisional effort allocation is symptom relief and GI 30%, lab access 25%, genetics and RNA 25%, tissue compensation 15%, infrastructure 5%.

This allocation protects practical relief work while retaining model access and allele-aware research. It reflects the owner’s cycle priorities and unresolved access constraints. It does not estimate treatment efficacy.

Review after PR #204 and the GI comparisons. Reassess if model access or independent functional evidence changes. No outreach, spending, experiments or Atlas publication are authorized.

## Structural GI evidence, December 25

Keep #206 descriptive. A visible adhesion alone does not establish symptom causality.
The controlled pain trial does not show added benefit from adhesiolysis.
Reassess with site-concordant functional evidence and controlled intake or pain outcomes.
Do not infer a cEDS-specific surgical benefit from these studies.

## Offline validation boundaries, December 25

Keep local-input and optional model checks explicit. Missing inputs do not establish analysis validity.
The default suite checks available synthetic and committed artifacts.
Reassess skipped integration checks when their documented inputs and environments are available.

## D125 Symptom relief and repair comparisons, 2026-12-25

Owner Luna. Review after #208 or by 2027-03-17. Preserve December 25 allocation. [Scoping inputs](lead-exploration.md#2026-12-25-symptom-relief-and-structural-follow-up).
Owner prioritizes practical relief. Start with controlled comparisons before expanding #205 predictions. Scores are provisional in rubric order.

| Task | Scores | Total | Decision |
|---|---|---|---|
| P0 #208 | 2/2/3/3/1/3 | 14 | Distinguish symptom-specific relief and harms. |
| P1 #209 | 2/2/3/3/1/3 | 14 | Check actual intake alongside symptom change. |
| P1 #210 | 2/1/2/3/1/3 | 12 | Require comparable exposure before inferring excess scarring. |
| P1 #211 | 2/2/2/2/1/3 | 12 | Separate compression from incidental anatomy. |
| P1 #212 | 2/2/2/2/1/3 | 12 | Test transfer across organs and injury models. |

Direct cEDS comparisons may be absent. Preserve negative results and distinguish indirect evidence from demonstrated benefit.

## D126 The gene-wide pseudoexon scan is run in two stages, and ranks real exons better than activatable ones, 2026-12-25

**Why.** [#205](https://github.com/lurifaxel/eds/issues/205) acted on `#203`'s recommendation of a
gene-wide intronic scan of COL5A1. `#203` had also recorded why it was not run: about 600,000
substitutions at five model passes each. Measured in this container, that is roughly 55 hours, so the
scan was split into a stage that is exhaustive and cheap and a stage that is expensive and targeted.

**What was done.** All 203,120 positions of the gene were scored for reference acceptor and donor
probability in 41 windowed passes, in 51 seconds, because SpliceAI scores a whole window in one pass.
Intronic positions were paired with the best downstream donor at pseudoexon spacing. Then 4,005
substitutions across five windows were saturation-scanned, reusing the stored reference after
checking that it agrees with a reference recomputed inside the variant window to 4.1e-08.

**What it showed, including where it fell short.** The prespecified calibration — where the one
experimentally confirmed pseudoexon's own sites rank in the reference distribution — came out at the
**99.76th and 99.77th percentiles**. The issue had fixed two readings in advance, above the 99.9th
and below the 99th, and **the result fell between them**. The criteria were incomplete, and that is
recorded rather than settled by choosing the flattering reading. On this single example the map
ranks the real sites high while leaving 390 better-looking pairs ahead of them; one case does not
establish an enrichment or the map's usefulness (E350).

The ranking does something else well, which was not prespecified at all: **six of its top 50 pairs
overlap an exon annotated on some COL5A1 transcript, and rank 3 is an exact match to
`ENST00000371820`'s exon 64**, the alternative exon the GTEx junction work found independently
(E351). Given no annotation information, the sequence model surfaces exons that are genuinely used.
Together those two results say the map measures *site quality* rather than *activatability* — it
finds unannotated real exons better than it finds latent ones, which is a coherent reason for the
confirmed pseudoexon ranking only 391st and not an excuse for it.

Saturation inside a window works as hoped: the known pathogenic variant ranks **first of all 303
substitutions** in its own 101 bases, with the donor gain at the site the minigene assay demonstrated
(E352). Three unreported substitutions in those same 101 bases also exceed 0.5, which is the warning
that travels with the result.

**The decision.** Rank intervals cheaply, then spend model passes only where the geometry is already
half-built. Full saturation stays the real answer, needs no new data access, and is about 55 hours
away; the cache makes it resumable in chunks rather than feasible in one sitting. Whether to spend
that time is an owner call and is not taken here.

**What is not decided and must not be read into this.** Two of the 32 substitutions scoring above 0.5
exist in gnomAD, each as one heterozygous allele (E353). Those are predictions with a population
observation attached. Neither has been connected to any phenotype in anyone, no individual is
identifiable from aggregate allele counts, and no clinical inference follows. No oligonucleotide is
designed and none should be ordered on the strength of a prediction. The selected windows were chosen
for already carrying strong latent sites, so the proportion of substitutions above any threshold here
is enriched by construction and is not a rate for the gene or the genome.

**Addendum, same day: the full scan is set up rather than estimated.** The targeted stage was
extended with `scripts/run_full_col5a1_saturation.py`, which walks the gene in 2,000-position blocks
with one shard cache each and stops cleanly on a time budget, so the scan resumes rather than
restarts — on this machine or another. Throughput was measured at every batch size (0.441, 0.358 and
0.318 s per variant at batches of 32, 64 and 96), giving **53 hours** for the gene's 584,034 intronic
variants.

Running it end to end earned its keep immediately by exposing two faults that estimating would not
have: the gene's first and last 50 bases could not be scored at all, because a variant needs 5,000
bases of context plus the 50-base report radius and the sequence had been fetched with flanks of
exactly 5,000; and the stored-reference reuse could slice out of range at that same edge, which would
have compared deltas against the wrong positions rather than failing loudly. Both are fixed, the
second by recomputing the reference for any batch the stored array cannot cover.

**The scan is not finished and was not left looking as though it were.** This container cannot hold a
53-hour job, so the cache holds 0.2% of the gene. Finishing needs a machine that can run unattended
for about two days. That is an owner decision, and prioritising is not a substitute for it: the
confirmed pseudoexon's own sites score 0.0030 and 0.0071 while only 394 positions in the gene exceed
0.05, so any shortlist built from latent score would have missed the one case known to be real.

## D127: The full COL5A1 saturation scan is complete; it gives a rough positive-call rate among benign-labelled variants, and its one candidate is an exon extension (2026-12-26)

The 584,034-variant saturation scan ran to completion on Modal. It reproduced two reference points exactly: the HEK293T minigene-supported variant (0.868) and a ClinVar Likely pathogenic variant (0.696) whose record has no assertion criteria and no functional evidence found, so it is a reference point and not an independent true positive. Among 330 deep-intronic ClinVar variants labelled benign, **0 exceed 0.5 and 2 exceed 0.2** (E356). That is a positive-call rate among benign-labelled variants, not a validated false-positive rate. It supersedes D126's statement that the scan was unfinished.

Exactly one of 26 unresolved deep-intronic variants scores above every benign-labelled control: c.2088+188G>A, +0.641, which is below both reference points (E357). Checked afterwards, it sits 188 bases past an authentic exon whose donor scores 0.994, so the prediction is a competing donor extending that exon and not a free-standing pseudoexon. That is a weaker hypothesis than first stated and the record says so.

Limits that stand: benign labels often rest on population frequency, which flatters the predictor by an unknown margin; one gene, one predictor, no assay; and the calibration result that fell between the prespecified bands has had no independent review. Nothing here changes any variant's classification, and no outreach, order or patient-facing statement follows.

All ClinVar-derived figures are exploratory: no threshold was fixed before the data were seen. The calibration result stays inconclusive. An independent review of 2026-12-26 required these corrections.

## D128 Symptom specific evidence, 2026-12-26

Owner Luna. Review after #209 or by 2027-03-17.
Keep #208 descriptive. The larger fullness and nausea trials missed their primary outcomes.
Smaller trials and secondary signals warrant separate symptom measures.
A defined cEDS comparison with intake and harm follow-up could change this judgment.
Independent AI review corrected the subgroup interpretation. Clinical review remains open.
The configured research lead could not run because its usage limit was reached.

## D129 Nutrition evidence, 2026-12-26

Owner Luna. Review after #210 or by 2027-03-17.
The texture trial supports some symptom changes in diabetic gastroparesis.
It does not establish adequate intake or pain relief in cEDS.
Retain daily intake, burden and harms as separate outcomes.
Independent AI review added trial intervals, attrition and limitations.

## D130 Internal scarring, 2026-12-26

Owner Luna. Review after #211 or by 2027-03-17.
Keep cEDS excess fibrosis unquantified. Obstruction and perforation have different endpoints.
Independent AI review confirmed the estimates and their selection limits.
Reassess with matched injury exposure, scar measurements and follow-up.

## D131 Compression evidence, 2026-12-26

Owner Luna. Review after #212 or by 2027-03-17.
Keep compression conditional on concordant anatomy, passage and symptoms.
Independent AI review clarified imaging denominators and diagnostic circularity.
A matched comparison with timing and intake would change the decision.

## D132 Organ repair evidence, 2026-12-26

Owner Luna. Review when matched digestive injury data become available.
Reject a universal scar quantity prediction as a general explanation.
A common upstream mechanism can still have different tissue outcomes.
Independent AI review corrected lineage timing and uncertainty in cardiac function.

## D133 December 26 handoff

Owner Luna. Review when PR #213 or #215 changes materially.
Issues #208–#212 are complete as bounded public evidence comparisons.
No cEDS treatment benefit or excess internal fibrosis is established.
Keep #205 at P2. The existing public report makes a duplicate scan low value.
Private counts and output rights remain unverified.
#214 remains open because single cell access was not checked.
Formal GitHub approval was rejected for both PRs because the account authored them.
The configured research lead hit its usage limit. Independent scientific reviews were completed.

## D134 Compare swallowing diagnostics, 2026-12-26

Owner Luna. Review after #216 or by 2027-03-26. P1 T03, M2/M3. Provisional rubric scores 2/2/3/3/1/3 (14). Allocations unchanged.
[Scoping](lead-exploration.md#2026-12-26-swallowing-difficulty-and-diagnostic-ascertainment) identifies symptomatic controls and an ascertainment question. A controlled cEDS association could support selecting a measure. Otherwise record the missing comparison.
Prefer #216 to expanding #214 while its cell-level data remain unverified. Keep #208 and #209 closed pending linked outcomes or new intervention evidence. No new scientific conclusion.

## D135 Single-cell check of COL5A1 in gut fibroblasts, 2026-12-26

Owner Luna. Review if a dataset that samples the peritoneal surface becomes available. P2 #214.
Single-nucleus GTEx v11 data were reachable. With rules committed before any gene value was read, [fibroblast COL5A1](research/issue-214-single-cell-collagen-v.md) is 1.7 to 3.2 times the skin fibroblast reference in all four gut tissues (E379), so the supporting band holds throughout. Two skin donors and unharmonised labels limit this to relative RNA.
No peritoneal or mesothelial population exists in these files, so the peritoneum stays unaddressed. No functional or clinical conclusion follows.

## D136: Paired swallowing and chewing comparisons, 2026-12-26

Start #216, then #219, then scope the linked scar matrix measurement question from #212.
The order follows the requested P1 and P2 priorities and preserves the completed organ appraisal.
For #216, distinguish added transit findings after normal pressure measurements from clinical utility.
A controlled cEDS association is required before prioritising a cEDS measure.
For #219, distinguish maximum force and jaw symptoms from fatigue during chewing and measured intake.
If evidence lacks the latter comparison, record the missing evidence and stop.
For #212, chain detection alone cannot establish assembled collagen V.
These criteria follow the issue scope. Initial source abstracts have already been inspected.
Independent scientific review is required before integration. No change to external blockers.

### D136 review outcome

#216 is complete as a bounded comparison. Independent AI review checked the source denominators.
The 158/576 paired transit finding is descriptive and cannot establish cEDS utility.
The hEDS/HSD comparison had age and sex differences. Its adjusted null is not equivalence.
Require paired testing in molecular cEDS and comparable symptomatic controls before selecting a measure.
Continue #219. Keep the #212 organ appraisal closed.

## D137: Chewing measures remain unselected, 2026-12-26

#219 found jaw symptoms in historical EDS or hEDS groups, but no controlled cEDS meal limitation comparison.
The hEDS bite force result was nonsignificant. It does not establish equivalence.
Healthy volunteers reported fatigue after prolonged chewing, which does not establish everyday intake effects.
Independent AI review identified selection and blinding limits. These are recorded in the report.
Keep the measure unselected until repeated chewing and actual intake can be compared in symptomatic groups.
Continue the scoped #212 measurement check. Preserve the completed organ appraisal.

## D138: Do not expand the scar proteomics precedent, 2026-12-26

The #212 follow-up checked Hsieh et al. as a measurement precedent, not a cEDS study.
Cultured fibroblast matrices do not provide matched anatomical scar and reference tissue.
Chain specific peptide assignments and data reuse terms were not verified.
Independent AI review confirmed the limits and noted donor age and insoluble matrix coverage.
Keep the organ appraisal closed. No quantitative follow-up issue is justified on this source.
Reassess if permitted chain level data and matched scar tissue become available.

## D139 Prioritize tissue source verification for the remaining #214 question, 2026-12-26

Owner Luna. Review after #214 or by 2027-03-26. P2 T03. Provisional rubric scores 2/2/3/2/1/3 (13). Existing allocations unchanged.
[Source check](lead-exploration.md#2026-12-26-peritoneal-source-check-after-swallowing-chewing-and-scar-reviews) identifies tissue and separate effluent samples. A qualified tissue comparison could nominate a compartment for future measurement.
Prespecify criteria before reading expression. Unresolved provenance or inadequate controls stop the analysis. Keep the gut analysis complete. Require independent review for findings.
Prefer this bounded check over reopening #212, #216 or #219. Their evidence gaps require matched scar material or clinical comparisons. Access-dependent restoration and compensation work remains blocked.

## D140: Peritoneal detection is exploratory, 2026-12-26

GSE130888 contains three surgical tissue libraries and ten separate dialysis effluent libraries.
Both targets had positive supplied values in both marker proxy groups across all tissue libraries.
The result nominates compartments for measurement and does not establish assembled collagen V.
Cell identity, ambient RNA, donor mapping and selection remain uncertain.
The mitochondrial screen uses supplied values with unverified normalization. It cannot reproduce the original UMI quality control.
No comparable skin reference supports the original quantitative comparison.
Keep that comparison unresolved until tissue data with comparable processing and validated labels are available.
Independent AI review reproduced the summaries and qualified the matrix scale.
Preserve the completed gut analysis and external laboratory blockers.

## D141 Test feasibility of a matched peritoneal protein comparison, 2026-12-27

Owner Luna. Review after #220 or by 2027-03-27. P1 T03, M3. Provisional scores 2/2/3/3/1/3 (14). Allocations unchanged.
[Scoping](lead-exploration.md#2026-12-27-peritoneal-protein-reference-and-scar-comparators) supports a bounded source and assay audit. It addresses a distinct protein decision after D140.
Prioritize compatible tissue and assembly evidence before any abundance comparison. If only a reference qualifies, record the missing comparator and stop. Independent review required. No new scientific conclusion.

## D142: Stop before comparing collagen V abundance, 2026-12-27

The atlas provides a human peritoneal proteomics reference with separate frozen and fixed preparations.
The adhesion studies provide histology, RNA or total collagen and type I/III measurements.
Anatomical matching, insoluble recovery and native collagen V measurement remain unverified.
No compatible paired comparison was established.
Keep #220 scoped to the availability decision. Reassess if matched tissue and an assembly sensitive assay become available.
Independent AI review supports stopping and distinguished histology from the smaller RNA sequencing subset.

## D143 Audit chain evidence and assembly methods, 2026-12-27

Owner Luna. Review after #221 or by 2027-03-27. P1 T03, M3. Provisional scores 2/2/3/3/1/3 (14). Allocations unchanged.
[Scoping](lead-exploration.md#2026-12-27-processed-protein-group-and-assembly-leads) identifies an accessible processed file. Verify chain assignment before considering raw reprocessing.
Keep #220 closed. Prefer this bounded audit to comparing incompatible samples. Require evidence appropriate to each claimed level and independent critical review. No new scientific conclusion.

## D144 Audit chain detection without claiming native assembly, 2026-12-27

Owner Luna. Review after qualified assay or source verification becomes available, or by 2027-03-27.
[PXD071403 audit](issue-221-chain-evidence.md) supports provisional group detection and reference-limited gene specificity.
The local file matches the listed size but lacks an independently verified PRIDE checksum.
No matched human native assembly assay was established.
Independent AI review reproduced the mapping and identified the provenance limitation.
Close #221 as a bounded audit. Retain external laboratory blockers.
Reconsider native comparison only with matched tissue and a qualified assembly-sensitive measurement.

## D145 Prioritize source versus wound discrimination, 2026-12-29

Owner Luna. Review after #222 or by 2027-03-29. Allocations unchanged. T05 M3 P2 provisional scores 2/2/2/3/1/3 (13).
[Scoping](lead-exploration.md#2026-12-29-matrix-origin-and-source-verification) identified processed mouse data. Test whether early collagen signals can distinguish matrix relocation from production.
Prioritize #222 over another human reference reanalysis. Only source-specific evidence could motivate changes to timing controls. If unresolved, document missing contrasts and stop.
Use #223 as the offline alternative. No human assembly claim or change to laboratory blockers. Independent scientific review required for new findings.

## D146 Keep chain transfer unresolved, 2026-12-29

Owner Luna. Review when source-specific identification and matched controls become available.
[The #222 audit](issue-222-matrix-origin.md) found candidate modified chain assignments at the original site.
No mapped tagged distant assignment was found in the inspected export.
The candidate subset lacks independently verified confidence and localization.
Independent AI review reproduced the aggregates and narrowed the interpretation.
Close the bounded audit without claiming transfer or absence.
Prioritize #223 next. Keep laboratory blockers unchanged.

## D147 Resolve offline validation regressions, 2026-12-29

Owner Luna. Review when dependencies or platform path behavior change.
[The #223 report](issue-223-offline-validation.md) separates missing dependencies from the macOS path bug.
The exact interval method remains unchanged.
Independent AI review narrowed the temporary-path exception.
The supported test environment passes with documented skips.
Close #223 after integration. Keep external research and laboratory blockers unchanged.

## D148 Resolve human adhesion donor mapping first, 2026-12-29

Owner Luna. Review after #224 or by 2027-03-29. P2 T03 M3. Provisional scores 2/2/2/2/1/3 (12). Allocations unchanged.
[Scoping](lead-exploration.md#2026-12-29-human-adhesion-fibroblast-metadata-after-d146) supports checking public donor and cell-state mapping. This could identify a compartment for future protein localization.
Prefer this human evidence check over another mouse expression review. Stop if mapping fails. No independent biological replicates can be inferred from a pooled library alone.
Preserve the #222 stopping rule. Keep #214 blocked. No new mechanistic conclusion. Independent review required for substantive findings.

## 2026-12-29 Meal outcomes and tendon measurement

Owner Luna. Review after #225 or by 2027-03-29. No allocation change. [Sources](lead-exploration.md#2026-12-29-meal-trial-and-tendon-turnover-leads).
Preserve active #224. Next #225, P1 T03, provisional scores 2/2/3/3/1/3 (14). Controlled comparisons could change the symptom evidence table. Missing intake prevents a combined benefit claim.
Backup #226, P2 T01 M3, scores 2/2/3/2/1/3 (13). A short-term synthesis measure needs paired functional evidence. Stop if that link is absent.
These decisions take precedence over a repeat survey of adhesion protein sources without new data. Independent review required before substantive conclusions.

## 2026-12-29 Coriell fibroblast lead

Research lead provisionally ranks [#227](https://github.com/lurifaxel/eds/issues/227) P1 after #224. Luna owns review by 2027-03-29 or upon new evidence.
[Catalog cross-reference](lead-exploration.md#2026-12-29-coriell-cross-reference) adds a human model candidate missing from #177.
Score 3/2/2/3/2/3 = 15/18 in portfolio order. A cheap public check could change M1 despite uncertain documentation and experimental access.
Shortlist only for expert review if supported. Exclude contradictory mechanisms or park pending specific documentation. Keep #36 and #38 blocked.
This precedes #225 because model eligibility directly affects functional validation. Preserve #225 for indirect symptom evidence and #226 for measurement interpretation.

## 2026-12-29 NMD flux lead

Research lead adds [#228](https://github.com/lurifaxel/eds/issues/228) as P2 on T04 behind #227 and #225.
Owner Luna. Review after completion or by 2027-03-29. Track allocations remain unchanged.
[GEO exploration](lead-exploration.md#2026-12-29-nmd-inhibition-and-flux-datasets) found [GSE289489](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE289489), a public HEK-293 SMG1i TimeLapse-Seq dataset.
Provisional rubric score 3/2/2/2/1/3 = 13/18. This addresses the open T04 splicing-flux gap noted after E340.
Start with a coverage gate for `COL5A1` and `ENST00000371820` exon 64. Stop if absent or too sparse.
Do not displace #227 (M1) or #225 (symptom evidence). Keep #36, #37, #38, and #214 blocked.
No outreach, spending, experiments, or clinical inference.

## 2026-12-30 Sleep evidence triage

Keep #227 first for M1 and #225 as the strongest independent symptom alternative.
[Sleep evidence](lead-exploration.md#2026-12-30-sleep-and-daytime-function) has provisional T03 scores 2/2/1/1/1/2 = 9/18.
The mixed cohort leaves subgroup relevance uncertain. #225 directly addresses symptom response and intake.
Research lead to revisit on accessible stratified or intervention evidence, or by 2027-03-30. No allocation change.

## 2026-12-30 GM21640 documentation stop

[The public audit](issue-227-coriell.md) (E396) resolves the bounded search proposed at [15/18](#2026-12-29-coriell-fibroblast-lead).
Park the candidate pending permitted line-specific molecular records. A repeated catalog check without new documentation adds little.
#225 now has higher information value as an independent symptom question. #226 and #228 remain backups.
Luna to reassess via #36 on new evidence or by 2027-03-29. No authorization change.

## 2026-12-30 Coverage stop after #228

Luna, T04, E399. [The deposited fit](issue-228-coverage.md) resolves the processed-data question behind the original 13/18 exploration score. The region is measurable but the cassette pathway lacks replicated support. Preserve E340 uncertainty. A repeated search of the same filtered tables has low information value. Resume on new event-resolved evidence, preferably in skin or fibroblasts, or reassess by 2027-03-29. No approval or track allocation changes.

## 2026-12-30 Garment evidence decision

Luna, T03 P2 [#229](https://github.com/lurifaxel/eds/issues/229), first runnable. [Scope](lead-exploration.md#2026-12-30-compression-and-skin-tolerability). Provisional score 1/2/3/2/2/3 = 13/18.
A separate skin assessment could change the symptom summary. Retain uncertainty if outcomes cannot be separated. #226 needs paired evidence and #36 needs model documentation. No allocation change. Review after audit or by 2027-03-30.

## 2026-12-30 Prioritize a natural modifier test

[#230](https://github.com/lurifaxel/eds/issues/230), Luna, T03 P1, review by 2027-03-30. [Sources](lead-exploration.md#2026-12-30-natural-modifiers-of-collagen-v-deficiency).
Provisional 2/3/2/3/2/3 = 15/18. Combined genotypes may distinguish interaction from parallel developmental deficits. Aggregate uncertainty may prevent a decision.
Retain only the level supported. Developmental structure cannot establish adult protection. Prefer this audit while #195 lacks injury opportunity and #36 lacks qualified cells. No allocation change.

## 2026-12-31 Gate #230 on new inputs

Research lead, T03, Luna. Keep #230 P1 (prior 15/18) conditional on new animal-level uncertainty for matched factorial contrasts. A negative interaction interval could support developmental buffering only, a positive one would challenge it. Otherwise retain uncertainty. No repeated extraction.
First runnable fallback [#224](https://github.com/lurifaxel/eds/issues/224), P2, provisional 1/2/2/2/2/3 = 12/18. A low-cost public metadata audit can resolve eligibility for donor-level RNA analysis despite uncertain mapping and indirect relevance. Stop before extraction without reliable donor and state assignments. This beats repeating [skin endpoint screening](lead-exploration.md#2026-12-31-can-instrumented-skin-mechanics-support-m3). Reconsider on new #36 model evidence, #230 inputs or by 2027-03-30. No allocation change.

## 2026-12-31 Figure 6 source check

[#230](issue-230-collagen-xi-modifier.md), E401, S569. Keep the existing P1 gate and review date. The compound groups are published and their labels are resolved. Neither density contrast establishes interaction without uncertainty across animals. Reopen quantitative assessment on receipt of group-level sampling details and suitable estimates or independent matched evidence. #224 remains first runnable.

## D149 Keep human adhesion target analysis stopped, 2026-12-29

Owner: research maintainers. Review when validated donor calls and target-independent states are available.
The [#224 audit](issue-224-donor-mapping.md) verified the documented hashtag identities and corrected one lookup index.
The four-tag sensitivity check omits unexpected tags and published RNA filtering.
It cannot establish validated donor coverage. Published plots do not provide independent barcode-state assignments.
Independent AI review confirmed the stop and identified the limits of the sensitivity check.
Keep P2 scope and existing blockers unchanged. No target extraction or clinical inference is justified.
Reassess a bounded target-blind reconstruction before any donor-paired comparison.

## D150 Retain GM21640 as a conditional lead, 2026-12-29

Owner: research maintainers. Review when line-specific molecular and access documentation becomes available.
The [#227 audit](issue-227-coriell-model.md) confirms the catalog tissue annotation and reported null label.
The exact variant and direct allele-expression measurement remain unverified. Related catalog records are dependent.
Independent AI review confirmed these limits. M1 remains incomplete.
Keep #36, #38 and #214 blocked. The companion checks for #225, #226 and #228 are recorded below.

## D151 Review meal symptoms separately from intake, 2026-12-30

#225 found indirect symptom evidence in functional dyspepsia.
Neither trial establishes adequate daily intake in cEDS.
Retain the Swedish comparison with this limitation.
Revisit when measured intake and symptom outcomes are jointly available.
Independent AI review corrected the threshold interpretation.

## D152 Do not qualify synthesis as repair, 2026-12-30

#226 found short-term protein synthesis and separate tendon mechanics evidence.
Participant linkage remains unresolved.
The synthesis paper contains conflicting standard errors.
A participant-linked functional comparison is needed before surrogate qualification.
Independent AI review confirmed these limits.

## D153 Stop before target inference, 2026-12-30

#228 found no target-resolved replicate evidence in the published filtered tables.
The result does not establish absence of exon expression.
Revisit with uniquely assigned junction counts or equivalent isoform evidence.
Independent AI review reproduced the coverage audit.

## D154 Separate fullness, pain and swallowing compensation, 2027-01-01

Research lead, T03 M3. Luna owns execution. Review by 2027-02-01 or after audit. See [source screen](lead-exploration.md#2027-01-01-separate-meal-limitation-mechanisms).
#231 P1 first, provisional 2/2/2/3/2/3 = 14/18. Longitudinal symptom discordance could change which meal outcomes count as relief.
#230 remains P1 for independent review. It addresses structural uncertainty without a direct meal outcome.
#232 P2, provisional 2/1/2/2/2/3 = 12/18. Accessible observations challenge chewing specificity but paired jaw and swallowing measurements remain uncertain.
Neither lead establishes benefit in cEDS. Require independent assessment and clinical review before translation.

## D155 Separate meal outcomes after transit follow-up

#231 supports separate measurement of fullness, pain and intake.
The observed subgroup changes do not establish treatment effect modification.
Reassess with controlled comparisons and measured intake. Independent AI review completed.

## D156 Keep chewing and swallowing measures separate

#232 found indirect evidence of eating adaptations in pediatric EoE.
The available studies cannot distinguish jaw fatigue within the same participants.
Revisit with paired measures and actual intake. Independent AI review completed.

## D157 Skin and bruising endpoints, 2027-01-01

T03 M3, lead triage for Luna. [Sources and exclusions](lead-exploration.md#2027-01-01-skin-splitting-and-bruising). First in this topic [#233](https://github.com/lurifaxel/eds/issues/233) P1, provisional 2/3/2/3/2/3 = 15/18. Direct cEDS pairing could show why separate histories matter. Agreement cannot validate substitution. If coding fails, retain only bounds. Prefer over another platelet review lacking subtype resolution. [#234](https://github.com/lurifaxel/eds/issues/234) P2 2/2/2/2/2/3 = 13/18. If new lesions cannot be distinguished from persistence, withhold incidence claims. No efficacy inference or change in portfolio allocation. Review after audit or by 2027-04-01.

## D158 Expand D157 for the requested skin and bruise cycle

2027-01-01, T03, Luna, review on audit or by 2027-04-01. [Sources](lead-exploration.md#2027-01-01-skin-and-bruising-follow-up). Provisional ratings in portfolio order.
Keep #233 first. #235 P1 2/3/2/3/2/3 tests symptom specificity over repeating mechanism review. Without paired evidence keep the phenotype unresolved.
P2 #234 first for detection bias, #236 2/2/2/2/2/3 for clinical events versus surrogate response, #237 and #238 each 2/2/2/2/2/3 for skin injury prevention and healing separately, #239 1/2/2/2/2/3 for clearance after initial injury. Other populations can inform endpoint selection only. Require direct cEDS validation before transfer. User-selected cycle ahead of unrelated tasks, no permanent allocation change.

## D159 Temporal skin outcomes, 2027-01-01

T03 M3, Luna. [Sources](lead-exploration.md#2027-01-01-temporal-skin-outcomes-after-d158). Prioritize #240 P1 2/2/3/3/2/3 over repeating #233. Test incremental prediction beyond falls and prior tears. Without a reduced-model comparison keep a candidate only. Then #241 P2 2/2/3/2/2/3 distinguishes incidence from observed burden after #234. Retain burden alone without lesion identity and time at risk. Both indirect. Review after audit or by 2027-04-01. No allocation change.

## D160 Protection despite fragile skin, 2027-01-01

T03, M3/M4, Luna. [Screen](lead-exploration.md#2027-01-01-protection-despite-skin-fragility). First #242 P1 3/2/2/3/2/3: establish whether the purported human subgroup is identifiable before crediting a modifier. If exposure or mechanism is missing retain competing explanations. #243 and #244 P1 each 2/2/2/3/2/3: compare vessel support against matrix change and platelet barrier function against routine measures. #245 and #246 P2 each 1/2/2/2/2/3: demand placebo comparison and validated clearance respectively. Prefer over repeating #233 with the same marginal data. No treatment inference or reallocation. Review after audit or by 2027-04-01.

## D161 Confounding and visible purpura, 2027-01-01

T03, Luna, [screen](lead-exploration.md#2027-01-01-bleeding-comorbidity-and-dermal-ascorbate). Review on completion or by 2027-04-01. M3 #247 P1 provisional 2/3/2/3/2/3 tests a competing explanation before attributing protection. Without matched comparisons retain comorbidity as a variable only. M3/M4 #248 P2 2/2/2/2/2/3 checks a controlled dermal intervention. Withhold prevention if only area changed. Prefer these distinct outcomes to another #242 history review. No allocation change.

## D162 Mechanical skin protection, 2027-01-01

T03 M3/M4, Luna. [Screen](lead-exploration.md#2027-01-01-mechanical-skin-protection). Provisional #249 P1 2/2/3/3/2/3 first. Remaining P2 in listed order 2/2/2/2/2/3 each. Prefer direct injury incidence over repeating #237. Retain only feasibility absent interpretable incidence, barrier proxies absent clinical tears and width only with comparable healing. Reassess after audit or by 2027-04-01. No reallocation.

## D163 Dermal measurement context, 2027-01-01

T03 M3/M4, Luna. [Screen](lead-exploration.md#2027-01-01-dermal-measurement-context). Provisional #252 P1 2/2/3/3/2/3 first. Remaining P2 in listed order 2/2/2/2/2/3 each. Prefer paired anatomy to repeating #121. Require same-site pairing for prediction. Keep nailfold and medication evidence as context absent subtype-specific validation. Reassess after audit or by 2027-04-01. No reallocation.

## D164 Collagen and hemostasis, 2027-01-01

T03 M3/M4, Luna. [Screen](lead-exploration.md#2027-01-01-collagen-and-hemostasis). Provisional #255 P1 2/2/3/3/2/3 first. Remaining P2 in listed order 2/2/2/2/2/3 each. Challenge the direct collagen V substrate assumption before attributing bleeding to intrinsic platelet changes. Without matched controls keep only context-specific observations. Separate a binding hypothesis from patient evidence and residual bleeding from proof of structural cause. Reassess after audit or by 2027-04-01. No reallocation.

## D165 Swedish pilot capabilities, 2027-01-02

Owner-selected [#258](issue-258-swedish-partners.md), T01/T03 M1–M3, Luna P1. Provisional 2/2/3/3/2/2 (14/18). Public evidence can redirect model qualification, but the roles are indirect and access is uncertain. Linköping leads Swedish tissue engineering feasibility. Retain the #172 international alternatives for disease-specific experience. No reallocation or change to #36 and #38. Reassess upon documented eligible donors or native assembly validation, or by 2027-04-02.
