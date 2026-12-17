# Issue #181: Compare functional benefit and adverse remodeling

**Checked:** 2026-12-17  
**Track:** T03, with T01 and T05 context  
**Status:** Desk assessment; independent critical review required  
**Scope:** Reuse #43, #45, #145, #167, #40 and existing wound appraisals. No experiments or new candidate screening.

## Decision

No non-restoration hypothesis is ready for an immediate cEDS functional test. The strongest disease-model signal is integrin blockade in an acute fibroblast-specific Col5a1 conditional-knockout wound model. Cilengitide improved closure when dosing began before injury, but the study did not test post-injury treatment or show treatment-associated tissue strength, scar burden, or fibroblast survival. It also blocks both αvβ3 and αvβ5 [S5; E47; E48].

Fibromodulin (FMOD) provides the clearest adjacent example of measuring wound benefit and scar burden together. In red Duroc pig wounds, FMOD was associated with smaller scars and higher breaking strength at eight weeks. These were acute wounds in non-cEDS animals, not reversal of established dysfunction. The two FMOD studies share authors and patent or company interests, so they are not independent replication [S473; S474].

Neither lead clears the model, assay, access, cost, and oversight gates in #36 and #38. This assessment changes no priority score and selects no treatment candidate. Keep both issues blocked.

## Comparison against claim-specific function and harm

| Route | Evidence for functional benefit | Adverse remodeling or competing risk | What could falsify the route | Decision |
| --- | --- | --- | --- | --- |
| αv-integrin blockade, including cilengitide | Cilengitide improved wound closure in adult mice with acute fibroblast-lineage biallelic Col5a1 deletion. Treatment began one day before wounding and continued through day 13. The model is injury-time loss, not inherited heterozygous cEDS [S5; E47]. | Human matrix-defective EDS fibroblasts underwent anoikis after αvβ3 blockade, but the accessible abstract does not identify their variants. Cilengitide also antagonizes αvβ5. The wound study did not measure fibroblast survival or treatment-associated tissue strength [S79; S82]. | Under verified exposure and an appropriate genotype model, no post-injury improvement in the prespecified repair function would weaken the route. Better closure with lower tensile strength, worsening matrix organization, adverse inflammation, or reduced cell survival would reject net benefit. | Strongest cEDS-like wound hypothesis, but conditional and not ready for a donor-cell test. Existing #40 and #6 appraisals already record the mechanism and timing gates. |
| Fibromodulin | Two adult wound studies report smaller scars and higher tensile strength in rodents and pigs. The red Duroc study used multiple wounds from four pigs and measured breaking strength and scar index at eight weeks [S473; S474]. | No cEDS or COL5A1-haploinsufficient model was tested. The work concerns acute repair rather than established matrix dysfunction. The authors report related patents and commercial interests. Donor or wound counts are nested within few animals. | In a cEDS-relevant model, verified exposure without improved function or scar outcome would challenge the transfer hypothesis. Lower scar burden paired with weaker tissue would fail the intended benefit-harm claim. | Best endpoint-pairing precedent, not a cEDS candidate or independent replication. No cEDS perturbation dataset was identified in this bounded comparison. |
| FAK inhibition | Non-cEDS human fibroblast and pig studies support a regenerative wound-response concept. GSE167339 has only two descriptive donor contrasts; both showed lower COL5A1/2 and collagen I/III RNA after FAK inhibition [S369; E201]. | The human-cell study reports reduced collagen-gel contraction. MMP increases and fibrillar-collagen RNA decreases are not evidence of tissue benefit. Weaker contraction or matrix strength could oppose wound closure [S369; E201]. | A verified cEDS model showing no functional gain, or reduced construct/tissue strength despite scar improvement, would reject FAK inhibition as a net compensation strategy. | Do not advance from transcript direction. Keep as non-cEDS mechanistic context. |
| Collagen III or fibronectin supplementation | Older human EDS studies show selected matrix-organization changes. A primary COL5A1-haploinsufficient fibroblast study reports qualitative migration improvement with exogenous collagen V, which is extracellular replacement of the deficient component rather than independent downstream compensation [S32; S33; E232]. | No qualified tissue-function benefit is established for non-collagen-V supplementation in COL5A1 haploinsufficiency. Fibronectin and EDA-positive matrix can vary with cohort and may promote profibrotic activation [S98; S99]. | With verified material exposure and a sensitive assay, no donor-level functional improvement would reject a specific supplement. Improved staining without function, or benefit accompanied by adverse remodeling, would not advance it. | Do not rank collagen III or fibronectin. Keep the matrix comparison in #38 after its blockers resolve. |
| Global TGF-β modulation or THBS1/LOX direction | Existing studies show context-dependent TGF-β responses. THBS1 changes occur in Col5a1-haploinsufficient mice, but no intervention establishes a restorative direction [S15; E9–E10; E62]. | Skin, cornea, injury state, and cell context differ. Col5a1 and Thbs1-loss crosslink patterns are not interchangeable. Broad signaling changes could alter migration, fibrosis, and matrix deposition in opposing directions [S97; E63]. | A direction-specific, genotype-relevant perturbation that fails the prespecified function or worsens scar/mechanics would falsify that direction. Transcript normalization alone is insufficient. | No global direction or intervention qualifies. Retain measurement questions only. |

