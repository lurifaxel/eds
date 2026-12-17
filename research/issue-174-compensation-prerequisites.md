# Interpreting compensation when collagen V assembly is unavailable

Issue [#174](https://github.com/lurifaxel/eds/issues/174). Desk review checked 2026-12-17.

## Decision

The ability to measure native type V collagen assembly is not a prerequisite for observing a qualified functional change. It is a prerequisite for claiming functional collagen V restoration or compensation independent of restoration.

When assembly is unavailable, the result can support only the measured endpoint-specific treatment effect in that tested model. The endogenous collagen V state and the mechanism remain unknown. Keep #36 and #38 blocked: donor access, suitable controls, functional assay qualification, resources, and expert review remain unresolved.

## Claim-to-measurement map

| Claim | Minimum interpretable evidence | If native collagen V assembly is unavailable |
| --- | --- | --- |
| A treatment changes one fibroblast function | A prespecified, qualified endpoint; intervention and matched vehicle or material controls; independent donor-level units; blinded assessment where feasible; uncertainty and assay limits. | A positive result may support a change in that endpoint. Check viability, proliferation, and adverse matrix or functional outcomes. Do not infer collagen V restoration or a broader benefit. |
| The treatment restores functional collagen V | Endogenous origin; both relevant chains; native assembly; matrix deposition; and a prespecified function. RNA or total-chain signal alone is insufficient. | The restoration claim is not testable. Report upstream RNA or protein observations separately, and state that functional collagen V status is unknown. |
| Function improved without endogenous collagen V restoration | A qualified functional improvement plus a sensitive, qualified measure of endogenous functional collagen V. Distinguish any supplied material from newly produced protein. Report uncertainty and detection limits. | The “without restoration” condition is unverified. Report functional change with restoration status unresolved. “No detected assembly result” is not evidence that assembly did not change. |
| A specific pathway caused the functional change | Target engagement and controls that distinguish the proposed pathway from direct material replacement, cell-number effects, and other plausible routes. Co-occurring changes are insufficient. | Mechanistic attribution remains unresolved even if the functional endpoint changes. Avoid naming downstream compensation as established. |
| Added matrix material improved function | A qualified functional endpoint with vehicle and suitable material controls; provenance sufficient to identify the added material; viability and adverse-outcome assessment. | The effect can be described as associated with the added material in the tested system. Without source tracking or suitable controls, distinguish neither direct replacement nor endogenous response. |

These are interpretation requirements, not a laboratory protocol. Suitable controls and outcomes depend on the material, the claim, and the qualified laboratory method.

## Application to #38

Issue #38 asks whether matrix supplementation can improve fibroblast behavior without restoring endogenous collagen V. Its current completion criteria combine an endpoint-effect question with a stronger claim about restoration status.

The functional-effect question can remain scientifically informative if a qualified endpoint and appropriate safeguards are available. The “without restoration” question requires an assay that can resolve endogenous functional collagen V. If such an assay is unavailable, the result cannot establish that condition.

### Proposed wording for a future #38 update

**Question:** Can extracellular matrix supplementation improve a prespecified donor-level fibroblast function? Separately, can that effect be distinguished from restoration of endogenous functional collagen V?

**Interpretation:** If function improves but native assembly or endogenous protein origin cannot be resolved, report an endpoint-specific effect with restoration status and mechanism unknown. Claim compensation independent of restoration only when the relevant endogenous functional collagen V assay is qualified and its uncertainty supports that distinction.

Keep the existing blocked label and dependencies. This review does not satisfy #36, establish access or assay qualification, authorize an experiment, or remove specialist review. No issue body or blocker was changed.

## Shared safeguards versus claim-specific requirements

Shared safeguards include permissioned, genotype-characterized donor material; control identity; donor-level replication; reproducible culture conditions; prespecified endpoints; viability; uncertainty; and adverse outcomes. Technical wells or image fields do not replace independent donors.

Restoration-specific evidence includes endogenous source, chain composition, native assembly, deposition, and the prespecified functional outcome. Compensation-specific evidence includes functional improvement and claim-appropriate attribution controls. A claim of compensation *without* restoration also requires a qualified measure capable of resolving endogenous functional collagen V.

These distinctions align with the existing [#104 laboratory checklist](lab-review-checklist.md) and [#105 interpretation table](restoration-compensation-interpretation.md). Both documents already separate protein abundance, native assembly, matrix deposition, and function. This review applies those distinctions to #38 rather than adding a new candidate or assay threshold.

## Remaining uncertainty and next action

The present issue does not select a specific supplementation material, endpoint, or assay. Those choices require a qualified collaborator, available donor material, and a claim-specific review. Without those inputs, more detailed protocol design would be speculative.

Next, retain #38 as blocked and reassess only when its #36 dependencies materially change.
Keep #36 and #38 separate. They may use distinct evidence for restoration and compensation.
Both still require valid donors, controls, functional measures, and qualified human oversight before experiments.

No outreach, purchases, transfers, or experiments occurred. No patient-facing advice or treatment claim follows from this assessment.

## Evidence and provenance

This document synthesizes existing repository assessments, not new biological measurements.
It applies the assay gates in [#104](lab-review-checklist.md) and interpretation states in [#105](restoration-compensation-interpretation.md).
It also compares the live requirements in [#36](https://github.com/lurifaxel/eds/issues/36) and [#38](https://github.com/lurifaxel/eds/issues/38).
Newer tissue, dose-function, and compensation assessments remain in their registered reports.

No private or restricted data were accessed. No claims, source records, or numerical thresholds were added beyond existing reviewed evidence.

## Review

Independent critical review found no material issue. The reviewer confirmed the separation between endpoint-specific functional change, restoration status, and causal mechanism. This assessment remains desk work; qualified human review is still required before experimental decisions.
