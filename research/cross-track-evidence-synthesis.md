# Cross-track evidence and discriminating research priorities

**Issue:** [#67](https://github.com/lurifaxel/eds/issues/67)  
**Tracks:** T01–T05  
**Status:** Provisional synthesis; independent AI review complete; qualified human review pending
**Evidence cutoff:** 2026-12-04

## Decision summary

No reviewed intervention has restored functional type V collagen in genotype-confirmed COL5A1-haploinsufficient human cells. No intervention has reversed established cEDS tissue dysfunction.

The strongest direct human evidence concerns disease mechanisms and matrix phenotypes. Intervention signals come from mixed-genotype cEDS cells, adjacent fibroblasts, or acute mouse wounds.

Do not rank treatments from RNA, staining, wound closure, network scores, or cell-lysate protein alone. Preserve restoration and compensation as separate hypotheses.

The immediate shared bottlenecks are qualified donor models and assays. Issues [#36](https://github.com/lurifaxel/eds/issues/36) and [#38](https://github.com/lurifaxel/eds/issues/38) remain blocked. Issue [#48](https://github.com/lurifaxel/eds/issues/48) found no currently verified, obtainable COL5A1-haploinsufficient dermal fibroblast line.

No track scores change. This synthesis prioritizes information-gathering steps, not therapeutic efficacy. Symptom-management evidence in [#65](https://github.com/lurifaxel/eds/issues/65) is separate.

## New evidence checked on 2026-12-04

Machol et al. report no detected differences in tested bone properties between Col5a1+/− and wild-type mice at 8 weeks and 6 months, in both sexes. Tibial bulk RNA-seq in 8-week-old males showed minimal expression changes [E134]. This relevant animal null result argues against assuming a primary bone phenotype in this model. It does not establish equivalence, determine human fracture risk, or change skin, tendon, or wound priorities.

Only the publisher abstract and one-page supplement were accessible without purchase. Exact sample sizes, statistical precision, and a public RNA-seq accession were not verified. No raw-data reanalysis or disease-modifying intervention was assessed. No track score or candidate priority changes.

## Cross-mechanism evidence matrix

“Functional rescue” here requires reproducible improvement in a prespecified matrix or tissue function. RNA, chain abundance, staining, or closure alone is insufficient for advancement.

| Mechanism and source reports | Direct human cEDS evidence | Adjacent human or cell evidence | Animal evidence | Computational or public data | Functional result, counterevidence, and disposition |
| --- | --- | --- | --- | --- | --- |
| **Endogenous COL5A1 upregulation**, including miR-29 inhibition or promoter activation. [Regulation](col5a1-regulation.md), [miR-29 cross-check](mir29-dataset-crosscheck.md), [CLIP audit](mir29-clip-assessment.md). | Haploinsufficient fibroblasts support allele loss, not intervention response. GSE117680 mixes two reported null and two dominant-negative cases. Case status is scan-date-confounded [E1, E16, E17]. | Pooled COL3A1-vEDS fibroblasts showed higher COL5A1 RNA and intracellular α1(V) after inhibition [E13]. | Mouse cell lines support miR-29b repression [E14]. Aortic remodeling worsened after inhibition in one model, while a pressure-overload model reported protection. Neither is cEDS [E38, E39]. | GSE42613 and GSE18651 show small, descriptive RNA shifts. GSE45564 lacks verified donor independence. CLIP is family-level; COL5A1 binding remains unresolved [E34, E54, E80, E81]. | No cEDS intervention measured assembled secretion or matrix function. Substance P raised RNA without significant secretion in corneal cells [E15]. Broad miR-29 effects complicate selectivity [E35]. Keep site-specific work conditional on target evidence and qualified assays. |
| **Variant-specific correction or productive allele activation**, including splice correction, editing, readthrough, promoter activation, and CRISPR activation. [Allele-aware assessment](allele-aware-strategies.md), [readthrough assessment](col5a1-readthrough-assessment.md). | cEDS cohorts document null, splice, and structural variants. A COL5A1 pseudoexon lead has minigene evidence, not patient-cell rescue. Promoter mapping is reporter evidence [E16; issue #37]. | COL7A1 splice modulation and EYA1 activation are adjacent precedents. A COL3A1 exon-skipping study increased intracellular signal while matrix deposition decreased. | No COL5A1-specific treatment evidence in animals was identified. | ClinVar supplies one submitter-classified stop variant, without variant-specific RNA measurements. No COL5A1 readthrough study was found. | No COL5A1 strategy restored functional collagen V in cEDS cells. Applicability depends on variant, transcript, allele, delivery, and product quality. Keep exploratory or variant-conditional. |
| **Collagen V maturation or preservation** as a limiting step. [Processing assessment](collagen-maturation-preservation.md), [dose and function review](collagen-v-dose-function.md). | No processing defect has been established in genotype-confirmed COL5A1-haploinsufficient cells. Direct restoration dose-response evidence is absent. | IPF lung fibroblasts accumulated deposited collagen V signal after ADAMTS14 loss, with reduced cleavage and matrix function [E24, E65]. | Mouse skin proteomics supports multi-site, chain-dependent processing [E64, E66]. | PXD022179 is a mouse-skin N-terminomics resource, not a cEDS intervention dataset. | More deposited protein accompanied worse matrix function in IPF cells. Processing direction is not monotonic. Retain baseline processing as an assay question. Do not advance protease intervention. |
| **Extracellular matrix compensation**, including collagen, fibronectin, or crosslink modulation. [Matrix review](matrix-compensation-assessment.md), [compensation comparison](compensation-comparison.md), [human-cell appraisal](fibroblast-compensation-appraisal.md). | One report identifies three COL5A1-haploinsufficient cEDS fibroblast strains with improved scratch migration after exogenous collagen V. Full-text and quantitative limits are documented [E32]. Zoppi's abstract reports collagen/fibronectin matrix modulation, but detailed cEDS-specific collagen-III and EDA-network claims are provisional pending authorized full-text access [E59]. | Other EDS fibroblast studies show selected collagen V or fibronectin matrix changes. Genotypes vary or remain unreported [E6, E57, E58]. | EDA-fibronectin mouse models show repair and fibrosis tradeoffs [E60, E61]. THBS1 and crosslink patterns differ between Col5a1-haploinsufficient and Thbs1-null mice [E62, E63]. | No computational cEDS supplementation evidence was identified. | Migration is a cell-function signal, not endogenous restoration or durable tissue rescue. Donor overlap and proliferation controls remain unclear. Retain as conditional comparators, not treatment candidates. |
| **Global growth-factor or cell-state modulation**, including IL-33, TGF-β, PDGF-BB, and fibroblast spreading. [TGF-β review](tgf-beta-cell-state-assessment.md), [IL-33 reanalysis](gse149917-assessment.md), [PDGF-BB comparison](candidate-comparison.md), [protein reanalysis](pxd010747-proteomics.md), [mechanical perturbation](gse305928-recovery-assessment.md). | No intervention study in genotype-confirmed cEDS demonstrates functional rescue. | IL-33 siRNA changed RNA and intracellular signal in pooled normal fibroblasts [E33]. PDGF-BB increased RNA or staining in normal fibroblasts, but not mean cell-lysate collagen V in one line [E41, E42]. | TGF-β measures differ between Col5a1-haploinsufficient mouse skin and corneal contexts [E9, E10]. | GSE152250 shows collagen V RNA in non-cEDS cardiac and lung fibroblasts [E68]. GSE149917 is a reanalysis from the same IL-33 study [E82]. GSE305928 reports lower collagen V RNA under latrunculin A and recovery labels [E44]. Spreading reversed collagen I and CTGF markers, not collagen V function [E45]. | No pathway intervention establishes cEDS function. Park global TGF-β modulation. Keep IL-33 and PDGF-BB unranked. Mechanical recovery did not normalize collagen V RNA in that dataset. |
| **Integrin blockade for downstream repair.** [Integrin appraisal](integrin-blockade-survival-assessment.md), [mouse wound appraisal](wound-intervention-appraisal.md), [GSE264169 mapping audit](gse264169-mapping-audit.md). | αvβ3 blockade induced anoikis in human EDS fibroblasts. Exact genotypes and haploinsufficiency applicability remain unresolved [E46]. | No direct adjacent non-EDS therapeutic result was identified. | Cilengitide improved closure in an acute fibroblast-specific, biallelic Col5a1 knockout mouse. Treatment began before wounding and blocks αvβ3 and αvβ5 [E4, E21, E47, E48]. Day-14 bulk wound RNA-seq maps all cilengitide columns; descriptive Col5a1/Col5a2 CPM means are lower with cilengitide [E140, E141]. | The CPM summary is not inferential and is sensitive to tissue composition. Two raw-count identities and day-19 transfer fields remain unresolved. | Closure is a functional endpoint in that model, but does not establish human cEDS benefit. Cell survival and target specificity remain concerns. Lower collagen V RNA is compatible with a downstream wound effect; it does not demonstrate collagen V function. Retain as a context-specific hypothesis. |
| **Regeneration or adult tissue remodeling.** [Regeneration review](regenerative-mechanisms-assessment.md), [adult reversibility review](adult-reversibility-assessment.md). | No reviewed experiment reverses established adult cEDS-like dysfunction in human cells or tissue. | Aged human fibroblast studies tested reprogramming, not COL5A1 cEDS or collagen V [E70, E73]. | Wild-type fibroblast transfer improved acute wound closure; knockout-cell transfer did not. Reprogramming changed scar, closure, matrix, and force outcomes [E69–E74]. Adult Col5a1 deletion tests maintenance or repair, not restoration [E75–E77]. | No computational result establishes adult cEDS reversal. | Less scar or faster closure can coexist with delayed closure, persistent pathology, or absent force recovery. Park broad rejuvenation until a relevant model and durable function endpoint exist. |
| **Computational drug repurposing.** [Dataset audit](perturbation-fibroblast-audit.md), [public database assessment](public-repurposing-data-assessment.md). | GSE117680 is small, genotype-mixed, and scan-date-confounded [E1, E17]. No trustworthy disease-specific signature is available for ranking. | LINCS fibroblast coverage does not include directly measured COL5A1 or COL5A2. | GSE264169 mouse wound contrasts have treatment-label and mapping limitations. | LINCS 2020 infers both genes [E3]. Every Cure and Open Targets provide disease-gene context, not an inspectable cEDS treatment ranking [E83]. | No shortlist is justified. Reopen ranking only with a defensible cEDS contrast, directly measured perturbations, verified controls, and traceable drug evidence. |

The evidence clusters above are not independent replications. E4, E21, E47, and E69 refer to the same conditional mouse wound study. E6 and E32 may overlap in source cohorts. E33 and E82 derive from the same IL-33 study; the array reanalysis is not a new experiment.

GSE42613, GSE18651, and GSE45564 are separate perturbation resources. They differ in cell type, reagent, platform, and sample structure. They do not replicate a functional effect in cEDS.

## What is most informative next

### External information that could reduce blockers

1. **Cell and genotype provenance:** Before any study, an authorized collaborator could ask the historical cEDS fibroblast group whether strains remain viable and shareable. Request variant classification, allele-expression records, donor and passage metadata, consent scope, and transfer terms. The [#48 brief](collaboration-resource-brief.md) identifies this lead but confirms no current access. No outreach was made.
2. **Missing miR-29 CLIP table:** The [#39 audit](mir29-clip-assessment.md) found no public fibroblast target list or reads. An authorized request could ask for probe/mock controls, replicate metadata, mapped regions, and transcript annotations. A COL5A1 hit would support probe-dependent association, not functional regulation. No request was sent.
3. **Mouse sample mappings:** The day-14 cilengitide samples map at group level, but two raw-count identities and day-19 transfer fields remain unresolved. Do not analyze disputed samples. See the [mapping audit](gse264169-mapping-audit.md).

These are information requests, not approved outreach. The present task did not contact authors or collaborators.

### Shared model and assay gate

The most useful first experimental question is whether variant-defined human cEDS fibroblasts show a reproducible baseline defect that the chosen assays can measure. Stratify COL5A1 haploinsufficiency, COL5A1 structural variants, COL5A2 variants, and controls. Do not pool mechanisms.

Use independent donors as biological units. Confirm genotype, variant mechanism, donor identity, passage, culture history, and permissions. Include matched vehicle or untreated controls, assay blanks, reference standards, recovery controls, and a validated type V response control where available.

Measure allele-resolved RNA where informative, α1(V) and α2(V), native assembly, secretion, deposited matrix, fibril architecture, and one prespecified function. Track viability, proliferation, collagen I/III, EDA-positive fibronectin, and myofibroblast or fibrosis markers. Separate technical repeats, fields, and wells from biological donors.

An assay that cannot distinguish expected type V forms or recover a reference signal cannot falsify a biological hypothesis. Qualify precision and detection limits before interpreting negative results. Existing assay and donor requirements are detailed in [#5](functional-collagen-assays.md), [#36](https://github.com/lurifaxel/eds/issues/36), and [#38](https://github.com/lurifaxel/eds/issues/38).

### Minimum mechanism-discriminating experiment set

1. **Restoration:** After baseline qualification, does one target-specific intervention increase intact-allele output, assembled secreted collagen V, deposition, and function? Compare it with vehicle and matched non-targeting controls. For a miR-29 site blocker, first establish endogenous site and isoform use. Include broad inhibition only as a mechanistic comparator, not as the lead.
2. **Compensation:** Can one matrix intervention improve the prespecified function without increasing endogenous functional collagen V? Compare one selected non-collagen-V matrix comparator with matched protein and vehicle controls. Track EDA-positive fibronectin, viability, proliferation, and adverse remodeling.

These two paired questions are the minimum comparison between restoration and compensation. They depend on the shared model and assay gate. No specific intervention is selected by this synthesis.

### Conditional follow-ups

- **Processing:** Test protease direction only if baseline work finds a reproducible processing defect specific to COL5A1 haploinsufficiency. Compare chains, processing forms, assembly, deposition, and function. Normal processing would discontinue this mechanism for that model.
- **Adult reversal:** Only after cell restoration or compensation improves function, ask whether the same mechanism improves an established adult tissue defect. Distinguish reversal from prevention and acute wound repair. Current models do not answer this question.

Do not run a broad compound screen first. Do not treat exogenous collagen V as proof of endogenous restoration. A functional benefit without change in functional collagen V can support compensation if assays have adequate sensitivity.

### Falsification and interpretation

- No target engagement makes a null result inconclusive.
- Target engagement without the predicted molecular intermediate challenges that mechanism.
- Molecular change without a prespecified functional benefit challenges therapeutic relevance.
- Improved matrix appearance without improved function does not pass the compensation gate.
- Increased matrix signal with impaired viability, fibril organization, or mechanics is an adverse result.
- A precise functional null with adequate exposure and assay sensitivity falsifies the tested intervention, model, and endpoint combination. It does not falsify every mechanism in the track.
- Preserve unfavorable, null, and infeasible results with their assay limits and uncertainty.

These are research questions and decision gates. They are not laboratory protocols, selected treatments, or authorization to begin experiments.

## Provisional prioritization

Priorities below reflect information gain and resource gates. They do not estimate treatment efficacy.

| Order | Work | Expected information gain relative to effort | Dependency or stop condition |
| --- | --- | --- | --- |
| 1 | Resolve cell availability and genotype records through an authorized data request. | High information value across T01 and T03 for low desk effort. It could unlock major therapeutic tests. | No outreach occurred. Requires an authorized research contact and verified consent or transfer terms. |
| 2 | Qualify collagen V and one functional matrix assay with donor-defined cells. | High decision value, but high laboratory effort. It distinguishes expression or staining from functional rescue. | Blocked by #36 and #38. Pause if model access or assay specificity fails. |
| 3 | Test one allele-directed restoration mechanism and one independent compensation mechanism in a paired design. | High value for mechanism selection after qualification, with substantial resource needs. | Requires qualified cells, a valid intervention, controls, and prespecified thresholds. |
| 4 | Request or locate the missing COL5A1/COL5A2 CLIP data. | Moderate value at low analysis effort. It can decide whether H8 merits target-specific testing. | H8 remains conditional. A gene hit alone does not establish functional regulation. |
| 5 | Revisit computational ranking only after a defensible cEDS signature and directly measured perturbation coverage exist. | Low value with current inputs, despite accessible computation. Present confounding and inference risks dominate. | GSE117680 confounding, LINCS inference, and public database limits remain unresolved. |

No track-level allocation scores change. T01 and T03 retain experimental priority after prerequisites. T02 remains exploratory and data-gated. T04 remains variant-specific and model-gated. T05 remains parked pending cEDS-relevant evidence.

## Handover

- **Issue #36:** Keep blocked until genotype-confirmed donor cells and a type V assembly assay are available.
- **Issue #38:** Keep blocked until qualified donor cells, assay endpoints, and laboratory capacity are confirmed.
- **Issue #37:** Keep blocked until a suitable variant model and functional assay are available.
- **Issue #39:** Reopen only when CLIP targets or reads become available, or an authorized response provides them.
- **Issue #48:** Resource mapping is complete. Its historical cell lead is unverified and no contact was made.
- **Issue #2:** Keep broad perturbation audits parked. No candidate ranking follows from this synthesis.
- **Issue #3:** Do not compute a cEDS disease signature from GSE117680 without resolving its case/scan-date confounding.

The bounded evidence synthesis found no new evidence supporting an intervention ranking. No new issue is needed. The remaining experimental work is already tracked in #36–#39 and #48.

## Provenance and review

This report integrates source-checked assessments and evidence records through 2026-12-03. It introduces no new dataset analysis, source retrieval, statistical estimate, drug shortlist, or experimental result.

Evidence IDs resolve through the [evidence registry](../registries/evidence.csv). Citations and provenance are in the [source registry](../registries/sources.csv). Hypothesis definitions are in the [hypothesis registry](../registries/hypotheses.csv).

Links point to existing report and registry records. Their source versions, access dates, checksums, and limitations remain in those records. No external data or restricted source text was copied.

Independent AI review found citation mismatches and requested context for contradictory miR-29 animal findings. The citations and interpretation were corrected. The reviewer found no other material issue with the synthesis, model distinctions, or assay gates.

No laboratory protocol, clinical recommendation, purchase, or outreach is authorized. Qualified human review remains required before experimental work or validated efficacy claims.
