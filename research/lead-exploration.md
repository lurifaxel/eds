# Research lead exploration log

Record material leads checked by `research-lead`, including promising paths that were ruled out or parked. Check this log before repeating a search. Keep each entry to a few lines and follow the data-handling rules in [AGENTS.md](../AGENTS.md).

Use this format:

- **Date and question:** What decision could this inform?
- **Search and sources:** Where did you look? Link the best sources.
- **Outcome:** Link the issue, or give the reason and any condition for revisiting.

## 2026-12-17 Genotype-linked clinical measurements and pilot baseline

- **Decision** Could published clinical measurements establish a baseline defect while the team verifies model access under #172?
- **Source** A [familial cEDS report](https://pmc.ncbi.nlm.nih.gov/articles/PMC13566190/) describes clinical skin extensibility and a shared COL5A1 frameshift in two sequenced relatives. The paper predicts a loss mechanism. It reports no matched controls or dermal fibroblast function. The data availability statement directs requests to the author.
- **Outcome** Keep #172 first and #173 as the strongest alternative. The report offers clinical context. Related cases and clinical extensibility cannot establish the independent donor contrast sought by #173. No separate inquiry is justified without a lead on genotype-linked functional measurements with independent controls.

## 2026-12-17 Additional partner and existing measurements

- **Decision** Can a second group help resolve M1 or M2 while the owner awaits Brescia under #36?
- **Source** [Ghent Connective Tissue Lab](https://www.ugent.be/ge/biomolecular-medicine/en/research/research-labs/connective-tissue-lab) lists EDS and patient-cell research. Checked 2026-12-17. Public page, summarized only.
- **Outcome** [#172](https://github.com/lurifaxel/eds/issues/172) will verify specific capabilities beyond #48. [#173](https://github.com/lurifaxel/eds/issues/173) will assess data availability. No suitable stocks, access or collaboration confirmed.

## 2026-12-11 Human skin remodeling through fibroblast identity (T05/T03)

- **Decision:** Would a future cEDS compensation assay miss a cell-identity effect or mistake a scaffold response for functional improvement?
- **Sources:** [Lee et al. 2024](https://pubmed.ncbi.nlm.nih.gov/39236183/) studied ectopic sole fibroblasts in healthy volunteers. [Lee et al. 2026](https://pubmed.ncbi.nlm.nih.gov/43008965/) added collagen/PMMA comparisons and reported scaffold-associated cell recruitment.
- **Outcome:** Opened [P2 #171](https://github.com/lurifaxel/eds/issues/171) for a bounded comparison. Check whether the reports distinguish cell identity, scaffold response, and resistance to injury. No cEDS effect is established.
- #170 is already in progress. A separate [forearm wound preprint](https://pubmed.ncbi.nlm.nih.gov/42051305/) offers perivascular context. Its abstract does not resolve fibroblast collagen V protein or function.

## 2026-12-11 Public cultured fibroblast long-read transcript reference

- Can observed transcript ends narrow the COL5A1 assay references proposed in #75? The earlier tissue atlas did not resolve fibroblast usage.
- [Glinos et al.](https://doi.org/10.1038/s41586-022-05035-y) produced long-read data from cultured human fibroblasts. The [GTEx portal](https://gtexportal.org/home/downloads/adult-gtex/) lists public FLAIR annotations and transcript counts. Three relevant processed files passed a metadata-only availability check.
- Opened [P2 #170](https://github.com/lurifaxel/eds/issues/170) to verify donor mapping, transcript-end coverage and assay relevance. The normal cultured cells offer baseline context while wound fibroblast data and binding evidence remain unresolved.
- The #169 protein audit lacks an authoritative timepoint mapping. T02 still lacks an identifiable disease contrast. T03 and T05 advancement requires relevant functional evidence. No track ranking changed.

## 2026-12-11 Fibroblast transcript ends as a sequence-targeting check

- Could an annotated COL5A1 transcript end misrepresent wound fibroblasts and change which RNA assays are informative?
- A [human wound Iso-Seq preprint](https://doi.org/10.21203/rs.3.rs-11209387/v1) provides an [author browser](https://shiny.xulandenlab.com/shiny/Long_Reads/). Its reported GEO accession, GSE323998, did not yield a public file listing in this check.
- Revisit when a permitted export links COL5A1 isoforms to specimen and fibroblast state. Establish transcript-end coverage before assessing whether the result changes an RNA targeting decision.
- A [GTEx long-read study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10337767/) includes cultured skin fibroblasts. Culture data could provide a baseline but cannot answer the wound-state question.
- No new issue. #169 remains the first runnable task. This check does not change T04 access requirements or supply a new disease contrast.

## 2026-12-11 Human wound protein timing after the fibroblast RNA analysis

- Can direct protein measurements inform the normal day 7 wound reference after #168? Repeating another RNA comparison would leave the protein timing question open.
- [Torres et al.](https://doi.org/10.1016/j.jid.2024.09.024) measured proteomes from lower-leg skin of aged healthy volunteers at baseline and days 1 and 7. The [PRIDE record](https://www.ebi.ac.uk/pride/archive/projects/PXD052154) lists a processed workbook and annotation.
- Opened [P2 #169](https://github.com/lurifaxel/eds/issues/169) to check chain coverage, peptide specificity and sample mapping before deriving any estimates. Different cohorts and bulk tissue limit direct comparison with #168.
- The [healthy wound bulk RNA study](https://doi.org/10.7554/eLife.80322) cannot address the protein question. T02 lacks a cEDS disease contrast. T04 and T05 still need genotype-defined experimental evidence. No track ranking changed.

## 2026-12-11 Fibroblast collagen V across human wound healing stages

- Can normal wound timing help interpret collagen V RNA in future cEDS studies? Cell-resolved counts could distinguish within-fibroblast signal from shifts in the sampled cell mix.
- [GSE241132](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE241132) has public processed single-cell data from three healthy donors across baseline and wound days 1, 7, and 30. The [file index](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE241nnn/GSE241132/suppl/) lists twelve library archives and a separate annotation file.
- Opened [P2 #168](https://github.com/lurifaxel/eds/issues/168) for a bounded donor-paired analysis. Check source labels, rights and count scale before examining a fixed panel. This is a timing reference for healthy wounds.
- A [bulk wound study](https://doi.org/10.7554/eLife.80322) provides a backup comparison after checking cohort overlap. It cannot resolve within-fibroblast changes. The [murine wound atlas](https://pmc.ncbi.nlm.nih.gov/articles/PMC12871262/) adds compartments but would introduce a species comparison.
- T02 still lacks a distinct cEDS disease contrast. T04 awaits authorized variant-defined material. T05 needs a functional regeneration contrast. No track ranking changed.

## 2026-12-11 Local and bulk mechanics after the muscle appraisal

- Would a future matrix compensation study miss an altered cell environment if it measured only bulk mechanics? This is a separate decision from the muscle regeneration mechanism parked in #166.
- A [Col5a1 haploinsufficiency study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12407281/) measured pericellular and bulk matrix properties in mouse meniscus. It also measured cell responses and newly deposited matrix. Per-specimen data require a request.
- An [independent dermal-equivalent study](https://pubmed.ncbi.nlm.nih.gov/37598792/) found indentation stiffness did not predict fibroblast behavior in its collagen hydrogels. This makes measurement choice an explicit testable assumption.
- [P2 #167](https://github.com/lurifaxel/eds/issues/167) will appraise whether a local readout adds value to future cEDS studies. It will assess sample nesting and what transfers to dermal assays.
- T02 lacks an identifiable disease contrast. T04 still requires authorized variant-defined material. The muscle regeneration assessment parked treatment ranking pending functional evidence. No track ranking changed.

## 2026-12-11 Muscle stem cell context for collagen V signaling

- Could an existing rescue result distinguish collagen V signaling from structural replacement in a neglected regeneration track?
- A [conditional mouse study](https://pubmed.ncbi.nlm.nih.gov/29795344/) reports rescue of satellite cell state after Col5a1 deletion. A [human cEDS muscle study](https://pubmed.ncbi.nlm.nih.gov/28596275/) measured resting outcomes and cannot resolve regeneration after injury.
- The [human ageing atlas](https://pmc.ncbi.nlm.nih.gov/articles/PMC11062927/) used CALCR to define quiescent cells. [GSE143704](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE143704) provides a separate reference for a bounded, independently labelled transcript check.
- Opened [P2 #166](https://github.com/lurifaxel/eds/issues/166) for a transferability appraisal. This is the first runnable task and supplies no basis to rank a treatment.
- A [meniscal matrix study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12407281/) is a backup for comparing readouts around cells and in bulk tissue. Public summaries can support an appraisal. Per-specimen data require a request.
- The ten existing blockers remain. Keep T02 disease-signature work and T04 allele-specific rescue parked until their data and model gates change.

## 2026-12-11 Corneal outcomes as a tissue-specific readout

- Could an objective ocular measurement track change in cEDS? The decision is whether to retain a local exploratory endpoint and what would justify extending it across tissues.
- [Segev et al.](https://pubmed.ncbi.nlm.nih.gov/16431952/) measured corneal morphology in seven people with COL5A1 haploinsufficiency and one COL5A2 splice case. [Kling et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8405695/) studied ex vivo corneal mechanics in heterozygous mice. Premature rupture affected measured specimens.
- [P2 #165](https://github.com/lurifaxel/eds/issues/165) will assess study units, repeatability, longitudinal responsiveness and tissue specificity. The existing corneal injury appraisal addresses TGF-β signaling.
- A [periodontal case](https://pmc.ncbi.nlm.nih.gov/articles/PMC7912441/) combines classical and periodontal EDS. A [wound reconstruction case](https://pmc.ncbi.nlm.nih.gov/articles/PMC13520600/) bundles interventions. Neither offers an attributable compensation contrast.
- Advance #165 first. Ten other issues remain blocked. No track ranking changed.

## 2026-12-11 Matrix composition after the human sheet appraisal

- Could an existing matrix composition contrast identify compensation with independent functional data?
- A [sulfated hyaluronan study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3506194/) used isotope labels to compare healthy dermal fibroblast lysates on different matrices. It did not report collagen V chain results or directly measure matrix mechanics.
- #164 supports measuring deposited chains alongside mechanics. It leaves assembly and analytical qualification open. The [maturation assessment](collagen-maturation-preservation.md) already addresses processing as a separate assay question.
- No new issue. Revisit matrix composition after controlled functional evidence in a relevant model. T02 still requires an identifiable human disease contrast, and T04 needs variant-defined endogenous data. T05 needs functional cEDS evidence.

## 2026-12-11 Human fibroblast matrix protein and mechanics

- Can an existing human matrix assay inform protein and mechanical readouts for [#36](https://github.com/lurifaxel/eds/issues/36)? This compares analytical options while donor and laboratory access remain blocked.
- [Kawecki et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9275472/) detected both type V chains in cultured fibroblast matrices from 21 renal-disease donors and measured sheet perforation strength separately.
- Completed [P2 #164](https://github.com/lurifaxel/eds/issues/164). Both type V chains correlated with hydroxyproline. The study did not report either chain as correlated with sheet strength. The checklist now records the precedent and limitations. Independent AI review is complete. See the [assessment](issue-164-human-cam-matrix-assay.md).
- T03 canine COL5A1 case reports show variable skin findings but cannot separate treatment effects from natural recovery. [Primary study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11423452/)
- T05 porcine dermal matrix ink datasets describe proteomic composition after processing without functional evaluation. That makes them a lower priority for this decision. [Primary study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13521069/)
- T02 still lacks an identifiable human disease signature. The existing GTEx work does not resolve T04 allele-specific rescue. No track ranking changed.

## 2026-12-11 Skin perfusion after the pain endpoint appraisal

- Could an existing measure of wound perfusion help distinguish vascular contributions from matrix repair in T03?
- The [Col5a1 haploinsufficiency study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9029232/) measured reduced skin Tsp1. The increased dermal vascular density it cites concerns a separate Thbs1-null model.
- The [conditional Col5a1 wound study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11389543/) reports wound closure and mechanics. A targeted check found no direct perfusion outcome.
- A focused search found no genotype-confirmed human study pairing quantitative skin perfusion with cEDS wound healing. Revisit when a controlled study measures both.
- No new issue or priority change. The ten open issues remain blocked, including restoration assay qualification and the independent disease expression contrast.

## 2026-12-11 Mechanical pain as a compensation endpoint

- [P2 #163](https://github.com/lurifaxel/eds/issues/163) was the only unblocked task. It asks whether mechanically evoked pain merits tracking alongside tissue mechanics in compensation studies.
- The [human case-control study](https://pubmed.ncbi.nlm.nih.gov/37380025/) and [Col5a1 mouse study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7967806/) provide starting evidence for the appraisal. The task will verify repeatability and responsiveness separately.
- A distinct [Tnxb-null mouse study](https://www.nature.com/articles/s41598-020-63499-2) also reports mechanical allodynia. This is a comparator for endpoint specificity across different matrix defects.
- A focused search found no independent human fibroblast contrast to reopen [#3](https://github.com/lurifaxel/eds/issues/3). The restoration and splice studies still require qualified assays or authorized models.
- Advance #163 first. No additional issue or track priority change is justified. Ten other issues remain blocked.

## 2026-12-11 Circulating collagen V turnover after the GSE266914 access check

- Could a circulating marker inform collagen V restoration while the donor-cell assays in [#36](https://github.com/lurifaxel/eds/issues/36) await access?
- A study compared 31 people with suspected inherited bleeding disorders and collagen-gene variants of uncertain significance against 20 controls. Two met clinical cEDS criteria. [Primary study](https://doi.org/10.1111/hae.14195)
- Serum C5M, a collagen V degradation fragment, was lower across the mixed patient group. The study did not establish a COL5A1-haploinsufficiency effect or connect C5M with functional dermal collagen.
- Revisit when a genotype-characterized cEDS study links repeated serum measurements to deposited collagen V and tissue function. The [functional assay requirements](functional-collagen-assays.md) still apply.
- Repurposing needs a disease contrast or independent validation. Splice correction needs an authorized model, and the secretome studies lack a cEDS functional endpoint.
- All ten open issues remain blocked. [#140](https://github.com/lurifaxel/eds/issues/140) still requires an authoritative count-column mapping and reconciled harvest time. No new issue was justified.

## 2026-12-11 GSE266914 count-column crosswalk resumption check

- Could the previously blocked #140 mouse fibroblast audit resume after #138 closed?
- Checked [GEO series and samples](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE266914), [BioProject](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1108711), linked SRA RunInfo, the [primary article](https://rupress.org/jcb/article/223/9/e202312091/276851/Mmp14-dependent-remodeling-of-the-pericellular), and a focused web search for the four processed count aliases.
- No authoritative count-column-to-GSM mapping was found. Harvest times still conflict across sample records, GEO series metadata, and the paper. Do not infer contrasts or download raw archives.
- Updated [#140](https://github.com/lurifaxel/eds/issues/140) with a human-access requirement and draft request. No message was sent. Reassess after an authoritative mapping and harvest time are available.

## 2026-12-11 Skin hydration and epidermal collagen V after the tendon appraisal

- Could a public skin study qualify a human barrier endpoint or calibrate dermal collagen V restoration without laboratory access?
- A matched clinical series measured hydration and sebum. The reported increases concerned the historical hypermobility group. The [primary abstract](https://pubmed.ncbi.nlm.nih.gov/19832951/) supplies no longitudinal cEDS barrier response.
- In a separate mouse study, epidermal COL5A1 overexpression altered collagen fiber reorganization during skin stretching. It did not test restoration in Col5a1-haploinsufficient dermis. [Primary study](https://www.nature.com/articles/srep17635)
- The [skin endpoint assessment](issue-121-skin-measure-tracking.md) already covers the clinical series. The [dosage assessment](collagen-v-dose-function.md) already requires assembled protein and functional measurements.
- No new issue. Revisit with repeated, genotype-characterized human barrier measurements linked to wound function, or direct dermal restoration data linking assembled protein to mechanics.
- Across other tracks, repurposing still lacks a defensible disease contrast, splice correction needs suitable cells, and the secretome studies lack a cEDS functional endpoint.

## 2026-12-11 Adult tendon mechanics after resistance training

- Could a human cEDS study refine endpoint selection for adult compensation in [#47](https://github.com/lurifaxel/eds/issues/47)?
- Three adults described as having genetically verified cEDS completed resistance training with paired patellar tendon measurements. The study lacked a concurrent control group. [Primary study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4241422/)
- A related cross-sectional study measured tendon mechanics in cEDS. Cohort independence needs verification. [Baseline study](https://pubmed.ncbi.nlm.nih.gov/25122555/)
- Opened [P2 #162](https://github.com/lurifaxel/eds/issues/162) to assess measurement reliability, selection, functional outcomes and the implications for adult tissue adaptation.
- The [adult reversibility assessment](adult-reversibility-assessment.md) addresses adult collagen V loss and restoration. This human intervention offers separate evidence about potential compensation.
- **Assessment:** All three completers' stiffness estimates rose by 21–70%, exceeding adjacent healthy-participant repeatability benchmarks. Selection, no control, unspecified variants, strength changes, and uncertain cohort overlap prevent causal interpretation. A bounded search found no controlled cEDS replication. Retain stiffness only as an exploratory responsive endpoint. See the [assessment](issue-162-resistance-training-assessment.md); independent review is complete.

## 2026-12-11 Parental COL5A1 mosaicism and restoration thresholds

- Could natural variation in the proportion of cells carrying a COL5A1 variant inform a dermal restoration target for [#42](https://github.com/lurifaxel/eds/issues/42)?
- Two family reports quantified paternal mosaicism in blood. Micale and colleagues also detected the variant in saliva, hair bulbs, and nails. [Micale et al.](https://pubmed.ncbi.nlm.nih.gov/34946877/) and [Chesneau et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8110803/)
- Neither report links a measured dermal variant fraction to assembled collagen V and skin mechanics in the same tissue. Lifelong mosaicism also differs from adult restoration.
- The [dosage assessment](collagen-v-dose-function.md) therefore retains its existing conclusion. Revisit this lead if tissue-matched human mosaicism data connect those measurements.
- For repurposing, [#3](https://github.com/lurifaxel/eds/issues/3) still lacks an identifiable disease contrast. For compensation and regeneration, the [secretome audit](issue-159-gse251807-secretome-fractions.md) lacks a cEDS functional endpoint.
- Neither the mosaicism reports nor these alternatives resolve the model and assay prerequisites for restoration, splice correction, or matrix supplementation. All ten open issues carry the Blocked label.

## 2026-12-09 11:34 CET: Queue reassessment and aged-fibroblast mechanobiology

- **Question:** Did new dermal fibroblast mechanobiology evidence create an unblocked cEDS task for T03 or T05?
- **Sources:** Checked Quan et al.'s [2026 human-skin study](https://pubmed.ncbi.nlm.nih.gov/42586406/), its linked [GSE305928 assessment](gse305928-recovery-assessment.md), the live GitHub issue queue, and recent #38 and #108 assessments.
- **Assessment:** Quan et al. report age-associated fibroblast collapse and recovery of type I collagen homeostasis after restoring cell spreading in non-cEDS models. The dataset already has a descriptive audit of COL5A1/COL5A2; recovery remains below DMSO values, with unresolved donor pairing. Neither source tests cEDS functional rescue. The collagen V interface preprint and peptide study are also already assessed in #38 and #108.
- **Outcome:** No unblocked, non-duplicate task or priority change is justified. All ten open issues remain blocked, and no open pull request exists. The bounded queue reassessment found no worthwhile autonomous task with a credible path to changing a treatment or experimental decision.
- **Resume when:** A recorded issue prerequisite changes, or new genotype-resolved cEDS evidence measures collagen V function or a relevant tissue endpoint.

## 2026-12-09 10:45 CET: Platelet dysfunction and cEDS bleeding context

- **Question:** Does new platelet evidence change cEDS bleeding assessment or suggest an actionable intervention?
- **Sources:** Checked the [Blood primary article](https://pubmed.ncbi.nlm.nih.gov/41284637/), the [publisher record](https://www.sciencedirect.com/science/article/pii/S0006497125111804), and the [official erratum](https://ashpublications.org/blood/article/147/23/2846/568789).
- **Assessment:** Human platelet results combine hEDS, cEDS, clEDS, and vEDS. A Col5a1+/- mouse showed platelet dysfunction and prolonged tail bleeding. Accessible records do not resolve human cEDS genotype-specific effects. The erratum corrects group colors and blot alignment in figures 2 and 5. No intervention was tested.
- **Outcome:** This supports individualized bleeding assessment in cEDS care information, but does not support a platelet-directed treatment or change disease-modifying priorities. No issue opened because no actionable intervention or accessible decision-changing dataset was identified.
- **Resume when:** Genotype-resolved cEDS human platelet results or an intervention study with relevant safety and bleeding outcomes becomes available.

GitHub issues remain the work queue. Record research decisions in [the decision log](decisions.md).

## 2026-12-09 11:15 CET: Collagen V interface presentation and fibroblast mechanics

- **Question:** Does collagen V presentation provide a distinct comparator for future extracellular-matrix supplementation assays in [#38](https://github.com/lurifaxel/eds/issues/38)?
- **Source:** Reviewed the abstract for the [Royer et al. bioRxiv preprint](https://pubmed.ncbi.nlm.nih.gov/42996016/) [S405].
- **Assessment:** NIH/3T3 murine fibroblasts on covalently presented collagen V showed higher traction and faster monolayer gap closure. Individual cells migrated more slowly but more persistently. Separate gels with collagen V co-assembly showed thinner, straighter fibrils; 20% collagen V increased indentation modulus [E226].
- **Limits:** This is a preprint and not a cEDS model. It does not show patient-cell rescue or tissue repair. Surface-bound presentation and bulk hydrogel co-assembly are distinct interventions with different endpoints.
- **Outcome:** The lead may refine future assay design but does not advance a treatment candidate or clear #38 blockers. No new issue is needed. A comment records the distinction and resumption trigger in #38.
- **Resume when:** #36 qualifies cells and assays, and a reviewed protocol can test surface presentation separately from bulk matrix co-assembly with matched stiffness and attachment controls.

## 2026-12-09 10:15 CET: Additional COL5A1 minigene variant (T04)

- **Question:** Does a new COL5A1 splice-variant minigene study change the rationale or blockers for [#37](https://github.com/lurifaxel/eds/issues/37)?
- **Source:** Reviewed the full [primary article](https://pmc.ncbi.nlm.nih.gov/articles/PMC12630569/) and methods for its c.2089-7_2089dupGTACACAG construct [S403].
- **Assessment:** One child described as cEDS had a de novo variant. A Flp-In-293 minigene produced an 8-nt exon 22 extension with a predicted frameshift [E224]. Patient RNA, collagen protein, matrix function, and correction were not tested. This differs from c.1774-95C>T.
- **Outcome:** The article supports variant-specific diagnostic splice analysis but adds no tested therapy or patient-cell rescue. Independent review found no material error. The evidence is added to the [allele-aware assessment](allele-aware-strategies.md). No new issue or priority change is justified. Keep #37 blocked pending its model and assay prerequisites.
- **Resume when:** Donor-authorized endogenous RNA or collagen-function data become available for the #37 variant, or the documented model-access blocker changes.

## 2026-12-09: Optical imaging as a measure of matrix change (T03)

- **Decision:** Could published imaging establish a useful change measure for the cEDS matrix pilot (#36) or skin outcomes (#121)?
- **Sources:** Searched PubMed and publisher records for cEDS, COL5A1, multiphoton microscopy, and polarimetry. Checked diagnoses and data availability in the primary reports.
- [Ma et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12732449/pdf/#page=12) lists one PLOD1-variant dermal fibroblast donor in the EDS group. This supplies a 3D imaging precedent; applicability to COL5A1 haploinsufficiency is untested.
- [Medvecz et al.](https://pubmed.ncbi.nlm.nih.gov/29725758/) imaged biopsies from one cEDS case, two vascular EDS cases, and two controls. The abstract describes structural differences between groups.
- [Tumanova et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13052490/) compared biopsies from five cEDS cases, eleven hEDS cases, and three controls. Their data availability statement says the underlying data are unavailable publicly.
- **Outcome:** These studies lack repeat or intervention observations in genotype-resolved COL5A1-haploinsufficient donors. Open no new issue. Revisit with accessible donor-resolved repeated imaging and an independent matrix or mechanical endpoint.

## 2026-12-09: Retrospective skin injury evidence from NEEDS (T03)

- **Decision:** Can published data qualify a within-person skin outcome for [#121](https://github.com/lurifaxel/eds/issues/121)?
- **Sources:** The [BJD abstract](https://academic.oup.com/bjd/article/193/Supplement_1/ljaf085.517/8162231) and [symposium abstract](https://ehlers-danlos.com/wp-content/uploads/2025/09/2025-Symposium-Book-v4.pdf#page=29) each report 179 molecularly confirmed participants from 146 families. Treat them as overlapping reports.
- **Outcome:** The retrospective reports describe fewer skin injuries in adulthood for some participants. They provide no prospective injury rate, exposure denominator, or repeatability estimate. The [75-person Brescia study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7393722/) is cross-sectional.
- **Next step:** Keep #121 closed. Reassess when repeated, standardized cEDS measurements link injury rates or scar change to exposure and a meaningful functional outcome.

## 2026-12-09: ER proteostasis and autophagy in cEDS fibroblasts (T04/T02)

- **Date and question:** Does the published ER-homeostasis/autophagy hypothesis provide a new, decision-changing public-data analysis for cEDS?
- **Search and sources:** Checked the primary GSE117680 study (PMID [30716086](https://pubmed.ncbi.nlm.nih.gov/30716086/)), its [GEO record](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE117680), the [sample and scan-date audit](geo-sample-curation.md), [issue #3](https://github.com/lurifaxel/eds/issues/3), and the [chemical-chaperone assessment](issue-143-protein-folding-chaperone-assessment.md).
- **Outcome:** The paper raises ER-homeostasis and autophagy as possible mechanisms; this is not a direct ER-stress, autophagic-flux, mutant-protein-retention, or treatment assay. GSE117680 has two reported COL5A1 haploinsufficiency cases, one COL5A1 structural-variant case, and one COL5A2 structural-variant case. All cases share a scan date distinct from controls. The within-case variant groups contain only two people each, and the structural-variant group mixes COL5A1 with COL5A2. These data cannot distinguish variant mechanism from gene or donor effects. Issue #143 already finds that selected proteostasis transcripts do not establish PBA responsiveness. No new analysis or issue is justified; keep #3 blocked.
- **Resume when:** An independent, genotype-resolved cEDS cohort or direct patient-cell measurements of ER retention, collagen V assembly, or autophagic flux become accessible.

## 2026-12-09: Collagen cross-link modulation after COL5A1 haploinsufficiency (T03)

- **Date and question:** Does altered collagen cross-linking in Col5a1-haploinsufficient mice support a new, actionable compensation lead?
- **Search and sources:** Checked the primary [Col5a1-haploinsufficiency study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9029232/) and the [THBS1–LOX mechanism study](https://pubmed.ncbi.nlm.nih.gov/29844053/), existing [matrix assessment](matrix-compensation-assessment.md), and completed [issue #43](https://github.com/lurifaxel/eds/issues/43). Queried GitHub for LOX and cross-linking issues.
- **Outcome:** The mouse study reports increased `Lox` transcript and altered type I collagen cross-link profiles in Col5a1-haploinsufficient skin. The comparison with Thbs1-null skin shows that shared THBS1 loss does not produce the same cross-link profile. These are associations in different mouse models, not evidence that changing LOX or THBS1 improves cEDS tissue function. Issue #43 already concludes that no direction of cross-link modulation is supported without protein, composition, and function measurements. No new data, intervention result, or actionable issue was found. Do not reopen #43 or create a duplicate.
- **Resume when:** A primary cEDS study measures a cross-link intervention with type-specific matrix composition and a prespecified mechanical or wound-function endpoint.

## 2026-12-09: Preliminary cEDS integrin replication report (T03)

- **Decision:** Would a failed confirmation of integrin changes weaken the human-cell rationale for the comparator in #40?
- **Source check:** [BESHG 2025 poster P27](https://beshg.be/storage/app/media/Meeting%202025/Abstracts_final_ordered.pdf#page=55) reports altered type I collagen organization in patient-derived dermal fibroblasts. Preliminary immunocytochemistry did not confirm three integrin changes.
- **Limits:** The abstract omits group sizes and effect precision. It describes RNA and protein work as ongoing. The preliminary result does not establish equivalence.
- **Outcome:** Opened [#157](https://github.com/lurifaxel/eds/issues/157) to compare methods and find a fuller report. No candidate or experimental priority changed at intake.

- **Follow-up:** Completed the bounded comparison in [the #157 assessment](issue-157-beshg-integrin-reassessment.md). Exact-title and author searches found no accessible full report, dataset, or subsequent P27 publication. The abstract remains preliminary and lacks donor-level genotype mapping, quantitative integrin readouts, and uncertainty. Classify this as an unresolved mismatch, not direct replication or equivalence. Retain αvβ3 as a safety and mechanistic comparator; no priority change. The most useful resumption trigger is completed genotype-mapped donor-level results from P27 or an independent COL5A1-haploinsufficiency replication.

## 2026-12-09 09:15 CET: Secretome fractions and collagen V RNA (T03)

- **Decision:** Is the lower collagen V RNA in #158 specific to the endothelial vesicle preparation?
- **Sources:** [GSE251807](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE251807) deposits normalized fibroblast RNA values for stromal-cell fractions. [The primary article](https://pubmed.ncbi.nlm.nih.gov/40461530/) reports separate migration and proliferation outcomes.
- **Outcome:** Opened [#159](https://github.com/lurifaxel/eds/issues/159) to compare fraction and batch-matched controls. Donor and culture units require verification. The dataset does not establish a cEDS or collagen V protein effect.
- **Follow-up:** The [#159 audit](issue-159-gse251807-secretome-fractions.md) found near-zero small-EV collagen V estimates. Non-small-EV estimates were modestly negative in both batches.
  One adult-donor cell lot and missing culture-unit crosswalk limit replication claims. No collagen V selectivity or candidate is supported.
  Close #159 after independent review. Resume only with donor-resolved cEDS fraction comparisons and collagen protein or matrix-function endpoints.

## 2026-12-09 07:45 CET: Cross-track lead reassessment

- **Question:** Did new cEDS literature or public data create an unblocked, decision-changing task across restoration, repurposing, compensation, RNA medicine, or regeneration?
- **Search:** Checked current open issues, prior lead entries, PubMed, and repository assessments. Relevant recent sources included the [COL5A1-related cEDS review](https://pubmed.ncbi.nlm.nih.gov/43122513/), the [c.1774-95C>T minigene study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13181039/), and the [miR-145 cardiac-fibroblast study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13593628/).
- **Assessment:** The cEDS review summarizes supportive management, not disease modification. The minigene paper is already assessed in `allele-aware-strategies.md`. It lacks endogenous patient RNA, splice correction, or functional collagen V data, so #37 remains blocked. The miR-145 study is already summarized in `col5a1-regulation.md`. Its cardiac-fibroblast effects are not cEDS evidence and include broader activation, proliferation, and migration changes.
- **Outcome:** The scan found no new public cEDS dataset or source that changes a treatment or experiment decision. After closing #157, all ten open issues are blocked. No duplicate issue or priority change is justified. Resume when a recorded external prerequisite changes or new genotype-resolved functional cEDS evidence appears.


## 2026-12-09 08:15 CET: mTORC1 and topical melatonin lead check

- **Question:** Does the mTORC1 finding adjacent to the cEDS wound abstract support an actionable cEDS intervention task?
- **Sources:** Checked abstracts 686 and 687 in the [SID 2024 booklet](https://2024sidannualmeeting.org/wp-content/uploads/2024/05/SID_2024_Abstracts-Book_r8.pdf#page=177), the linked [JID abstract record](https://www.jidonline.org/article/S0022202X24011515/pdf), existing issue #157, and the live queue.
- **Assessment:** Abstract 687 is the Col5a1 conditional mouse wound study already assessed in #157. Abstract 686 concerns topical melatonin in aged, healthy human eyelid skin ex vivo. It included three male donors. Its mTORC1/S6 and collagen I endpoints do not measure cEDS, collagen V, or wound function. No cEDS treatment effect can be inferred.
- **Outcome:** No new issue or priority change. The queue remains ten open issues, all blocked. Revisit only if a cEDS model directly tests mTOR modulation with collagen V and relevant matrix or wound-function endpoints.


## 2026-12-09 08:45 CET: Endothelial vesicles and collagen V RNA in fibroblasts

- **Question:** Does a public dermal-fibroblast ECEV dataset inform a cEDS compensation hypothesis?
- **Sources:** Checked Yuan et al. ([PMID 41161638](https://pubmed.ncbi.nlm.nih.gov/41161638/)), [GSE293186](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE293186), linked BioProject/SRA records, and NCBI's [GEO data-use disclaimer](https://www.ncbi.nlm.nih.gov/geo/info/disclaimer.html).
- **Assessment:** The public count matrix directly measures COL5A1 and COL5A2 in three GEO-labeled 72-hour control samples and three ECEV samples. Donor and independent-culture identities are not disclosed. Fixed-panel normalized mean ratios are descriptive and lower for both COL5 genes and several matrix transcripts. Separate, repeated-dose matrix assays reported increased collagen I/total collagen deposition; the experiments and timepoints differ, so outcomes cannot be directly linked. The paper has no cEDS model or collagen V protein endpoint.
- **Outcome:** Completed [issue #158](https://github.com/lurifaxel/eds/issues/158) as an exploratory data audit. Independent AI review reproduced the estimates and prompted clarification that RNA-seq and matrix deposition were separate experiments. No candidate advanced. Keep #36 and #38 blocked. Revisit ECEVs only in genotype-verified cEDS cells with independent donors and matrix-function endpoints.


## 2026-12-09 09:15 CET: Functional tensile endpoint for cEDS matrix assays

- **Question:** Does the published fibroblast-ring model change functional assay options for #36?
- **Source:** Wu et al. ([PMID 40160211](https://pubmed.ncbi.nlm.nih.gov/40160211/); [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC11950444/)). Checked the current lab-review checklist and #36.
- **Assessment:** Juvenile normal human dermal fibroblasts produced rings containing collagen I, collagen III, and fibronectin. Tensile strength and stiffness changed after MMP and LOXL2 inhibitor exposure. The study did not use cEDS cells or measure collagen V. Its data are available by author request, and the methods require ring molds and tensile testing.
- **Outcome:** Completed [issue #160](https://github.com/lurifaxel/eds/issues/160) as a desk assessment. Added the model as a candidate assay to the lab-review checklist, with transfer limits. Independent AI review found no material error. No drug candidate or priority advanced. Keep #36 and #38 blocked.

## 2026-12-17: Functional baseline after the partner review

- **Decision:** Start [#173](https://github.com/lurifaxel/eds/issues/173) at P0 after #172. Nine reviews are runnable and ten earlier issues remain blocked. Follow D097 without changing allocation.
- **Value:** A usable donor-level dermal fibroblast contrast could inform M1 and M2 before acquiring cells. A negative result should identify the exact missing data and route any access gap through the existing queue.
- **Alternative:** [#174](https://github.com/lurifaxel/eds/issues/174) can narrow compensation assay requirements. Establishing what existing functional measurements can support is the more immediate shared uncertainty.
- **Search:** A bounded search for 3D human fibroblast and matrix mechanics studies returned the previously screened HHGM precedent and the existing clinical tendon study (S407). Neither supplies the intended COL5A1 dermal function contrast.
- **Adjacent precedent:** Doherty et al. measured viscoelasticity of matrices produced by fibroblasts from donors with COL3A1-related vascular EDS. Consider that approach within an existing measurement review if it improves endpoint selection. Its vascular context and genotype limit transfer to cEDS. [Primary study](https://doi.org/10.1016/j.actbio.2023.05.015).
- **Handoff:** Prioritize public source and repository checks under #173. Use #71 for existing access gaps. Preserve #36 and #38 blockers and the unsent Ghent inquiry. No new issue or change to track priorities.

## 2026-12-17: Functional improvement after the baseline data review

- **Decision.** Start [P0 #174](https://github.com/lurifaxel/eds/issues/174) for M2 and M3. The live queue has eight runnable issues and ten blocked issues. The completed #173 search found no eligible public donor-level baseline. Repeating that search has lower value until access changes.
- **Value.** Map each functional or mechanistic claim to the evidence it requires. If the claims have different requirements, define which measurements and safeguards apply to each. If existing requirements prove necessary across claims, explain why. Keep #36 and #38 blocked.
- **Alternatives.** P0 #175 reviews allocation and gains a direct input from #174. P1 #176 should use both results. Keep #177 and #179 for model and endpoint choices, and #178, #180, and #181 for the bounded mechanism comparisons.
- **Adjacent lead.** Fonseca et al. compared decellularized microtissues produced by primary human fibroblasts, including healthy and fibrotic lung sources. The paper describes differences in matrix composition and microstructure. Data are available by request. The study could inform #179 if a submitted assay plan needs a matrix preparation comparator. It cannot resolve the cEDS baseline. [Primary study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11263529/).
- **Handoff.** Retain D097 pending #175. No additional issue is justified by this scan. The Atlas destination stays unverified under #150.

## 2026-12-17: Portfolio decision after the compensation review

- Start [P0 #175](https://github.com/lurifaxel/eds/issues/175). Seven issues are runnable, ten are blocked, and no pull requests are open. Checkpoint verified at `e27cd16`.
- Compare all five tracks using the six dimensions in D097. D098 leaves partner access unconfirmed. D099 found no eligible public dermal baseline. D100 permits endpoint-specific interpretation while restoration status remains unresolved.
- If these findings change information value or feasibility, revise the allocation and name the evidence that could reverse it. Otherwise retain the allocation with reasons. Count shared model and measurement work once across tracks.
- [#176](https://github.com/lurifaxel/eds/issues/176) is the strongest alternative and should use #175's conclusion. If access remains unavailable, use #177 for a fallback. Use #179 for endpoint choices and #178, #180, and #181 for mechanism-specific decisions.
- An adjacent assay study used type I collagen gels with patient-derived dermal fibroblasts from two people with CHST14-related musculocontractural EDS. The study compared patient, control, and cell-free gels and reported gel failure stress. Gels and fibrils are nested observations. Consider its controls under #179 if a gel assay is relevant. The study addresses a different molecular mechanism and provides no COL5A1 baseline. [Primary study](https://www.mdpi.com/2073-4425/14/2/308).
- Keep #36 and #38 blocked. The source check did not justify a separate issue. The private Atlas destination remains unverified under #150.

## 2026-12-17: Smallest collaboration decision after #175

- Start [P1 #176](https://github.com/lurifaxel/eds/issues/176) for M1 through M3. Six issues are runnable, ten are blocked, and no pull requests are open. Checkpoint verified at `10443f0`.
- D101 retains the allocation. Use #172 through #174 to specify the smallest request a qualified partner could evaluate. Begin with permitted existing data. Specify what would justify model qualification, assay qualification, and a conditional pilot.
- A favorable outcome identifies a reviewable stage, responsible institution, evidence gate, and defensible cost bounds. If the required scope or rates remain uncertain, record the unquoted items and pause that branch of planning.
- [#177](https://github.com/lurifaxel/eds/issues/177) is the strongest alternative if human model access fails. Use #179 if measurement feasibility becomes decisive. Keep #178, #180, and #181 for the bounded reversal, intact-allele, and compensation questions.
- Two official rate schedules offer component benchmarks for #176. Heidelberg lists category-dependent training, device, and contract charges. Penn distinguishes staff-operated and self-service rates. Eligibility, specimen suitability, and full project costs remain unverified. [Heidelberg 2026 fee schedule](https://backend.imseam.uni-heidelberg.de/en/documents/biomechanics-core-facility-agreement/download#page=2), [Penn rates](https://www.med.upenn.edu/pcmd/biomechanics-rates).
- Keep #36 and #38 blocked. The rate check adds evidence for #176 and warrants no separate issue. The private Atlas destination remains unverified under #150.

## 2026-12-17: Model fallback after the collaboration brief

- Start [P1 #177](https://github.com/lurifaxel/eds/issues/177) for M1. Five issues are runnable, ten are blocked, and no pull requests are open at checkpoint `f932764`.
- D102 leaves human model access and assay costs unresolved. Compare existing models by mechanism, endpoint and documented access. Select one fallback for a specific claim, or name the missing prerequisite if none qualifies.
- [#179](https://github.com/lurifaxel/eds/issues/179) addresses measurement choice. Model scope determines which endpoint comparison will be informative. #178 tests post-baseline reversal, #180 addresses intact-allele output, and #181 compares compensation hypotheses. None has a new source that changes the immediate model decision.
- A bounded search for a stem-cell registry fallback surfaced the published JHUi007-A and JHUi007-A-1 patient and isogenic pair in vascular EDS. These lines concern a COL3A1 missense variant and a vascular smooth muscle phenotype. The search did not verify a corresponding COL5A1 dermal resource. [Primary study](https://doi.org/10.1016/j.scr.2026.103945).
- Keep #36 and #38 blocked. A fallback appraisal does not establish model access or qualify an assay. The search does not warrant a separate issue. The private Atlas destination remains unverified under #150.

## 2026-12-17: Mechanical loading as an endpoint control

- A distinct T03/T05 search for post-baseline functional improvement surfaced the already catalogued corneal injury model and COL5A1 natural-history review [S16; S330].
- Powell et al. reported greater tensile strength in some mechanically loaded human engineered-skin constructs than in unstrained controls. The constructs included keratinocytes and collagen scaffolds. The design tested loading during culture and had no established cEDS defect [S471].
- Under #179, record loading and restraint as potential sources of variation if an engineered-skin endpoint remains viable. Strength differences could reflect cell state or scaffold remodeling.
- #177 stays first because model eligibility defines assay relevance. #179 is the strongest alternative. The source check warrants no new issue, intervention priority, or blocker change.

## 2026-12-17: Separate measurement precision from donor variation

- Start [#179](https://github.com/lurifaxel/eds/issues/179). Four P1 tasks are runnable, ten are blocked, and no pull requests are open at `2d5c894`.
- D103 leaves both human and mouse model access unverified. Compare endpoints against the intended human dermal claim and the conditional mouse claim. Name the minimum missing evidence if neither warrants selection.
- Schillers et al. reported improved agreement after standardizing atomic force microscopy calibration on polyacrylamide gels and MDCK cells. If this method enters #179, compare instrument repeatability separately from variation across culture days and donors. Its precision does not transfer to fibroblast matrices or cEDS. [Primary study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5505948/).
- [#181](https://github.com/lurifaxel/eds/issues/181) is the strongest alternative. An endpoint shortlist helps distinguish a meaningful functional test from a change in matrix appearance. #178 and #180 remain distinct checks on timing and intact allele evidence.
- Keep #36 and #38 blocked. This comparison warrants no new issue. The private Atlas destination remains unverified under #150.

## 2026-12-17: Compare functional benefit and adverse remodeling after #179

- Start [P1 #181](https://github.com/lurifaxel/eds/issues/181) for M3 and M4. Three issues are runnable, ten are blocked, and no pull requests are open at `b1ae86a`.
- Use D104 to test which compensation claim has a suitable functional measure and adverse outcome. If none qualifies, name the minimum evidence that would change the decision.
- A bounded T03/T05 search found two primary fibromodulin papers reporting tensile strength and scar size in acute wounds. The overlapping authors limit claims of independent replication. The studies do not establish benefit in COL5A1 cEDS or reversal of an established defect. Use them as an adjacent example of measuring benefit and adverse remodeling together. [Rodent and porcine studies](https://pubmed.ncbi.nlm.nih.gov/29201497/), [red Duroc study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5867110/).
- [#180](https://github.com/lurifaxel/eds/issues/180) is the strongest alternative. An intact allele strategy still needs assembly and function evidence. [#178](https://github.com/lurifaxel/eds/issues/178) remains the separate timing check. No new public perturbation result warrants displacing these tasks.
- Keep #36 and #38 blocked. No separate issue or priority change. The private Atlas destination remains unverified under #150.

## 2026-12-17: Separate intact allele output from broad changes in secretion

- Start [P1 #180](https://github.com/lurifaxel/eds/issues/180) for M3. Two issues are runnable, ten are blocked, and no pull requests are open at `a70e509`.
- A case for advancement requires evidence linking the intact allele to assembled, secreted, and deposited collagen V and a relevant function. If evidence stops upstream, name the first measurement needed and park the strategy with a trigger.
- A bounded T01/T02 search found a non-cEDS study that reported lower COL5A1 protein alongside several other matrix proteins in secretome measurements after blocking collagen export. It links mass spectrometry data to PXD041678. This is a measurement precedent for separating chain output from broad secretion changes. Neither chain-specific assembly nor dataset sample mapping was verified in this scan. [Primary study](https://pubmed.ncbi.nlm.nih.gov/38658535/), [PRIDE record](https://www.ebi.ac.uk/pride/archive/projects/PXD041678).
- [#178](https://github.com/lurifaxel/eds/issues/178) is the backup for M6. A genotype-linked post-baseline functional contrast could change the timing decision. The scan returned previously reviewed injury studies, including the macrophage infarct study [S321].
- Keep #36 and #38 blocked. The precedent warrants no separate issue or priority change. Atlas publication was skipped because the owner-only destination remains unverified under #150.

## 2026-12-17: Skin equivalents as a possible fallback after #180

- Start [P1 #178](https://github.com/lurifaxel/eds/issues/178) for M6. One issue is runnable, ten are blocked, and no pull requests are open at `9f7e232`.
- A controlled improvement after documented dysfunction would inform future intervention timing. If the check finds no qualifying contrast, retain prevention and acute repair as separate claims.
- The [2024 Colorado conference abstract](https://www.jidonline.org/article/S0022-202X%2824%2900887-X/pdf#page=1) reports work on candidate COL5A1 and TNXB variants in EDS-derived iPSCs. The journal abstract gives no variant identity, haploinsufficiency evidence, functional results, or access terms.
- The [2026 Colorado abstract](https://www.jidonline.org/article/S0022-202X%2826%2901944-5/pdf#page=1) reports collagen fibril organization after intervention in hEDS skin equivalents. It does not report tensile function or a genotype-confirmed COL5A1-haploinsufficiency comparison.
- A skin equivalent could inform T01, T04, or T05 if a future report establishes the allele mechanism and functional contrast. Authorized access and reproducibility would still be needed to qualify a fallback.
- D105 and D106 leave T03 compensation and T01/T04 restoration without evidence for validation investment. T02 screening still lacks an identifiable disease contrast or a specific assay decision.
- No separate issue, runnable backup, or priority change. The strongest conditional fallback is M1 and M3 work under #36 if qualified model and assay access is confirmed. Keep #36 and #38 blocked.
- Atlas synchronization remains blocked under [#150](https://github.com/lurifaxel/eds/issues/150). The recorded route has no approved publication destination. No Sites call was made.

## 2026-12-18: Tensile-test quality controls after #178

- At `4bdff9f`, [#178](https://github.com/lurifaxel/eds/issues/178) is merged and closed. All ten open issues are blocked. No pull requests are open. There is no runnable task or backup.
- For M3, could strain maps help distinguish a construct failure from a measurement artifact near its supports? If matched records reliably distinguish them, consider failure location as a quality check alongside tensile strength. If they cannot, retain the current endpoint ranking and document the limitation.
- Demontis et al. paired bulk tensile measurements with digital image correlation in native and decellularized human fascia lata. The study observed localized strain near the test constraints. The Figshare record lists 34 text files, 12 movies and one workbook. Its API lists no reuse license. No files were downloaded or analyzed. [Primary study](https://pubmed.ncbi.nlm.nih.gov/41159263/), [Figshare record](https://doi.org/10.6084/m9.figshare.29626358.v1).
- The fascia data provide a possible quality-control precedent. Fascia and self-assembled dermal rings have different geometry and boundary conditions. Revisit only if an authorized ring assay makes failure location a decision, reuse terms are verified, and synchronized load and imaging records are available. This check warrants no issue.
- The strongest alternative remains M1 and M3 under [#36](https://github.com/lurifaxel/eds/issues/36) when model access and assay qualification are documented. Under T03, [#38](https://github.com/lurifaxel/eds/issues/38) needs shared safeguards and a qualified functional contrast. [#122](https://github.com/lurifaxel/eds/issues/122) is a conditional cell-free alternative with separate laboratory and reagent gates.
- T01/T04 intact-allele ranking needs a productive output-to-function comparison under D106. T02 needs an identifiable disease contrast or a specific assay decision. T05 needs a genotype-relevant functional result. D097's allocation stands. Reassess when access changes or a decision-relevant source appears.
- Live Atlas metadata showed custom owner-only access, one owner grant, no groups or external viewers, and no attached Page. No Atlas content was accessed or published. The public route in [#150](https://github.com/lurifaxel/eds/issues/150) still needs owner authorization.

## 2026-12-18: Evidence registry integrity before reuse

- At `5f7ef24`, all ten open issues are blocked and no pull requests are open. GitHub searches found no issue covering these registry failures.
- Three of five registry tests fail. E49 differs in capitalization. Unquoted commas shift fields in E156, E158, E219, and E220. The 465 source rows contain 448 distinct URLs. Eleven URLs are repeated.
- Recommend one P2 maintenance task before the next automated synthesis. Verify malformed records against the underlying reports and preserve historical source IDs through a documented mapping. Require all registry checks to pass.
- The researcher opened [issue #182](https://github.com/lurifaxel/eds/issues/182) with these completion criteria.
- If a record cannot be reconciled, document the affected citation and use the underlying report for interpretation. The apparent structural defects warrant no change to scientific conclusions without checking those reports.
- The strongest scientific alternative remains model access and assay qualification under [#36](https://github.com/lurifaxel/eds/issues/36). Its prerequisites remain unresolved. Keep [#38](https://github.com/lurifaxel/eds/issues/38) blocked and retain D097's allocation.

## 2026-12-18: Zebrafish soft-tissue function after #182

- At `33d42f1`, [#182](https://github.com/lurifaxel/eds/issues/182) is closed. All ten open issues are blocked, including operational [#150](https://github.com/lurifaxel/eds/issues/150). No pull requests are open. Searches for zebrafish and the reported Ghent line identifier found no duplicate issue.
- **M1 and M2.** Could existing heterozygous zebrafish support a functional baseline while dermal cells remain inaccessible? A repeatable deficit with documented access could justify a limited nonhuman fallback under D103.
- **Ghent.** The 2025 funder report describes cmg109 (5-bp exon 8 deletion) and cmg111 (1-bp exon 10 duplication); both predict premature stops. Heterozygotes in both lines had lower total `col5a1` RNA, but this does not prove nonsense-mediated decay or functional haploinsufficiency. Tested antibodies did not detect collagen V. Five-day heterozygous movement and adult cmg109 movement, frequency, and distance showed no detected differences. Five-day cmg109 muscle staining also showed no detected genotype difference. Null results do not establish equivalence. Soft-tissue mechanics, transmission electron microscopy, and bulk RNA sequencing were future work. Figures 4, 5, and 8 label every plotted dot as one fish. Exact group counts and independent-clutch replication remain unclear; fish-level dots do not establish independent biological replication. [2025 funder progress report, pp. 141–146](https://www.fmre-gske.be/pdf/jaarverslag_2025.pdf#page=141).
- **Cardiac discrepancy.** The report prose says 3-dpf heart-rate, ejection, output, and ventricular measures showed no significant genotype differences. Figure 7B marks the wild-type versus heterozygous systolic-volume comparison with an asterisk. Its legend gives no test, p-value, or multiplicity correction. Keep this result unresolved; do not call it either a confirmed difference or an unqualified null.
- **Calgary.** The published ca109 allele is a 4-bp deletion and reported null. Under normal conditions, 0/39 heterozygotes and 0/11 wild types showed trunk hemorrhage; homozygotes showed 3/25. The report states both `col5a1` copies had to be lost for the phenotype. This embryonic vascular result does not establish a heterozygous dermal mechanical deficit. ZFIN's “no data available” source field does not prove that the line is inaccessible. [Primary study, Figure 6](https://doi.org/10.1371/journal.pgen.1008800), [ZFIN genotype record](https://zfin.org/ZDB-GENO-220908-11).
- **Review and ranking.** Independent AI review confirmed the key observations and identified omitted null findings and the cardiac inconsistency; these are now recorded in E250–E251. Keep the conditional mouse fallback and D097 allocations. Revisit fish only when reproducible adult heterozygous soft-tissue measurements, sample provenance, and lawful strain access are documented.
- **Alternatives.** [#36](https://github.com/lurifaxel/eds/issues/36) remains first if authorized human model and assay access changes. [#38](https://github.com/lurifaxel/eds/issues/38) and [#122](https://github.com/lurifaxel/eds/issues/122) retain their separate material, laboratory, and review requirements. T04 needs productive allele output linked to function. T02 needs an identifiable contrast or concrete validation choice. T05 needs a genotype-relevant regeneration result. No new issue is warranted. Atlas publication was skipped under #150 because the publication route remains unverified.

## 2026-12-18 Abdominal pain and bowel function

Preliminary scoping for [#183](https://github.com/lurifaxel/eds/issues/183), accessed 2026-12-18. Public articles and abstracts only. No datasets copied or reuse rights assumed.

- [Ritelli et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7393722/) report defecatory dysfunction and unexplained abdominal pain in molecularly confirmed cEDS. Check denominators and objective measurements before interpreting mechanisms.
- Start with constipation. [One referred female hEDS/HSD cohort](https://pubmed.ncbi.nlm.nih.gov/35758859/) showed more rectal hyposensitivity despite similar delayed transit rates. [Another study](https://pubmed.ncbi.nlm.nih.gov/36564719/) found comparable sensory levels and less anal relaxation. Compare referral criteria, measurement protocols and controls before extrapolating.
- Ask whether rectal wall distensibility explains altered volume thresholds. Similar pressure thresholds despite different volumes would weaken a sensory-only explanation.
- Backup question from the [EDS-HT water challenge](https://pubmed.ncbi.nlm.nih.gov/28568908/). Does upper abdominal pain track stomach contractions, emptying or neither? A water challenge cannot establish meal responses.
- Separate symptoms associated with stool changes from meal-related or posture-related symptoms. Check medication exposure and competing GI conditions. No cEDS mechanism selected.

## 2026-12-18 Unexplained abdominal pain

[Issue #184](https://github.com/lurifaxel/eds/issues/184) scopes pain independently of bowel dysfunction. Public records accessed 2026-12-18. No data copied or reuse rights assumed.

[Ritelli et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7393722/) report unexplained abdominal pain in 16% of their cEDS cohort. Verify how the label was assigned before interpreting it.
[Somatosensory profiling in cEDS](https://pubmed.ncbi.nlm.nih.gov/37380025/) motivates checking whether any study links sensory measures to abdominal pain specifically.
Compare cEDS groups with and without abdominal pain. Look for localization, movement triggers, visceral associations and effects on daily activities.
Keep missing investigations distinct from documented negative results. No pain mechanism selected.

## 2026-12-19 Eating difficulty and meal-related pain

[Issue #185](https://github.com/lurifaxel/eds/issues/185) prioritizes symptom relief. Public records checked 2026-12-19. No datasets copied or reuse rights assumed.
Check whether [cEDS symptom reporting](https://pmc.ncbi.nlm.nih.gov/articles/PMC7393722/) links pain and eating difficulty within individuals. Separate [hEDS/JHS referrals](https://pubmed.ncbi.nlm.nih.gov/38747032/) from molecular cEDS.
Use the [AGA review](https://pubmed.ncbi.nlm.nih.gov/40387691/) for source discovery and the [functional dyspepsia trial](https://pubmed.ncbi.nlm.nih.gov/26538208/) for indirect outcome comparisons.
A lower pain score could reflect fewer meals. Check actual intake alongside pain and distinguish measured nutrient tolerance from daily nutrition. No intervention selected.

## 2026-12-19 In-loop leadership pass before #185: shared source base of the three GI issues

Leadership pass delegated by `research-loop`. Live queue verified with `gh api` on 2026-12-19: 13 open issues, three unblocked ([#185](https://github.com/lurifaxel/eds/issues/185), [#184](https://github.com/lurifaxel/eds/issues/184), [#183](https://github.com/lurifaxel/eds/issues/183), all P1/T03), ten blocked, zero open pull requests. Public records only; nothing downloaded and no reuse rights assumed. No substantive extraction performed.

- **Decision.** Keep [#185](https://github.com/lurifaxel/eds/issues/185) next, as STATUS.md hands off and D110 records. Nothing found here reverses that. #185 is the only one of the three with an evidence base broad enough to produce a comparative deliverable rather than a documented null, and it is the only one whose co-primary outcomes (meal-related pain and adequate intake) are not already owned by another live issue.
- **Registry gap, acted on.** [Ritelli et al. 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7393722/) is the sole molecularly confirmed cEDS source cited by all three issues, and it appears nowhere in `registries/sources.csv` or `registries/evidence.csv`; it is referenced only in this log. Six of the seven GI sources cited across #183/#184/#185 are unregistered; only the [AGA review](https://pubmed.ncbi.nlm.nih.gov/40387691/) is present. Whichever issue runs first should register the cohort once and record one reusable extraction — denominator, question wording, recall window, age, family clustering, documented investigations, and whether any symptom pair is reported within individuals — for #184 and #183 to consume instead of re-deriving. All three currently scope their own extraction of the same paper.
- **Independence caveat, material to the #184 and #183 stopping rules.** The 2020 75-person cohort and [Ritelli et al. 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3653713/) (40 classic EDS patients, *Orphanet J Rare Dis* 8:58) share authors and the same Brescia centre, so they are plausibly overlapping rather than independent cohorts. Patient overlap is unverified and must be checked before either is treated as replication. The 2013 paper does distinguish mechanism directly — of 21 COL5A1 variants, 16 are predicted to trigger nonsense-mediated decay and cause haploinsufficiency, 5 are structural, and both COL5A2 variants are in-frame exon-skipping changes the authors link to a dominant-negative effect — which is the mechanism split AGENTS.md requires and which the 2020-only scoping does not supply. Its GI content is thin (gastro-oesophageal reflux 6/40, hernias 4/40, with constipation and anal fissures in individual case descriptions) and it reports no abdominal pain frequency. Its abstract says 25 of 28 probands carried a COL5A1 or COL5A2 variant while its results say 26 of 28; this conflict is unresolved and the figure should not be cited until checked against the article.
- **Comparator absent from all three issue bodies.** [Nelson et al. 2015](https://pubmed.ncbi.nlm.nih.gov/26376608/), *Neurogastroenterol Motil* 27(11):1657–66, reviews 687 EDS patients from 20 years of Mayo Clinic genetics records and reports the classic subtype separately (43/73 with gastrointestinal manifestations). It pairs symptoms with objective physiology — abnormal gastric emptying 17/76, abnormal colonic transit 13/46, rectal evacuation disorder confirmed in 18/30 with anorectal manometry — which is the symptom-by-measure pairing #183 asks for and the only such source identified so far that breaks out a classic group. Limits are severe and disqualify it as cEDS mechanism evidence: subtypes are clinical labels from 1994–2013 records under pre-2017 nosology with no molecular confirmation, so they cannot be mapped to COL5A1 haploinsufficiency and must not be reclassified; ascertainment is retrospective and tertiary-referral; and the physiology denominators are small selected subsets of those tested, not the cohort. Its 56.1% any-abdominal-pain figure also sets a definitional contrast against the 16% *unexplained* abdominal pain in the 2020 cEDS cohort — a difference in case definition and ascertainment, not necessarily in prevalence. That contrast belongs in #184 before extraction.
- **Eating-difficulty comparator for #185.** [Zeitoun et al. 2013](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3838387/), *PLoS ONE*, surveyed a French national EDS cohort (212 invited, 134 analysed) using the Gastrointestinal Quality of Life Index and reported dysphagia in 62.6%, with restricted eating and eating speed scored. It is the closest available source to #185's eating-difficulty outcome, and it also demonstrates #185's central gap: diagnosis was clinical by Villefranche criteria with no genetic confirmation, only 11 participants were classical type, intake and nutrition were not analysed beyond baseline weight and BMI, and the comparison used a historical control population of 238 rather than a concurrent control. Cross-sectional symptom scores cannot separate pain relief from eating less.
- **Challenge to the current plan.** #183, #184 and #185 place the whole unblocked P1 allocation on one centre's cEDS cohort. Because #183 and #184 both require independent replication before calling a deficit or a pain feature reproducible, and no second independent molecular cEDS GI cohort was found, both are predictable now to terminate in their fallback route — specifying the smallest missing comparison. That is a legitimate completion, but the marginal information gain of running them as two further full reviews after #185 is low and largely duplicated. Recommend reassessing whether #183 and #184 should be collapsed into one re-scoped review once #185 reports, rather than run in sequence. No new issue is warranted; these sources belong inside the three existing issues.
- **Beyond the queue.** No cross-track route was found that avoids the standing laboratory dependency. The ten blocked issues are unchanged and no documented prerequisite moved, so #36 and #38 stay blocked and no track score or allocation changes. The searches above are new to this log; the 2026-12-18 and 2026-12-19 entries did not cover Nelson, Zeitoun or the 2013 Brescia cohort.

## 2026-12-19 In-loop leadership pass after #185: collapse the two remaining GI issues onto one unexploited dataset

Leadership pass delegated by `research-loop`, after [#185](https://github.com/lurifaxel/eds/issues/185) closed and merged at `9b4a8ac`. Live queue verified with `gh api` on 2026-12-19: 12 open issues, two unblocked ([#184](https://github.com/lurifaxel/eds/issues/184), [#183](https://github.com/lurifaxel/eds/issues/183), both P1/T03), ten blocked, zero open pull requests; #185 confirmed closed 2026-12-19T23:16:26Z. Public records only; nothing downloaded and no reuse rights assumed. No substantive extraction performed. This entry reassesses the collapse question the [pre-#185 pass](#2026-12-19-in-loop-leadership-pass-before-185-shared-source-base-of-the-three-gi-issues) left open.

- **The pre-#185 prediction is now verified, not predicted.** That pass argued #183 and #184 were both *likely* to terminate in their fallback route because no second independent molecular cEDS GI cohort exists. The #185 extraction of [Ritelli et al. 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7393722/) settles it from the accessible text: "Documented investigations: None described for GI features" and "Symptom pairs within individuals: Not reported". #183 asks which cEDS GI symptoms have reproducible *functional correlates*; the sole molecularly confirmed cEDS GI source documents no objective GI investigation at all, so as written #183 can only re-derive a null. #184 asks what distinguishes abdominal-wall, visceral and central pain; the same source gives no localization, trigger, intensity, pain-day or interference data, so its three competing predictions are not discriminable from it either. Running both as separate narrative reviews would produce two reports over the same four or five papers (Ritelli 2020 and 2013, Nelson 2015, Zeitoun 2013, the two referred hEDS/HSD anorectal studies) and the same fallback deliverable twice.
- **One unexploited public input changes what is answerable, and it serves both issues.** [Additional file 1](https://pmc.ncbi.nlm.nih.gov/articles/instance/7393722/bin/13023_2020_1470_MOESM1_ESM.xls) of Ritelli 2020 is `13023_2020_1470_MOESM1_ESM.xls` (455 KB), captioned "Clinical and molecular features of all cEDS patients"; [Additional file 2](https://pmc.ncbi.nlm.nih.gov/articles/instance/7393722/bin/13023_2020_1470_MOESM2_ESM.docx) is `13023_2020_1470_MOESM2_ESM.docx` (71.4 KB), "Multisystemic features in the cEDS patients' cohort by sex and age". Both are listed as direct downloads under CC BY 4.0 with no login or payment prompt (supplementary listing verified 2026-12-19 from the article page; stored copy retrieved 2026-11-05). #185 named these files "the genuine remaining gap", and four successive scopings (#183, #184, #185, the pre-#185 pass) have all deferred them. If Additional file 1 is patient-level and carries the eleven GI features the article says were assessed "in almost all" patients, a single joined extraction could decide, within one cohort, (a) whether GI features co-occur within individuals, which is the within-person linkage both #184 and #185 record as absent, (b) the per-feature denominators, including the 26.3% delayed-transit figure that #185 showed fits no integer over 75, and (c) whether GI features distribute across predicted haploinsufficiency and dominant-negative variants, which is the mechanism split AGENTS.md requires and which no accessible narrative text supplies. The file's actual columns are unverified here and the extraction may find no GI items, in which case both issues close through the fallback route in one pass instead of two. Either outcome is decision-relevant; a further narrative review of the same abstracts is not.
- **Data handling is the binding constraint, not access.** Additional file 1 is published open-access, so it is public rather than restricted, but it is sample-level data on a rare-disease cohort of 75 people from one referral centre, 31 of them relatives. Under AGENTS.md it belongs in `data/issue-184-ceds-gi-phenotype/`, must stay out of Git, issue comments, pull requests and CI, and only aggregate counts and denominators may be reported. Re-identification risk from joining variant and multisystem features in a small single-centre cohort is a real limit on what may be published, and the re-scoped issue says so.
- **Decision: collapse into #184, close #183 as subsumed.** #184 is kept because STATUS.md hands off to it, D109 directs starting it first, and its question is the one the new dataset could actually move. Its scope now carries both axes, with the deliverable required to report pain phenotype and bowel physiology separately and to infer neither from the other, which preserves the concern behind D109 that a bowel-first framing would miss pain without bowel dysfunction. See [D111](decisions.md). Nothing is lost from #183: its sources, its [Nelson comparator](https://pubmed.ncbi.nlm.nih.gov/26376608/) and its acceptance criteria move into #184 and its leadership comment stays readable on the closed issue.
- **#185's new instrumentation evidence qualifies the re-scoped question.** [Topan 2026](https://doi.org/10.1016/j.clnu.2025.11.022) (425 hEDS/HSD adults) and Topan 2024 (680) show that intake, an ARFID fear-of-eating screen and a GI pain item are already measured together at scale in EDS, with pain not differing across dietary patterns (p=0.69). So the smallest missing comparison that #184 specifies should no longer be a pain-only outcome: restriction driven by fear or avoidance would be missed, and the instrument set to name is intake plus an ARFID screen plus pain. Those cohorts are hEDS/HSD with no variant data and cannot be read across to cEDS.
- **End-condition for the GI line, to stop it generating further reviews.** The skill directs reassessing the portfolio when repeated reviews change no decision. Three reviews have now converged on the same absence. After the re-scoped #184, open no further cEDS GI symptom review without new primary data: a prospective molecularly confirmed cEDS cohort pairing symptom instruments with objective physiology, authorized access to patient-level data beyond the published supplements, or an independent molecular cEDS GI cohort. A bounded check on 2026-12-19 surfaced no such second cohort, consistent with the pre-#185 pass and #185.
- **Alternative considered and rejected for now.** The Topan and CANDI-hEDS infrastructure suggests the realistic route to any patient-facing cEDS outcome is attaching to an existing instrumented EDS cohort rather than building one. That is an access and partnership question, it duplicates the #172 and #173 route, outreach is not authorized, and it cannot complete as a desk task. No issue opened. Revisit if a public instrumented EDS cohort documents molecularly confirmed cEDS participants or open per-participant data.
- **Beyond the queue.** No cross-track route was found that avoids the standing laboratory dependency. The ten blocked issues are unchanged, no documented prerequisite moved, #36 and #38 stay blocked, and no track score or allocation changes.

## 2026-12-20 Relief and specific comparisons

Owner requested follow-up under D112. Public abstracts and guidance checked 2026-12-20. No source files copied or reuse rights assumed.
The [Swedish draft](issue-185-symtomlindring.md) adds an indirect placebo comparison and adult triage guidance. The broader search and adverse-effect appraisal remain pending.
Use [gastric accommodation](https://pubmed.ncbi.nlm.nih.gov/33528850/) and [water challenge](https://pubmed.ncbi.nlm.nih.gov/28568908/) as contrasting inputs for #186.
For #187 compare [cEDS somatosensation](https://pubmed.ncbi.nlm.nih.gov/37380025/) with [rectal sensation](https://pubmed.ncbi.nlm.nih.gov/35758859/) and [contrary results](https://pubmed.ncbi.nlm.nih.gov/36564719/). Require pain-specific measures.
For #188 examine [POTS glucose responses](https://pubmed.ncbi.nlm.nih.gov/35232225/) separately from [EDS symptom reports](https://pubmed.ncbi.nlm.nih.gov/24968706/).
For #189 assess whether [indirect abdominal wall diagnostic evidence](https://pubmed.ncbi.nlm.nih.gov/23180371/) discriminates causes beyond localization. None establishes a cEDS treatment.

## 2026-12-20 In-loop leadership pass after #184: does the new four-issue GI queue clear D111's end condition?

Leadership pass delegated by `research-loop`, after [#184](https://github.com/lurifaxel/eds/issues/184) merged and closed at `eedb778` (closed 2026-12-20T08:22:12Z). Live queue verified with `gh api` on 2026-12-20: 15 open issues, five unblocked ([#185](https://github.com/lurifaxel/eds/issues/185) P0, [#186](https://github.com/lurifaxel/eds/issues/186) and [#187](https://github.com/lurifaxel/eds/issues/187) P1, [#188](https://github.com/lurifaxel/eds/issues/188) and [#189](https://github.com/lurifaxel/eds/issues/189) P2, all T03), ten blocked, zero open pull requests; [#183](https://github.com/lurifaxel/eds/issues/183) confirmed closed 2026-12-19T23:22:13Z. #186 and #187 had empty comment threads at the time of this pass. A concurrent session created #186-#189 under [D112](decisions.md) and is working #185; nothing here touches #185 or its branch. No substantive research or extraction performed.

- **Verdict on the end condition: formally distinct, substantively the same pattern.** D111 says to open no further cEDS GI symptom review without new primary data, and names three resume triggers: a prospective molecularly confirmed cEDS cohort pairing symptoms with objective physiology, authorized patient-level access beyond the published supplements, or an independent molecular cEDS GI cohort. **None of the three has fired.** #186-#189 are not symptom-prevalence reviews — they ask whether a *measure* discriminates competing explanations (M3), on instrumented adjacent populations — so they are not a verbatim re-run of #183/#184. But all four carry the identical acceptance clause "Require a direct controlled cEDS association before prioritizing it for cEDS. Otherwise document the missing comparison and stop," and #184 and #185 jointly establish that no such association exists for any GI measure: the sole molecularly confirmed cEDS GI cohort documents no objective GI investigation of any kind (S499). The terminal branch of all four is therefore already determined, and the missing comparison they would document is already written out in #184's Decision section. Expected information gain on any cEDS decision is near zero for all four as written.
- **The one residual that is genuinely not duplicated.** #184 named its own smallest missing comparison but left the measurement side of it unappraised: it says "ideally with transit and anorectal testing" with no M3 appraisal of specificity, reproducibility, recovery or a meaningful effect threshold, and the two available anorectal sources ([35758859](https://pubmed.ncbi.nlm.nih.gov/35758859/), [36564719](https://pubmed.ncbi.nlm.nih.gov/36564719/)) disagree with each other on sensation and relaxation. [M3](validation-roadmap.md) must be settled before M4, and [#179](https://github.com/lurifaxel/eds/issues/179) performed exactly this service for the dermal endpoint. That is one bounded question, not four, and #187 is the issue closest to it. Recommendation: consolidate the measurement question onto a re-scoped #187 and demote the rest, rather than run four reviews or close owner-requested work.
- **#184 materially changes what #186 should ask, and its premise symptom is unrecorded in cEDS.** The Ritelli 2020 workbook codes eleven GI features and *none* of them is early satiety, nausea or bloating; the coded features are dysphagia, gastroesophageal reflux, hiatal hernia, defecatory dysfunction, food intolerances, dolichocolon, delayed transit, inflammatory bowel disease, confirmed celiac disease, unexplained abdominal pain and visceroptosis. So "early fullness" has no documented prevalence in molecular cEDS at all, not even a rate to anchor a measure against. #186 also instructs "Reuse #184 for symptom mapping": #184 supplies per-feature denominators and within-person co-occurrence but no meal relation, timing, severity or intake data whatsoever, so that reuse instruction over-promises and was corrected on the issue. #186 should either anchor on a feature the cohort actually codes, or state plainly that it is a non-cEDS measurement appraisal with no read-across.
- **#184 materially changes what #187 should ask, and sharpens it.** #184 produced the first statistically supportable within-cohort GI association in molecularly confirmed cEDS — defecatory dysfunction with delayed transit, exact Fisher p = 1.1e-05 on the 44 mutually unrelated individuals, 1.6e-04 after Bonferroni over fifteen pairs — and named that pair the candidate target. It also found unexplained abdominal pain in 12/75, all twelve of whom carry at least one other core bowel feature and none of whom has pain without one. That re-aims #187 away from "visceral pain sensitivity versus skin sensitivity" and onto the decision-relevant question: whether anorectal and transit measures discriminate the defecatory-dysfunction/delayed-transit pair, and whether pain tracks it. #184 further records that no cEDS source documents rectal compliance, sensation, pelvic-floor coordination or transit testing, so #187's deliverable is an instrument appraisal, not an association hunt. Both re-scopes recorded as issue comments.
- **#189's stated premise does not exist.** Its body asks for "diagnostic discrimination beyond #184 localization". #184 reports presence of unexplained abdominal pain only — "no localisation, trigger, intensity, days or interference" — and concludes that wall, visceral and central pain cannot be distinguished from any cEDS source. #189 therefore re-asks the question #184 answered negatively, from a starting point that is absent. Demoted P2 to P3. #188 keeps P2: it is thin and both its sources are non-cEDS, but it is the one distinct axis among the four, whereas #189 restates an answered one.
- **Allocation: the four issues displace no runnable laboratory work, and that is the problem rather than the defence.** Every non-GI open issue carries `Blocked` — #36, #37, #38, #70, #71, #87, #122, #140, #3 and operational #150 — verified live. So the criticism that four GI issues starve the T01/T03 laboratory core is factually wrong: nothing in that core is runnable. The real cost is that the loop has now spent #183, #184, #185 (twice) and two leadership passes on one axis whose terminal answer is established, and #186-#189 would extend that to nine. The binding constraint on the entire portfolio is #36's model and assay access, which is blocked on outreach that is not authorized. The highest-value item available is therefore not on the queue and is not a research task: an owner decision on whether to authorize the Ghent inquiry drafted under [#172](https://github.com/lurifaxel/eds/issues/172) and the costed request under [#176](https://github.com/lurifaxel/eds/issues/176). It costs no research effort and is the only route that moves M1. Recorded here as a blocker for the owner; no outreach performed or prepared.
- **Ranked work order after this pass.** #185 (P0, owned by the concurrent session, untouched here); then re-scoped #187 as the single consolidated GI measurement appraisal; then #186 at P2 with its premise corrected; then #188 at P2; then #189 at P3. D112's relative priorities were set by the concurrent session, not by the owner, so re-prioritising within the owner's four requested comparisons is in scope; none was closed, because D112 records the owner as having requested all four.
- **Beyond the queue.** No cross-track route was found in this pass that avoids the standing laboratory dependency, and none was searched for beyond the queue inspection: this pass was spent on the allocation question the four new issues raise. No new issue is warranted; the backlog grew by four today. No track score or allocation changes; #36 and #38 stay blocked. Atlas synchronization skipped again under [#150](https://github.com/lurifaxel/eds/issues/150), whose publication route remains unverified; no Sites or Atlas call was made.

## 2026-12-21 In-loop leadership pass after the issue 70 seed-site report: a human dosage route that needs no cells

Leadership pass delegated by `research-loop`. Live queue verified with `gh api` on 2026-12-21: 13 open issues before this pass, four unblocked ([#70](https://github.com/lurifaxel/eds/issues/70) P2, [#186](https://github.com/lurifaxel/eds/issues/186) and [#188](https://github.com/lurifaxel/eds/issues/188) P2, [#189](https://github.com/lurifaxel/eds/issues/189) P3), nine blocked, zero open pull requests; [#187](https://github.com/lurifaxel/eds/issues/187) and [#185](https://github.com/lurifaxel/eds/issues/185) confirmed closed. All 116 issues were dumped and searched for duplicates before writing. Public records only; nothing downloaded and no reuse rights assumed. No substantive research or extraction performed. Nothing derived from the privately shared miR-29 miR-CLIP workbook was read, quoted or committed, and the researcher's `research/issue-70-mir29-seed-sites` branch was not touched.

- **The gap found, and it is in T01's core rather than at its edge.** [research/collagen-v-dose-function.md](collagen-v-dose-function.md) (#42) concludes that no transferable collagen V restoration threshold can be estimated, and [ROADMAP.md](../ROADMAP.md) instructs that T01 thresholds must not be set from mouse loss-only studies. Every study #42 tabulates reduces `Col5a1` or compares loss genotypes. A separate human literature runs in the **opposite** direction — common COL5A1 3' UTR variants reported to raise mRNA stability, with associated in vivo mechanical measurements — and **none of it is anywhere in this repository**: rs12722, rs13946, tendinopathy and "mRNA stability" return zero hits across all 116 issues, `registries/sources.csv`, `registries/evidence.csv` and every research document. Checked primary records on 2026-12-20/21: [Laguette et al. 2011](https://pubmed.ncbi.nlm.nih.gov/21609763/) (*Matrix Biol*; cloned patient 3' UTRs in a luciferase reporter, 69.0 ± 22.0% for the C-allele form against 90.6 ± 13.7% for the T-allele form, p<0.001, plus a reported hsa-miR-608 site); [Kirk et al. 2016](https://pubmed.ncbi.nlm.nih.gov/27717059/) (*Exp Physiol*; 80 males, rs12722 CT and TT about 30% greater quadriceps muscle-tendon stiffness at 50-60% MVC, nothing at low intensities); [Pabalan et al. 2018](https://pubmed.ncbi.nlm.nih.gov/30350114/) (*Sports Med Open*; meta-analysis in which rs12722 and rs13946 reached significance only after outlier treatment, pre-outlier I² up to 86%); and [the sceptical counterweight](https://pubmed.ncbi.nlm.nih.gov/37243491/). Filed as [#191](https://github.com/lurifaxel/eds/issues/191), P1, T01/T04. Already registered and not to be re-reviewed: [Zhang et al. 2018](https://pubmed.ncbi.nlm.nih.gov/28829698/) on `Col5a1` and miR-29b, in [col5a1-regulation.md](col5a1-regulation.md).
- **Those variants are not miR-29 variants, which matters.** dbSNP via E-utilities, GRCh38: rs13946 chr9:134,842,386, rs12722 chr9:134,842,570, rs3196378 chr9:134,843,036. Taking UTR position 1 as chr9:134,842,304 from the #75 map, those are UTR positions 83, 267 and 733, and **none falls inside any of the five mapped miR-29 sites** at 553-558, 1039-1045, 1079-1086, 1413-1420 and 1794-1800. rs1536482 (chr9:134,548,682) is about 294 kb away and outside the 3' UTR, and rs4919510 sits in *MIR608* on chromosome 10 and is not a COL5A1 variant. A lead-pass derivation, to be re-verified against sequence in #191. The consequence is stated in the issue: the tendon associations must not be read as miR-29 evidence; they are a separate 3' UTR mechanism.
- **The #70 report's own top next step is not runnable as written, so it was re-scoped rather than queued.** [#75](https://github.com/lurifaxel/eds/issues/75) attempted fibroblast 3'-end usage from PolyASite skin clusters and could not establish it; [#170](https://github.com/lurifaxel/eds/issues/170) attempted it from GTEx v9 long-read fibroblast data and concluded the transcript-reference question is not answerable there, stating that more gene-expression counts would not close the gap. A bounded GEO search on 2026-12-20 for human dermal-fibroblast long-read datasets returned one hit. Running it a third time would repeat a finished review. [#192](https://github.com/lurifaxel/eds/issues/192), P2, instead asks what the Ensembl 116 short-3' UTR model **is** — identifier, support level, flags, total length, and whether its annotated end coincides with a skin-supported PolyASite cluster in data already held. Nobody has recorded any of that. Only the unfavourable direction is decisive there, and it closes the miR-29 line cheaply.
- **Conservation filed at P3 as the oldest unclosed residual.** [#193](https://github.com/lurifaxel/eds/issues/193). #75 asked for conservation to be reconciled with the site map and it was never done; the #70 report lists it as not assessed. Subordinate to #192, because conservation of sites on an unexpressed UTR is moot. The preferred method is orthologous RefSeq 3' UTRs through E-utilities, since UCSC and TargetScan were unreachable from this session.
- **The atlas blocker has been cleared by the owner, and this was verified rather than assumed.** PR #190 merged at `e5352fd` on 2026-12-21T00:24 adds `scripts/build_static_atlas.py`, `site/src/` and a committed `site/dist/index.html`. `tests/test_static_atlas.py` passes (4 tests) and a rebuild reproduces the committed output byte for byte, so synchronization now reduces to re-running one script into a destination needing no external service or audience authorization. The builder reads `MISSION.md`, `ROADMAP.md`, `TRACKS.md`, `STATUS.md` and recent `decisions.md` only, never `data/`. [#150](https://github.com/lurifaxel/eds/issues/150) unblocked, `Blocked` removed and `P3` added; the private ChatGPT-site destination is untouched and still unauthorized, and no Sites or Atlas call was made.
- **Environment limit, recorded because it shapes what the next tasks can use.** This session's outbound network reached NCBI and GitHub only. `rest.ensembl.org`, `ftp.ensembl.org`, `hgdownload.soe.ucsc.edu`, `www.targetscan.org`, `gnomad.broadinstitute.org`, `www.ebi.ac.uk`, `rest.uniprot.org` and `www.encodeproject.org` were all refused by the proxy. Earlier issue-70 work reached Ensembl 116, so this may be specific to this session rather than general. #191, #192 and #193 each name an NCBI-only fallback for that reason, and each says to record a refusal rather than substitute an unverified source.
- **Beyond the queue, what was looked for and not filed.** Mendelian randomisation or eQTL-to-trait inference for COL5A1, 3' UTR variant depletion in gnomAD as a constraint signal, and biobank phenotype associations for the same variants were all considered; each is folded into #191 as an optional tiered extension rather than a separate issue, because each depends on hosts this session could not reach and none stands alone as a completable task. No new cross-track route was found that reaches M1 without human cells: #191 is a route around the cell dependency for the **threshold** question, not for M1 itself. The standing owner-decision item from the 2026-12-20 pass is unchanged.

## 2026-12-21 In-loop leadership pass after #192: the conservation residual, and the end of the unblocked queue

Leadership pass delegated by `research-loop`, on `main` at `8c9b18f` after [#191](https://github.com/lurifaxel/eds/issues/191) and [#192](https://github.com/lurifaxel/eds/issues/192) merged and closed (04:25:33Z and 04:50:13Z). Live queue verified with `gh api` (REST only) on 2026-12-21: **14 open issues, zero open pull requests**. Unblocked: [#193](https://github.com/lurifaxel/eds/issues/193) P3, [#70](https://github.com/lurifaxel/eds/issues/70) P2, [#186](https://github.com/lurifaxel/eds/issues/186) and [#188](https://github.com/lurifaxel/eds/issues/188) P2, [#189](https://github.com/lurifaxel/eds/issues/189) P3, plus operational [#150](https://github.com/lurifaxel/eds/issues/150) P3. Carrying `Blocked`: #36, #38 (P0), #37, #71, #122 (P1), #140, #3 (P2), #87 (P3). No substantive research performed; nothing from the privately shared miR-29 workbook was read or quoted; `research/issue-70-mir29-seed-sites` was not touched. Decision recorded as [D118](decisions.md#d118-discharge-193s-dependency-re-scope-it-and-make-it-the-last-substantive-task-of-this-cycle-2026-12-21).

- **#192's result makes #193 live rather than moot, which is the opposite of what the ranking assumed.** #193 was filed subordinate to #192 on the stated reasoning that "conservation of sites on an unexpressed UTR is moot." [D117](decisions.md#d117-partially-downgrade-the-70-short-3-utr-col5a1-caveat-on-structural-grounds-2026-12-21) resolved #192 by showing `ENST00001122498.1` encodes only the first 762 of 1,838 pro-α1(V) residues, stopping inside the triple-helical region with none of the C-terminal region, so it cannot supply a trimerisation-competent chain whatever its abundance. The long-3′ UTR models are therefore the only ones that can bear on functional collagen V output, and the five mapped sites sit on them. The dependency is discharged, not merely waited out. #193 promoted P3 to P2 and made the next task.
- **Three things in #193's body cannot be done as written, all because they point at the unpushed branch.** Checked directly on `main` at `8c9b18f`: `scripts/analyze_issue70_mir29_seed_sites.py` **is not present** — `scripts/` holds `analyze_col5a1_mir29_sites.py` and `analyze_mir29_datasets.py` only — and no `research/issue-70-*.md` exists. So the instruction to reuse that script's CDS-partition logic, and the deliverable "an addition to the #70 seed-site report", both reach only `research/issue-70-mir29-seed-sites`, which is unpushed and which no task may touch. The substitutes are on `main` and were verified: `scripts/analyze_col5a1_mir29_sites.py` carries the `CDS` flatfile regex, the `parse_genbank` length-and-range validation and the `scan_seed_sites` scanner for the 8mer, 7mer-m8, 7mer-A1 and 6mer classes, and `research/col5a1-mir29-transcript-map.json` carries the human site map from #75. The deliverable becomes a standalone companion plus a one-clause change recorded for #70's merge, which is the pattern #192 used.
- **The orthology source had to be re-specified, and this is the one methodological change with teeth.** `elink.fcgi?dbfrom=gene&db=gene&id=1289&linkname=gene_gene_orthologs` returns a linkset with **no `linksetdbs` at all** for COL5A1, so NCBI's ortholog link is not available through E-utilities. `api.ncbi.nlm.nih.gov`, which serves the NCBI Datasets v2 ortholog endpoint, was **refused by the proxy (403, `connect_rejected`)**, so the Datasets route is closed too even though it is an NCBI host. What does work: `esearch` and `efetch` on `eutils.ncbi.nlm.nih.gov` returned 2,708 RefSeq records for `COL5A1[gene]` and three for mouse `Col5a1[gene] AND "Mus musculus"[orgn]`. The task therefore prespecifies a species list and asserts orthology by gene symbol and organism, which is weaker than an alignment-based orthology call and must be stated as such rather than glossed. All four checks 2026-12-21, about 05:10 UTC.
- **Environment, re-verified rather than carried over.** NCBI `eutils` and GitHub reachable. `api.ncbi.nlm.nih.gov` refused. The hosts the preceding pass recorded as refused — Ensembl REST and FTP, UCSC, TargetScan, gnomAD, EBI, UniProt, ENCODE — were not re-probed, on the proxy's own instruction not to test which hosts work; they are treated as refused. The consequence for #193 is that the stronger methods it names as alternatives, phastCons or phyloP over the five GRCh38 intervals and the TargetScan conserved-site table, are unavailable, so the orthologue-presence route is the route and its limits are the task's limits.
- **Nothing was found beyond the queue, for the fourth consecutive pass.** No cross-track route reaches M1 without human cells. The two items #192 left open — transcript support level and independent 3′-end evidence — were considered as a new issue and rejected: both need Ensembl or the PolyASite atlas, neither is reachable, and D117 already carries them as resume triggers, which costs nothing and grows no backlog. The backlog grew by three issues yesterday and growth is being treated as a real cost; no issue was opened in this pass.
- **The honest end condition, recorded so the next pass need not re-derive it.** Of the six unblocked issues, #70 is blocked in substance on two owner decisions; #186, #188 and #189 have terminal branches already determined by #184 and #187, whose shared acceptance clause requires a direct controlled cEDS association that the sole molecularly confirmed cEDS GI cohort does not contain; #150 is operational and is discharged for this pass by the atlas rebuild. That leaves #193. **After #193 and its independent review, the correct action is a documented stop rather than another task.** The binding constraint on the whole portfolio remains #36's model and assay access, which is an owner authorisation and not a research problem.
- **Not re-examined here, deliberately.** D113's ordering of #188 before #186 within P2; the D112 allocations; and #189's P3 demotion. Nothing in #191 or #192 bears on any of them and re-litigating them would be a survey without new evidence.

## 2026-12-23 Leadership pass on the two P1 studies

Codex reviewed the live queue, public sources and [D122](decisions.md#d122-exploratory-portfolio-2026-12-23).
Both P1 issues were open and unblocked. Select #196 first and retain #195 as backup.
Review after the first P1 result. These are provisional judgments about the value of scoping.

- **[#196](https://github.com/lurifaxel/eds/issues/196), M3, priority score 3/3.** A peer-reviewed mouse study reports fewer cycles to failure in male Col5a1 heterozygous supraspinatus tendons under the same applied force as wild-type.
  Compare effective stress and specimen geometry before attributing the difference to damage accumulation.
  A same-group patellar tendon report offers a second context. Verify cohort overlap, injury status and whether it compares fatigue with peak failure.
  Separate damage and crack growth from reversible relaxation. Retain the conditional ring-strength endpoint from #179 unless credible incremental discrimination supports a companion measure.
  Tendon evidence can justify screening a dermal endpoint. Its transfer and measurement repeatability remain unresolved.
  [Connizzo et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4686235/) · [Carlson et al.](https://www.upoj.org/volume-30-june-2020/)
- **[#195](https://github.com/lurifaxel/eds/issues/195), M2, priority score 2/3 for this pass.** Ritelli includes referred probands and relatives with documented skin findings.
  Compare family-level eligibility, age at assessment, injury opportunity and ascertainment before interpreting discordance.
  Separate direct fragility from scarring and compare extensibility using consistent site and threshold.
  Keep unresolved variant mechanisms separate. Age at assessment cannot substitute for exposure history.
  Colman reports intrafamilial variability. Check whether comparable paired features and exposures are available before treating it as replication.
  Advance a replication proposal only after several independent families meet the prespecified checks. Document missing fields if the gate fails.
  [Ritelli et al.](https://link.springer.com/article/10.1186/s13023-020-01470-0) · [Colman et al.](https://pubmed.ncbi.nlm.nih.gov/34265140/)
- **Alternatives.** #197 could provide a more direct compensation anchor if tissue-matched collagen V and function are measured in the same model.
  #198 could inform producer coverage if local deposition and function are mapped together. #199 requires repeated within-person measures and usable injury timing.
  These P2 paths have less certain inputs. Model and assay access still block #36 and #38.
  This search supports the existing issues. The provisional scores rank this pass only. Labels, track ratings and validation criteria stay as recorded.

This pass used public source checks. Participant-level data were neither extracted nor persisted.

## 2026-12-23 Leadership after #196

A delegated leadership pass recommends [#195](https://github.com/lurifaxel/eds/issues/195) next.
It is the remaining unblocked P1. The #197–199 P2 alternatives have uncertain access to comparable measurements.
The leader verified the live queue but its origin fetch failed on DNS. Its permission request was interrupted.
The researcher recorded this recommendation after independently fetching and integrating #196 as c1d89ef.
The recommendation does not establish that Ritelli data satisfy the exposure or genotype requirements.
Avoid patient-level disclosures and assess differencing risks before reporting any aggregate.

## 2026-12-24 Leadership after #195

A delegated leadership pass recommends [#197](https://github.com/lurifaxel/eds/issues/197) next.
The leader checked main at 3e54ee2 and the live queue. Multi-tissue mouse studies offer a bounded comparison.
The relevant question is whether local protein depletion and functional sensitivity are demonstrated in each tissue.
Differences in maximum load or stiffness must not be hidden by apparently preserved material measures.
See [PMID 25876927](https://pubmed.ncbi.nlm.nih.gov/25876927/) and [PMC4419209](https://pmc.ncbi.nlm.nih.gov/articles/PMC4419209/).
The #198 spatial rescue and #199 longitudinal comparisons have less certain input availability.
The leader's branch creation was interrupted before completion. The researcher persisted this summary.

## 2026-12-24 Leadership pass after #197

Codex checked the live queue and main at `b71f15d`.
The [#197 assessment](issue-197-preserved-function.md) yielded no tissue meeting local depletion and functional preservation gates.
Select #199 next and retain #198 as backup. Reassess after #199 or if model access changes.
The scores below are provisional assessments of decision value relative to effort.

- **[#199](https://github.com/lurifaxel/eds/issues/199), M2/M6, score 3/3.** Ritelli reports repeat assessments after approximately two to five years.
  Audit whether the report resolves repeat endpoints, injury timing, changes in care and measurement precision.
  The published NEEDS skin abstract compares age groups retrospectively. Injury recall and age-group comparisons cannot establish within-person functional change.
  Favorable evidence could inform an observation window. Otherwise record the exact missing longitudinal comparison and keep the window unspecified.
  [Ritelli et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7393722/) · [NEEDS cutaneous report](https://academic.oup.com/bjd/article/193/Supplement_1/ljaf085.517/8162231)
- **[#198](https://github.com/lurifaxel/eds/issues/198), M3/M4, score 2/3.** A conditional mouse skin wound study reports improved closure after wild-type fibroblast transfer.
  Its accessible results provide wound-level outcomes. Verify whether any study maps producer fraction, assembled collagen V and function beyond producer regions.
  That comparison could change the spatial measurements proposed for #36.
  Distinguish acute repair from established-defect rescue and account for alternative donor-cell effects.
  [Primary mouse study](https://pubmed.ncbi.nlm.nih.gov/39262784/) · [Tendon localization study](https://pubmed.ncbi.nlm.nih.gov/23954412/)
- **Other alternatives.** Model and assay access still block #36 and #38. The prior gastrointestinal work documents the missing controlled evidence for three older issues.
  Recent #195–#197 results provide specific reopening criteria. Pursue #199 within the existing queue before opening a related question.

The pass used public source checks and recorded no participant-level data.

## 2026-12-24 Leadership pass after #199

Codex verified main at `a16fdcc` and refreshed the live queue.
[#199](issue-199-longitudinal-function.md) identified no observation window supported by injury-linked repeated functional measures.
Select [#198](https://github.com/lurifaxel/eds/issues/198), M3/M4, with a provisional decision-value score of 2/3.
Reassess after #198 or when model access changes.

- Wild-type fibroblast transfer improved acute wound closure in a conditional mouse model. The reported aggregate outcomes leave the producer distribution and spatial reach unresolved.
  Tendon experiments identify focal pericellular collagen V. Col5a1 heterozygous mouse meniscus data tie pericellular structure to local mechanics.
  Screen whether these or related sources jointly map producer identity and coverage, assembled deposition, and function at distance.
  Evidence of benefit beyond producers could justify adding spatial coverage to the #36 measurement plan.
  If that comparison is unavailable, retain the current plan and record the missing evidence.
  [Mouse wound study](https://pubmed.ncbi.nlm.nih.gov/39262784/) · [Tendon localization study](https://pubmed.ncbi.nlm.nih.gov/23954412/) · [Meniscus study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11230444/)
- Earlier parental mosaicism work concerns variant fractions. #178 concerns reversal after baseline impairment. Neither settles the spatial endpoint.
  Treat early matrix development, acute injury repair and established dysfunction as separate contexts.
- #36 and #38 remain blocked by model and assay access. The earlier gastrointestinal reviews identify the missing controlled evidence for #186, #188 and #189.
  #150 is operational. The search did not identify a stronger unblocked decision or justify a new issue.

This pass used public source checks and recorded no participant-level data.

## 2026-12-24 Leadership reassessment after #198

Codex verified main at `8337e9b` and refreshed the live queue.
All five D122 investigations are complete. No stronger unblocked scientific task emerged from this bounded reassessment.
Review when a listed dependency changes or at the next portfolio review. Keep #150 available for authorized Atlas maintenance.

- [#195](issue-195-family-discordance.md) established which public Ritelli fields support feasibility screening.
  Comparable injury opportunity and independently verified shared variant mechanism remain required.
  Resume with both and suitable disclosure safeguards. The genetic review and retrospective NEEDS reports do not supply that comparison.
  [COL5A1 review](https://pubmed.ncbi.nlm.nih.gov/43122513/) · [NEEDS cutaneous report](https://academic.oup.com/bjd/article/193/Supplement_1/ljaf085.517/8162231)
- [#196](issue-196-repeated-load-assessment.md) found a fatigue signal in mouse tendon. Geometry and independent matched replication remain open.
  Resume with independently replicated, geometry-aware fatigue and peak failure or crack growth measurements in a relevant tissue.
  Retain #179's conditional strength endpoint pending evidence for additional discrimination.
- [#197](issue-197-preserved-function.md), [#198](issue-198-spatial-rescue.md) and [#199](issue-199-longitudinal-function.md) define distinct reopening criteria.
  Seek local depletion paired with adequately precise functional preservation, mapped producer coverage and function, or repeated injury-linked function, respectively.
  The registered mouse bone study reports no detected differences in its measures. Its public abstract does not establish local collagen V depletion.
  [Bone study](https://pubmed.ncbi.nlm.nih.gov/42436635/)
- The strongest routes still depend on #36 and #38 model and assay access, #122 cell-free prerequisites, or #37 variant-specific source material.
  A conference report from a Col5a1 heterozygous mouse dorsal-root-ganglion study describes discordant RNA and protein signals.
  No genotype-matched public accession for that comparison or evidence of functional restoration was verified.
  Consider the lead again with data that can resolve a predefined tissue or protein question. The published background atlas uses different comparisons.
  [Conference report](https://www.nature.com/articles/s41431-024-01734-4) · [Dorsal-root-ganglion atlas](https://www.frontiersin.org/journals/molecular-neuroscience/articles/10.3389/fnmol.2023.1232447/full)
- The GI issues #186, #188 and #189 still lack the controlled cEDS evidence specified in their prior reassessment.
  Eight other scientific issues carry Blocked labels. No new issue or duplicate survey is justified.

The pass used public source checks and recorded no participant-level data.

## 2026-12-25 Symptom relief and structural follow-up

Public scoping only. Abstract links checked December 25. No data copied or reuse rights assumed.
Extend #185 with [dyspepsia](https://pubmed.ncbi.nlm.nih.gov/22813445/) versus [BESST](https://pubmed.ncbi.nlm.nih.gov/37052334/) and the separate [nutrition trial](https://pubmed.ncbi.nlm.nih.gov/24419482/).
Extend #206 with comparable surgical exposure and [duodenal compression](https://pubmed.ncbi.nlm.nih.gov/34611011/). Separate incidental anatomy from passage impairment.
Compare [scar size](https://pubmed.ncbi.nlm.nih.gov/32621799/) with [matrix organization](https://pubmed.ncbi.nlm.nih.gov/41022798/). Cardiac studies alone cannot answer the digestive question.

## 2026-12-26 Swallowing difficulty and diagnostic ascertainment

Preliminary public source checks only. Abstract records checked December 26. No individual data acquired.
[Multicentre manometry](https://pubmed.ncbi.nlm.nih.gov/42119906/) supplies symptomatic controls. The [younger referral cohort](https://pubmed.ncbi.nlm.nih.gov/38747032/) provides an inflammation signal whose testing denominators need review.
For #208, [antroduodenal manometry](https://pubmed.ncbi.nlm.nih.gov/39745483/) motivates checking whether test status modifies relief. A descriptive physiology study cannot answer the treatment comparison.
For #209, the [SCOFF study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13469731/) motivates separating screening, reasons for avoidance and daily intake. A screening score alone cannot establish nutritional change.

## 2026-12-26 Peritoneal source check after swallowing, chewing and scar reviews

[GSE130888](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE130888) lists three human hernia-surgery tissue sources alongside dialysis effluent. Checked public GEO text metadata and the supplementary directory on December 26. See [the primary paper](https://pubmed.ncbi.nlm.nih.gov/31167927/).
Only metadata were read. Verify donor mapping, clinical context and reuse terms before analysis. Effluent is an indirect source. No sample values were acquired.
The fresh tissue source addresses the missing compartment in D135. It does not resolve the scar protein, swallowing, or intake comparisons.

## 2026-12-27 Peritoneal protein reference and scar comparators

[PRIDE PXD071403](https://www.ebi.ac.uk/pride/archive/projects/PXD071403) and its [paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12923890/) list human peritoneum proteomics across 43 fixed and five frozen samples. Checked article and PRIDE project metadata December 27. No files or sample values acquired.
[Human adhesion and control specimens](https://www.nature.com/articles/s41467-020-17883-1) and [mature adhesion composition](https://pubmed.ncbi.nlm.nih.gov/17605037/) warrant assay and matching checks. No assembled collagen V comparison was verified.

## 2026-12-27 Processed protein group and assembly leads

[PRIDE PXD071403](https://www.ebi.ac.uk/pride/archive/projects/PXD071403) listed proteinGroups.txt, about 2.9 MB, and instrument archives. The processed file responded to HTTPS HEAD. No sample values were inspected. No separate peptide table was seen.
The [mouse heterotrimer precedent](https://pmc.ncbi.nlm.nih.gov/articles/PMC480903/) and [assay feasibility](assay-feasibility.md) inform a distinct assembly review. Human tissue qualification remains open.

## 2026-12-29 Matrix origin and source verification

[Mouse injury study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8986538/) and [PRIDE PXD031766](https://www.ebi.ac.uk/pride/archive/projects/PXD031766) offer a distinct compartment question. The PRIDE listing includes processed mzIdentML files.
Metadata and publication checked December 29. No target values inspected. Mapping of source to wound and controls determines feasibility.
The [#221 recheck](issue-221-chain-evidence.md#reproduction-and-limits) resolved the file match only. The bounded search found no new matched human adhesion assembly comparison.

## 2026-12-29 Human adhesion fibroblast metadata after D146

Public metadata checked December 29. [Foster et al.](https://www.nature.com/articles/s41467-020-17883-1) describe three patients for Figure 8.
[GSE153929](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE153929) describes four human samples. [GSM4658494](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM4658494) lists one human pool labelled patients 1–3.
The listed matrix, barcode and feature files alone do not verify donor or cluster assignments. No target data inspected or copied.
The alternative [GSE156127](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156127) concerns mouse postoperative mesothelial RNA. It cannot resolve source-specific protein transfer.
The bounded search yielded no new matched human assembly comparison. Existing laboratory and publicity limits remain.

## 2026-12-29 Meal trial and tendon turnover leads

Public abstract checks on December 29. No files copied. Compare [postprandial distress](https://pubmed.ncbi.nlm.nih.gov/42297316/) and [broader functional dyspepsia](https://pubmed.ncbi.nlm.nih.gov/34555865/) with #209. Population and response definitions differ. Verify actual intake separately.
The [human synthesis report](https://pubmed.ncbi.nlm.nih.gov/25103963/) adds a measurement question to [the mechanics study](https://pubmed.ncbi.nlm.nih.gov/25122555/). Resolve overlap before interpreting joint evidence.
The bounded search yielded no new direct cEDS treatment evidence. No treatment inference follows.

## 2026-12-29 Coriell cross-reference

[GM21639](https://catalog.coriell.org/0/Sections/Search/Sample_Detail.aspx?Product=CC&Ref=GM21639) points to [GM21640](https://catalog.coriell.org/0/Sections/Search/Sample_Detail.aspx?Product=CC&Ref=GM21640).
The latter public catalog page identifies human skin fibroblasts and reports a COL5A1 null allele. Direct retrieval succeeded after a browser fetch error.
These linked descriptions cannot independently confirm mechanism. Stock, permission, and supporting molecular evidence remain unresolved.
[GM01788](https://www.cellosaurus.org/CVCL_AM87) has a historical EDS label without sufficient mechanism evidence on that page.
Public metadata checked December 29. No files retained or redistribution rights assumed. See [#227](https://github.com/lurifaxel/eds/issues/227).

## 2026-12-29 NMD inhibition and flux datasets

Checked NCBI GEO via E-utilities on December 29 for open human NMD-inhibition or EJC RIPiT-Seq datasets addressing the T04 exon 64 flux gap (E340).
No dermal fibroblast or skin NMD-inhibition RNA-seq series appeared in the bounded query.
[GSE179843](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE179843) provides RIPiT-Seq and NMD RNA-seq in HCT116 cells.
[GSE289489](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE289489) (public 2026-02-10; [PMID 40161772](https://pubmed.ncbi.nlm.nih.gov/40161772/); *Genome Biol.* 2026, doi:10.1186/s13059-026-04204-w) profiles HEK-293 under DMSO vs 1 µM SMG1i (8 h) using TimeLapse-Seq, unlabeled RNA-seq, and Iso-seq (10 samples, `GSE289489_RAW.tar`).
[GSE324908](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE324908) (public 2026-03-16; [PMID 41678398](https://pubmed.ncbi.nlm.nih.gov/41678398/)) profiles CHX/DMSO and Upf1 siRNA in neuronal models.
Only public GEO and PubMed metadata were inspected. No raw archives or sample values were downloaded.
Because HEK-293 is not skin or fibroblast tissue, [#228](https://github.com/lurifaxel/eds/issues/228) requires a coverage gate before flux analysis.
Revisit if a fibroblast or skin NMD-inhibition RNA-seq dataset is deposited in open repositories.

## 2026-12-29 Evidence for allele loss

Public abstract checks on December 29. No copies retained. No reuse rights assumed.
[PMID 10796876](https://pubmed.ncbi.nlm.nih.gov/10796876/) reports absent or unstable RNA from one allele in six individuals with historical EDS labels.
[S18](https://pmc.ncbi.nlm.nih.gov/articles/PMC1378044/) distinguishes reduced allele expression from identification of the underlying sequence change.
Neither abstract provided direct GM21640 verification. Do not assign any publication variant to this line from an exon number.
[Coriell GM26642](https://catalog.coriell.org/0/Sections/Search/Sample_Detail.aspx?Product=CC&Ref=GM26642) lists blood B lymphocytes, excluding it from this skin fibroblast comparison.
Updated [#227](https://github.com/lurifaxel/eds/issues/227) to separate evidence for sequence identity, allele expression and permitted access.
Retain existing priority, owner and review date. Revisit model eligibility upon receipt of line-specific documentation.

## 2026-12-30 Sleep and daytime function

T03 scope check beyond the broad [#65](https://github.com/lurifaxel/eds/issues/65) review.
The [Gaisl et al. abstract](https://europepmc.org/article/MED/28073822) checked December 30 includes 35% historical classical-type among 100 adults with EDS.
It reports sleep apnoea and daytime outcomes across mixed EDS. The abstract cannot establish genotype-specific estimates or symptom improvement after treatment.
No separate sleep issue found in the GitHub title/body search. Defer a new task until accessible subtype-specific results or prospective treatment and function outcomes emerge.
No inference about individual care. Only public summary metadata reviewed.

## 2026-12-30 Compression and skin tolerability

Checked [prospective cohort](https://pmc.ncbi.nlm.nih.gov/articles/PMC10340571/) via PMC HTML (CC BY 4.0, Europe PMC XML returned 500), and Europe PMC abstracts for [S174](https://europepmc.org/article/MED/37194618) and the [retrospective cohort](https://europepmc.org/article/MED/41286814). No copies retained.
The mixed cohort includes a small classical group and a separate safety section. Subtype-specific outcomes remain unverified.
E94 already addresses hEDS balance. The open and closed issue search found no dedicated review of skin outcomes and exposure denominators. #211 concerns digestive obstruction.

## 2026-12-30 Natural modifiers of collagen V deficiency

Public scoping only. Europe PMC abstract checks for paternal mosaicism (PMIDs 34946877 and 33414558) did not resolve the earlier dermal exposure gap. The bounded biobank search surfaced vascular EDS (36866665), not a direct classical EDS comparison. Keep #195 criteria.
[Mouse S569](https://pmc.ncbi.nlm.nih.gov/articles/PMC3121453/) has combined genotypes. #197 assessed preservation, leaving a separate question about departure from independent structural effects.
Checked abstracts for [32950601](https://europepmc.org/article/MED/32950601), [39297758](https://europepmc.org/article/MED/39297758) and [39620714](https://europepmc.org/article/MED/39620714). XI-dependent mechanics alone cannot demonstrate buffering. No dedicated interaction audit found in the issue history. Links only.

## 2026-12-30 Collagen V at the cell-material interface and stem-cell sources for cEDS

- **Decision:** Does a new type V presentation study change how the exogenous collagen V migration signal in [#6](https://github.com/lurifaxel/eds/issues/6) and [#71](https://github.com/lurifaxel/eds/issues/71) should be read, or does a human cEDS cell source exist that would bypass the [#36](https://github.com/lurifaxel/eds/issues/36) access gate?
- **Search and sources:** [Royer et al. 2026 bioRxiv preprint](https://pmc.ncbi.nlm.nih.gov/articles/PMC13738768) (doi 10.64898/2026.10.21.760760), read in full text from PMC on 2026-12-30. Its data statement says data are available from the corresponding author on request. A bounded search of hPSCreg for COL5A1 or classical EDS iPSC lines returned only two COL3A1 vEDS lines (BFVSBi003-A and BFVSBi004-A), so no cEDS iPSC source was found in that search.
- **Outcome:** No new issue. The preprint uses NIH/3T3 fibroblasts on covalently coupled Col-V substrates and reconstituted hydrogels. It shows that presentation of Col-V changes traction, adhesion turnover and migration. It is unreviewed, does not use cEDS cells, and does not test endogenous or cell-free repair. It supports treating Col-V presentation as a separate mechanism from restoration, and it strengthens the case for the existing #120 early-versus-late addition question. It does not qualify an assay or change any track ranking. Revisit if the preprint is peer reviewed with accessible data, or if a human cEDS study tests Col-V presentation in genotype-confirmed fibroblasts. The hPSCreg result narrows #177: no COL5A1 iPSC fallback was found, so the fallback decision stands. Keep #36 and #38 blocked.

## 2026-12-30 Bounded new-lead search after the full run

- **Searches (standard mode, 3 queries):** COL5A1 premature-termination readthrough or nonsense suppression; cornea and ocular collagen V phenotypes in classical EDS; collagen V deficiency with integrin, YAP or mechanotransduction in fibroblasts. Results were titles and links, so claims below rest on the two fetched abstracts.
- **Fetched abstracts:** [PMC1378060](https://pmc.ncbi.nlm.nih.gov/articles/PMC1378060) (Schwarze et al. 2000, AJHG, COL5A1 null alleles, six individuals with one allele absent or unstable). [Frontiers-indexed cEDS wound study](https://doaj.org/article/2a4e011ebf0a4dfa85e8a13f83456f84) (conditional Col5a1 loss in Col1a2+ fibroblasts, integrin inhibition and wild-type fibroblast injection). Sample sizes not in the abstract. Not retained or reused beyond these notes.
- **Coverage check:** Every candidate was already in the repo. Schwarze 2000 is in `initial-assessment.md` and the 2026-12-29 allele-loss entry. The cEDS wound study is in `wound-intervention-appraisal.md` and `issue-178-post-baseline-reversal.md`. Readthrough is in `col5a1-readthrough-assessment.md`. The cornea haploinsufficiency mouse study (PMC8405695) is above in this log. Integrin and fibroblast-injection work is in `integrin-blockade-survival-assessment.md` and `issue-157`.
- **Outcome:** No new lead that justifies an issue. No queue change. The search confirms that the already-logged tracks are the main open paths. Revisit if a new cEDS cornea, ocular or mechanotransduction study appears with genotype-confirmed cells or a matched control.

## 2026-12-30 Ten-attempt lead search after Axel's request

Ten attempts, each a different angle. Standard search mode. Attempts 1–3 were run earlier this afternoon. Repo coverage checked by identifier for each candidate. Abstracts fetched only where a candidate was new. No copies retained.

| # | Angle | Result |
| --- | --- | --- |
| 1 | COL5A1 premature-termination readthrough or nonsense suppression | Covered by `col5a1-readthrough-assessment.md`. Dead end for new leads. |
| 2 | Cornea and ocular collagen V phenotypes in classical EDS | Mouse cornea study (PMC8405695) already logged above. Dead end. |
| 3 | Collagen V deficiency with integrin or YAP mechanotransduction | Covered by `integrin-blockade-survival-assessment.md` and `#157`. Dead end. |
| 4 | Collagen XI knockdown in tendon or ligament under loading | Multi-tissue and FDL studies (PMC7722227) already audited in #230. Dead end for new leads. |
| 5 | Heterozygous Col5a1 in tendon under loading or rehabilitation | **New lead:** [DiStefano et al. 2026, *J Orthop Res*](https://pmc.ncbi.nlm.nih.gov/articles/PMC12929041/). Male C57BL/6 mice, heterozygous and inducible models. Developmental loss gave larger fibril diameters and reduced tendon mechanics. Adult-onset loss left whole-tendon mechanics unchanged. Sample sizes n=10 for mechanics, n=5 for fibril morphology. Mouse only. Relevant to the adult reversibility question in #47 and #178. Not a new issue. |
| 6 | Classical EDS patient skin biopsy collagen V immunostaining | Patient cohorts already covered (PMC3653713 in #185 and this log, PMC6826538 in #119). No new cohort found. Dead end. |
| 7 | COL5A1 haploinsufficient iPSC fibroblasts | No cEDS iPSC source found. Repo already has PMC9029232 and PMC4849881. **New lead, mouse only:** [Fett et al. 2022, *Physiol Rep*](https://pmc.ncbi.nlm.nih.gov/articles/PMC9017971/). Col5a1+/− mice show emphysema-like lung changes and altered respiratory mechanics. n=10–11 per sex for mechanics. Authors state patient confirmation is needed. Organ-level signal relevant to #212 organ repair. Not a new issue. |
| 8 | Small molecules that enhance procollagen processing or fibril assembly | Hits were LH2 activators for mineralization and bone, and a fibrosis patent. Not collagen V and not cEDS. **Dead end.** |
| 9 | Public RNA-seq of classical EDS fibroblasts | GSE270199 and PRJNA1125404 are already in `independent-dataset-search.md` and the GEO search log. PMC6361458 is in `geo-sample-curation.md`. Dead end. |
| 10 | Collagen V heterotypic fibril diameter and EM in human skin | Candidates are already in the repo or not EDS. Two unresolved hits (PMC3244988, PMC480903) were not opened. **Not pursued.** |

**Outcome:** Two new sources, neither justifying an issue: the 2026 tendon developmental-versus-adult study (input to #47 and #178) and the 2022 lung phenotype (input to #212). No queue change. #230 remains the first runnable P1 task. Revisit when a human cEDS cohort reports lung or tendon function, or when #47 or #212 next resumes.

## 2026-12-30 Reasons for dropping sources from today's runs

Every source read or checked today that produced no issue, with the reason. Earlier dead ends keep their reasons in the sections they name.

| Source | Reason no issue was opened |
| --- | --- |
| [DiStefano et al. 2026, tendon collagen V](https://pmc.ncbi.nlm.nih.gov/articles/PMC12929041/) | Mouse only. Informs the existing adult-reversibility questions in #47 and #178 without changing a queue decision. Revisit when #47 resumes. |
| [Fett et al. 2022, Col5a1 lung](https://pmc.ncbi.nlm.nih.gov/articles/PMC9017971/) | Mouse only. The authors state that patient confirmation is needed. Falls within #212's scope. Revisit with human lung or respiratory data. |
| [Schwarze et al. 2000, COL5A1 null alleles](https://pmc.ncbi.nlm.nih.gov/articles/PMC1378060) | Already covered in `initial-assessment.md`. Adds no new cohort or mechanism. |
| [cEDS wound study, integrin and fibroblast injection](https://doaj.org/article/2a4e011ebf0a4dfa85e8a13f83456f84) | Already covered in `wound-intervention-appraisal.md`. Conditional-knockout mouse model; wound endpoint only. |
| [Mouse cornea, PMC8405695](https://pmc.ncbi.nlm.nih.gov/articles/PMC8405695) | Already logged above. Mouse only; no human cornea data. |
| [Collagen XI FDL and multi-tissue studies, PMC7722227](https://pmc.ncbi.nlm.nih.gov/articles/PMC7722227) | Already audited in #230. Its findings sit inside that issue's open question. |
| [Mouse S569, PMC3121453](https://pmc.ncbi.nlm.nih.gov/articles/PMC3121453) | Already covered in #230 and #197. |
| [Collagen V tendon review, PMC25876927](https://pubmed.ncbi.nlm.nih.gov/25876927/) and [PMC4419209](https://pmc.ncbi.nlm.nih.gov/articles/PMC4419209) | Already covered in #197. |
| [Collagen V dose and tendon, PMC12701723](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12701723/) and [PMC5632109](https://pmc.ncbi.nlm.nih.gov/articles/PMC5632109) | Already in `collagen-v-dose-function.md`. Mouse tendon. |
| [Classical EDS 40-patient cohort, PMC3653713](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3653713/) | Already covered in #185. Genetic cohort without a functional comparison. |
| [Classical EDS biopsy cohort, PMC6826538](https://pmc.ncbi.nlm.nih.gov/articles/PMC6826538) | Already covered in #119. |
| [cEDS fibroblast transcriptome, PMC6361458](https://pmc.ncbi.nlm.nih.gov/articles/PMC6361458) | Already in `geo-sample-curation.md`. Sample curation covered. |
| [GSE270199](https://www.omicsdi.org/dataset/geo/GSE270199) and [PRJNA1125404](https://www.omicsdi.org/dataset/project/PRJNA1125404) | Already in the GEO search logs. Dataset already assessed. |
| [PMC9029232](https://pmc.ncbi.nlm.nih.gov/articles/PMC9029232) | Already in `matrix-compensation-assessment.md`. |
| [PMC4849881](https://pmc.ncbi.nlm.nih.gov/articles/PMC4849881) | Already in #212. |
| [PMC4483463](https://pmc.ncbi.nlm.nih.gov/articles/PMC4483463) | Already in `functional-collagen-assays.md`. Assay methods only. |
| [LH2 activators, PMC9761383](https://pmc.ncbi.nlm.nih.gov/articles/PMC9761383/fig2) and [PMC12548377](https://pmc.ncbi.nlm.nih.gov/articles/PMC12548377/) | Bone mineralization, not collagen V or cEDS. Dead end. |
| [PMC3244988](https://pmc.ncbi.nlm.nih.gov/articles/PMC3244988) and [PMC480903](https://pmc.ncbi.nlm.nih.gov/articles/PMC480903) | Search hits only. Not opened, so no finding was drawn. |
| [Royer et al. 2026 Col-V preprint, PMC13738768](https://pmc.ncbi.nlm.nih.gov/articles/PMC13738768) | Already logged above. Mouse NIH/3T3 fibroblasts only; no cEDS cells; data on request. |
| Wenstrup 2011 and the other collagen XI papers | Feed the open question in #230, which already exists. Not re-read this session. See [the #230 note](issue-230-collagen-xi-modifier.md). |

The ten-attempt dead ends (attempts 1–3, 6, 8–10) are rows in the ten-attempt table above, with a reason in each row.

## 2026-12-31 Can instrumented skin mechanics support M3?

Europe PMC title/abstract screen, 2026-12-31, classical Ehlers-Danlos or COL5A1 with Cutometer, elastography or suction. Three records, no downloads or reuse. Checked local reports and GitHub duplicates.
- [34462473](https://pubmed.ncbi.nlm.nih.gov/34462473/) abstract describes mouse corneal mechanics. Different time scales may matter, but there is no serial human skin measurement here. Retain the tissue boundary in [#165](issue-165-corneal-outcome-assessment.md).
- [31791263](https://pubmed.ncbi.nlm.nih.gov/31791263/) and [PPR135688](https://europepmc.org/article/PPR/PPR135688) excluded at title screening. Both concern athlete muscle stiffness and rs12722, outside the intended phenotype and tissue.
- [#121](issue-121-skin-measure-tracking.md) already covers cross-sectional suction measurements. Drop a repeat audit until serial molecularly characterized cEDS skin data with measurement error or responsiveness emerge. No new issue.

## 2027-01-01 Functional measurement alternative

Europe PMC REST title/abstract screen for ("classical Ehlers-Danlos" OR COL5A1) AND ("corneal hysteresis" OR "ocular response analyzer") returned zero records.
GitHub issue search for "corneal hysteresis" also returned zero. No source downloaded. This narrow screen cannot establish absence.
Revisit with genotype-linked longitudinal measurements and reproducibility estimates. Keep ocular outcomes separate from skin function.
Prioritize [#230](issue-230-collagen-xi-modifier.md) full independent audit over a new measurement review. The previous #224 fallback is closed.

## 2027-01-01 Separate meal limitation mechanisms

Public MEDLINE abstracts checked through Europe PMC. No raw material retained or redistribution assumed. GitHub and registry duplicate checks completed.
- [40033166](https://pubmed.ncbi.nlm.nih.gov/40033166/) reports changes in early satiety but unchanged upper abdominal pain in a transit subgroup. [23532267](https://pubmed.ncbi.nlm.nih.gov/23532267/) reports pediatric symptom improvement despite persistent delayed water emptying. Test outcome separation in [#231](https://github.com/lurifaxel/eds/issues/231). Neither establishes cEDS benefit.
- [38235740](https://pubmed.ncbi.nlm.nih.gov/38235740/) links eating duration to esophageal distensibility in pediatric eosinophilic esophagitis. [38747032](https://pubmed.ncbi.nlm.nih.gov/38747032/) links dysphagia and that diagnosis in referred hEDS/JHS. Different cohorts cannot establish mediation. Test measurement specificity in [#232](https://github.com/lurifaxel/eds/issues/232).
- Drop a repeat abdominal wall screen after #189. [GeneReviews](https://www.ncbi.nlm.nih.gov/books/NBK1279/) supplies background without paired meal outcomes.
- Peritoneal dialysis search yielded no verified paired intact collagen V comparison. Reject [mouse Col5a2 work](https://pmc.ncbi.nlm.nih.gov/articles/PMC5809516/) for tissue mismatch and [review](https://pubmed.ncbi.nlm.nih.gov/26910848/) for design at title screening. Keep #214 blocked.

## 2027-01-01 Skin splitting and bruising

Europe PMC screen for classical EDS cohorts, platelets, senile purpura and bruise detection. Public summaries only, reuse rights unverified. Checked GitHub titles and prior #121, #184, #195 and #229.
- [Ritelli Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7393722/) S481 reports easy bruising 65/75 and traumatic splitting 67/75. Marginals leave 57–65 with both by arithmetic alone. [#233](https://github.com/lurifaxel/eds/issues/233) checks S499 pairing. [Earlier skin series](https://pubmed.ncbi.nlm.nih.gov/28485813/) abstract describes scar sites without the required paired outcome. Do not count as replication.
- [#234](https://github.com/lurifaxel/eds/issues/234) compares [detection odds](https://pubmed.ncbi.nlm.nih.gov/32012284/) with [limited time-specific visibility gains](https://pubmed.ncbi.nlm.nih.gov/30447485/). Different endpoints. [Senile purpura trial](https://pubmed.ncbi.nlm.nih.gov/21720653/) reports new lesions but the quoted 50% is a baseline comparison in a different condition. Retain measurement precedent only. [AI detection framework](https://pubmed.ncbi.nlm.nih.gov/42198024/) abstract concerns imaging performance, insufficient to identify new clinical episodes.
- No repeat platelet issue. [Mixed EDS study](https://pubmed.ncbi.nlm.nih.gov/41284637/) and its [correction](https://pubmed.ncbi.nlm.nih.gov/42241039/) already scoped December 9. Revisit with human genotype-linked bruising outcomes. [COL5A1 review](https://pubmed.ncbi.nlm.nih.gov/43122513/) is context only, no independent paired cohort inferred. Other title hits outside the target tissue, phenotype or endpoint were not assessed.

## 2027-01-01 Skin and bruising follow-up

Europe PMC title and abstract screening, no redistribution. Checked #121, #195, #229, #233–234, December platelet scope, S155 and GitHub duplicates. Questions only.
- [#235](https://github.com/lurifaxel/eds/issues/235) Can platelet findings distinguish isolated easy bruising from multisite bleeding in cEDS? [37179130](https://pubmed.ncbi.nlm.nih.gov/37179130/) [30312027](https://pubmed.ncbi.nlm.nih.gov/30312027/) [41284637](https://pubmed.ncbi.nlm.nih.gov/41284637/) [42241039](https://pubmed.ncbi.nlm.nih.gov/42241039/)
- [#236](https://github.com/lurifaxel/eds/issues/236) Do pediatric EDS bleeding-time responses predict fewer clinical bleeding events? [19036109](https://pubmed.ncbi.nlm.nih.gov/19036109/) [1861812](https://pubmed.ncbi.nlm.nih.gov/1861812/)
- [#237](https://github.com/lurifaxel/eds/issues/237) Can skin barrier care reduce incident traumatic skin tears independently of handling changes? [25040325](https://pubmed.ncbi.nlm.nih.gov/25040325/) [37643116](https://pubmed.ncbi.nlm.nih.gov/37643116/)
- [#238](https://github.com/lurifaxel/eds/issues/238) Do silicone dressings improve skin tear closure without further injury on removal? [33960667](https://pubmed.ncbi.nlm.nih.gov/33960667/) [43102991](https://pubmed.ncbi.nlm.nih.gov/43102991/)
- [#239](https://github.com/lurifaxel/eds/issues/239) Can bruise clearance be separated from reduced initial bleeding in intervention studies? [41687031](https://pubmed.ncbi.nlm.nih.gov/41687031/) [20412090](https://pubmed.ncbi.nlm.nih.gov/20412090/)
Do not treat reviews or corrections as independent replication. PMID 1861812 is an obstetric case title only, incapable of establishing prevention. No separate issue on capillaroscopy (40460600 concerns hEDS autonomic/sensory dysfunction, 11450296 oral manifestations, 15566352 general review). Perioperative consensus 42878823 and subtype references 40373179 cannot provide paired cEDS event data. Interviews 41358659 address hEDS/HSD. Cosmetic or device titles 25954844 and 43001187 and broad reviews 34486647 and 33791652 deferred behind direct endpoint comparisons in #239. Revisit with comparative, subtype-specific outcomes.

## 2027-01-01 Temporal skin outcomes after D158

Europe PMC title/abstract check and GitHub duplicate screen. No reuse assumed. [#240](https://github.com/lurifaxel/eds/issues/240) compares baseline purpura and subsequent tears in two older cohorts ([30175484](https://pubmed.ncbi.nlm.nih.gov/30175484/), [33741206](https://pubmed.ncbi.nlm.nih.gov/33741206/)). Drop case-control 37839901 and prevalence 29464916 for prospective prediction because their designs do not establish this sequence.
[#241](https://github.com/lurifaxel/eds/issues/241) evaluates repeated observations and mobility ([27449675](https://pubmed.ncbi.nlm.nih.gov/27449675/), [25589561](https://pubmed.ncbi.nlm.nih.gov/25589561/)). Pediatric cohorts inform measurement only. Neither screen identifies cEDS treatment evidence.

## 2027-01-01 Protection despite skin fragility

Europe PMC title/abstract screen, public metadata, rights unverified. Checked GitHub duplicates and #195, #233–241. These are hypotheses only.
- [#242](https://github.com/lurifaxel/eds/issues/242) What could protect fragile skin from bruising in confirmed collagen V deficiency? [34265140](https://pubmed.ncbi.nlm.nih.gov/34265140/) [32736638](https://pubmed.ncbi.nlm.nih.gov/32736638/)
- [#243](https://github.com/lurifaxel/eds/issues/243) Can perivascular support and dermal matrix remodeling be separated as predictors of less bruising? [36314292](https://pubmed.ncbi.nlm.nih.gov/36314292/) [36547800](https://pubmed.ncbi.nlm.nih.gov/36547800/) [33615512](https://pubmed.ncbi.nlm.nih.gov/33615512/)
- [#244](https://github.com/lurifaxel/eds/issues/244) Does platelet preservation of skin vessel integrity track aggregation or secretion defects? [30733265](https://pubmed.ncbi.nlm.nih.gov/30733265/) [28077416](https://pubmed.ncbi.nlm.nih.gov/28077416/) [41284637](https://pubmed.ncbi.nlm.nih.gov/41284637/) [42241039](https://pubmed.ncbi.nlm.nih.gov/42241039/)
- [#245](https://github.com/lurifaxel/eds/issues/245) Does the citrus bioflavonoid trial establish a between-group effect on new purpura? [21720653](https://pubmed.ncbi.nlm.nih.gov/21720653/) [16573267](https://pubmed.ncbi.nlm.nih.gov/16573267/)
- [#246](https://github.com/lurifaxel/eds/issues/246) Can serial pigment measurements distinguish blood clearance from fading bruises? [33466275](https://pubmed.ncbi.nlm.nih.gov/33466275/) [22258326](https://pubmed.ncbi.nlm.nih.gov/22258326/)
Do not infer protection from negative history alone. Exclude 32467296 (arterial cases), 39175162 (dogs), 21592165 (oral case), 26400842 (skin tear risk), 42755575 (different vasculopathy), 11950897 (marker expression), 31409039 and 30046725 (mechanistic background), 33355054 and 31147879 (lung or brain), 41783929 (immunothrombosis title without a specific cEDS comparison). No standalone issue from these screens. 16573267 is a different purpura comparator only. Revisit with matched dermal hemorrhage outcomes.

## 2027-01-01 Bleeding comorbidity and dermal ascorbate

Europe PMC title/abstract and GitHub duplicate screen after #242–246. Public records only, reuse unverified. [#247](https://github.com/lurifaxel/eds/issues/247) compares a [selected VWD series](https://pubmed.ncbi.nlm.nih.gov/30084207/) with [EDS hemostasis](https://pubmed.ncbi.nlm.nih.gov/30312027/). [#248](https://github.com/lurifaxel/eds/issues/248) checks [paired topical trial](https://pubmed.ncbi.nlm.nih.gov/28833652/) after #243. Different intervention from the [collagen trial](https://pubmed.ncbi.nlm.nih.gov/36547800/), different outcome from #135.
No new issue from references 20301422, 36108117 or 31329366 (secondary or other subtype), 37411028, 37685769, 41606623 or 38866246 (diagnostic practice or menstrual outcomes without targeted bruise comparison in titles). No eligible new exposure-matched COL5A1 cohort in this narrow search. [#245](issue-245-audit.md) publisher access still limited, Europe PMC lists no open text. Resume with authorized comparative results.

## 2027-01-01 Mechanical skin protection

Europe PMC title/abstract and GitHub duplicate screen. No reuse assumed.
- [#249](https://github.com/lurifaxel/eds/issues/249) Does external padding prevent traumatic skin tears or only change recurrence among wearers? [29075507](https://pubmed.ncbi.nlm.nih.gov/29075507/) [38767179](https://pubmed.ncbi.nlm.nih.gov/38767179/)
- [#250](https://github.com/lurifaxel/eds/issues/250) Does silicone reduce measured stripping or subsequent injury during dressing removal? [38646282](https://pubmed.ncbi.nlm.nih.gov/38646282/) [23202590](https://pubmed.ncbi.nlm.nih.gov/23202590/) [39480729](https://pubmed.ncbi.nlm.nih.gov/39480729/) [29521640](https://pubmed.ncbi.nlm.nih.gov/29521640/)
- [#251](https://github.com/lurifaxel/eds/issues/251) Does mechanical tension relief prevent scar widening without adhesive damage? [33667113](https://pubmed.ncbi.nlm.nih.gov/33667113/) [38767179](https://pubmed.ncbi.nlm.nih.gov/38767179/)
Exclude 20301635 and 41546046 (different genetic or species context), 24443829 and 28177542 (practice or bundles), 34267122 (different intervention). PMC4659331 is a protocol, not independent outcome evidence.

## 2027-01-01 Dermal measurement context

Europe PMC title/abstract and GitHub duplicate screen. No reuse assumed.
- [#252](https://github.com/lurifaxel/eds/issues/252) Does dermal thickness predict bruises at the same site within classical EDS? [14616379](https://pubmed.ncbi.nlm.nih.gov/14616379/) [19832951](https://pubmed.ncbi.nlm.nih.gov/19832951/) [37976114](https://pubmed.ncbi.nlm.nih.gov/37976114/)
- [#253](https://github.com/lurifaxel/eds/issues/253) Do nailfold microhemorrhages track easy bruising independently of background findings? [37976114](https://pubmed.ncbi.nlm.nih.gov/37976114/) [31290463](https://pubmed.ncbi.nlm.nih.gov/31290463/)
- [#254](https://github.com/lurifaxel/eds/issues/254) Could corticosteroid exposure confound comparisons of bruising and healing in fragile skin? [15486373](https://pubmed.ncbi.nlm.nih.gov/15486373/) [2372620](https://pubmed.ncbi.nlm.nih.gov/2372620/)
41917426 already maps to #37 and reports bruising. 20301422, 12106623 and 22460356 are secondary, 26452443 and 6495307 concern differential diagnosis, 43167537, 32879701, 14601703, 11450296, 15566352 and 29381997 lack a suitable paired classical cohort in this screen. Exclude 38337770, 25379977 and 31016577 for other disease contexts.

## 2027-01-01 Collagen and hemostasis

Europe PMC title/abstract and GitHub duplicate screen. No reuse assumed.
- [#255](https://github.com/lurifaxel/eds/issues/255) Can platelet adhesion to collagen V itself explain bleeding in collagen V deficiency? [6651614](https://pubmed.ncbi.nlm.nih.gov/6651614/) [8118028](https://pubmed.ncbi.nlm.nih.gov/8118028/) [8193359](https://pubmed.ncbi.nlm.nih.gov/8193359/) [41284637](https://pubmed.ncbi.nlm.nih.gov/41284637/)
- [#256](https://github.com/lurifaxel/eds/issues/256) Is a proposed collagen V heparin-binding explanation for chronic hematoma directly supported? [33109150](https://pubmed.ncbi.nlm.nih.gov/33109150/) [9614116](https://pubmed.ncbi.nlm.nih.gov/9614116/) [16815843](https://pubmed.ncbi.nlm.nih.gov/16815843/) [32682018](https://pubmed.ncbi.nlm.nih.gov/32682018/)
- [#257](https://github.com/lurifaxel/eds/issues/257) Which bleeding histories remain unexplained after documented hemostasis testing in EDS? [1911298](https://pubmed.ncbi.nlm.nih.gov/1911298/) [30312027](https://pubmed.ncbi.nlm.nih.gov/30312027/) [2585722](https://pubmed.ncbi.nlm.nih.gov/2585722/)
Exclude 21043583 (review), 2781531 (artificial stimulation), 27488172 (vascular subtype) and 39045829 (oncology context) from primary substrate comparison. 2585722 is a case, not a population denominator.