## Hypotheses, alternatives, and advance gates

**Integrin hypothesis:** transient modulation of injury-associated αv-integrin signaling can improve repair in Col5a1-deficient tissue without worsening cell survival or matrix quality. Alternatives include changes in inflammation, cell composition, angiogenesis, or αvβ5 rather than αvβ3. The current mouse result does not isolate these explanations. The single most useful future contrast would test post-injury dosing in a genotype-relevant model, with matched vehicle, target or exposure verification, wound closure, tissue strength, scar architecture, inflammatory burden, and survival assessed at appropriate time points.

**FMOD hypothesis:** FMOD may shift wound matrix organization toward lower scarring while preserving or improving strength. Alternatives include species-specific acute wound effects, loading context, or study-specific bias. Its two papers are a related evidence cluster. No evidence currently shows FMOD corrects a cEDS defect or improves function in Col5a1 haploinsufficiency.

**Advance only if:** model genotype and timing match the claim; independent biological units and controls are specified; the intervention is separable from collagen V restoration where independence is claimed; one function outcome and adverse-remodeling outcomes are prespecified; and qualified measurement, access, full costs, and oversight are documented.

**Suspend if:** only RNA, staining, closure, or local indentation is available for a tissue-strength claim; the endpoint cannot distinguish prevention from reversal; exposure or donor identity is unknown; or access, permissions, and costs are unresolved.

**Discontinue if:** an adequately sensitive, controlled result excludes a meaningful functional benefit, or if benefit is accompanied by reduced strength, unacceptable matrix remodeling, or loss of viable repair cells. Preserve a null or adverse result with its model and assay limits.

## Feasibility and next task

Desk comparison is feasible and complete. A cEDS-relevant experiment is not currently feasible under the repository's access and validation gates. #36 remains blocked on qualified cells, assays, and collaboration access. #38 remains blocked on its documented donor and assay prerequisites. This work does not satisfy either issue.

No new GitHub issue is warranted: the closest concrete prerequisites remain in #36 and #38, while integrin evidence is already covered by completed #40 and the wound appraisal. Do not start a new screen or re-open a completed appraisal without new evidence. Next runnable P1 work is #180, subject to the research-lead reassessment after this issue closes.

No source data or private material were accessed. Published findings were summarized from primary reports and existing repository appraisals. Source summaries, not figures or raw data, are recorded. No author outreach, experiment, purchase, or transfer occurred.

## Independent critical review

Pending. This is a material cross-study ranking and requires independent review before integration.
