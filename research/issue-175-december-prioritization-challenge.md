# Portfolio reassessment after issues #172–174

Issue [#175](https://github.com/lurifaxel/eds/issues/175). Desk review checked 2026-12-17.

## Decision

Retain D097's provisional allocation and priority order. New work narrows claims and exposes missing access, but does not open a route to validate an intervention.

Keep T01 and T03 as the active scientific focus. Maintain bounded exploratory work in T04. Pause broad T02 screening unless it can change a specified validation decision. Keep T05 as light evidence monitoring.

After this assessment, #176 remains the next work item. It can turn verified capabilities, unknowns, and fallbacks into a reviewable draft. Keep it unsent. If its resource assumptions cannot be documented, reassess #177 or #179 before further planning.

## New information since D097

| Review or lead | Decision-relevant result | Effect on allocation |
| --- | --- | --- |
| #172 partner map | Ghent is the most relevant inquiry for human review; Baylor is the strongest alternate. Public pages do not establish cell access or assay qualification. | T01 remains important, but model feasibility and resources remain low. No outreach is authorized. |
| #173 human baseline | Human fibroblast and tendon studies show limited functional signals. No public donor-level, mechanism-linked dermal dataset qualifies for reanalysis. | The missing baseline and model access remain central. Existing studies are descriptive precedents, not a validation route. |
| #174 claim separation | Endpoint-specific function can be described without assembly data. Restoration status and independence from restoration remain unresolved. | This sharpens T03 claims, but does not qualify a model or functional assay. Keep #38 blocked. |
| #112 CellGemma experiment | Longer output increased gene coverage but worsened both decoders' RMSE, correlation, and ECM/stress RMSE across three reused conditions from one non-cEDS line. | Do not broaden T02 screening from this result. Reconsider only with independent validation and a decision-linked endpoint. |
| New assay precedent for #179 | A primary mcEDS-CHST14 study used human dermal fibroblasts in type I collagen gels and reported contraction, fibril, and gel-strength outcomes. The human comparison used two patient donors; gel counts do not increase donor numbers [S463]. | This may inform #179's method comparison. It is a distinct recessive mechanism, not a COL5A1 cEDS model, and does not change current priority. |

The adjacent gel study is one method precedent, not evidence that the same endpoint is qualified for cEDS. Its donor count and gel-level measurements must remain distinct. No new issue is justified; #179 already owns endpoint selection.

## Provisional scores

Ratings use the six dimensions in [the prioritization framework](prioritization.md). Scores remain provisional discussion aids. Totals do not determine funding or priority.

| Track | Impact | Plausibility | Computation | Information | Testability | Resources | Total | Updated rationale |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| T01 | 3 | 3 | 2 | 3 | 2 | 1 | 14 | Primary defect and relevant human and animal evidence. Model access, assembly methods, and resource estimates remain unconfirmed. |
| T02 | 2 | 2 | 3 | 1 | 2 | 3 | Accessible computational methods, but current results do not distinguish a testable cEDS candidate. CellGemma's negative benchmark argues against broader screening without external validation. |
| T03 | 3 | 2 | 2 | 3 | 2 | 2 | Functional benefit could matter independently of restoration. Existing evidence is context-limited, and the compensation model and controls remain unavailable. |
| T04 | 3 | 2 | 1 | 2 | 1 | 1 | Allele-aware strategies could address the causal defect. Delivery, disease-relevant models, and functional validation remain major constraints. |
| T05 | 2 | 1 | 1 | 1 | 1 | 1 | Regenerative approaches have broad theoretical reach, but direct cEDS evidence and testable model access remain limited. |

No numeric score changes are justified. The information value ratings reflect decisions that remain unresolved, not evidence of intervention efficacy. T02's total remains relatively high because computation is feasible and resources are accessible; its low information score limits effort allocation.

## Assumptions that could reverse the ranking

- **T01 rises** if a collaborator confirms permissioned COL5A1-haploinsufficient human cells, donor controls, and a qualified native-assembly and function workflow. It falls if repeated partner and repository checks confirm no viable access route.
- **T03 rises** if a disease-relevant model shows replicated functional benefit with acceptable adverse outcomes. It falls if qualified, sensitive tests show no benefit for the specific intervention and endpoint.
- **T02 rises** if a new independent dataset, held-out cEDS-relevant validation, or direct target assay makes a computational result change a specific experimental choice. Expression reversal alone is insufficient.
- **T04 rises** if a variant-specific strategy increases intact-allele functional protein and improves a disease-relevant endpoint with feasible delivery. It falls if patient-cell target engagement or delivery remains unsupported.
- **T05 rises** if new genotype-defined cEDS evidence shows durable tissue function, not merely altered expression, remodeling, or scar appearance. It falls if new studies remain restricted to non-cEDS models without transferable outcomes.

These are decision triggers, not predictions. A single positive molecular proxy should not override absent function, donor independence, or safety information.

## Queue and handoff

The lead reassessment found seven runnable and ten blocked issues, with no open PR. #175 is the sole runnable P0 task and is complete here. Preserve the existing staged sequence and recheck live labels before each task.

**Next:** #176, an unsent staged collaboration brief with documented cost ranges, assumptions, and a fallback. **Fallback:** #177 if the smallest feasible model remains unclear, or #179 if endpoint choice is still the binding constraint. Do not select either by score alone.

**Owner:** Luna, with research-lead reassessment. **Review trigger:** after #176, if a partner reply changes model feasibility, or by 2027-03-17. Keep #36 and #38 blocked until their own prerequisites are met.

No score, experiment gate, candidate, or blocker changed. No outreach, purchase, transfer, experiment, or external commitment occurred.

## Sources and limitations

- D097 and the [cross-track synthesis](cross-track-evidence-synthesis.md) provide the baseline.
- [#172 report](issue-172-additional-lab-partners.md), [#173 report](issue-173-human-functional-baseline.md), and [#174 report](issue-174-compensation-prerequisites.md) contain the new desk-work findings.
- The [#112 result](gse167128-cellgemma-modal-results.md) is a bounded negative benchmark, not candidate validation.
- S463 is a primary mcEDS-CHST14 method precedent. Its open-access article is available under CC BY; no patient-level dataset was accessed or reused.

This reassessment is not a systematic review. It does not rank clinical efficacy or authorize experimental work.

## Independent review

Independent critical review found no material issue. The reviewer agreed that the CHST14 gel results remain limited to two patient donors and nested measurements. The reviewer noted that dimension-level score rationales remain qualitative judgments. The scores are provisional portfolio aids, not measured scientific quantities.
