# Functional endpoint selection for a cEDS fibroblast pilot

Issue [#179](https://github.com/lurifaxel/eds/issues/179). Desk assessment checked 2026-12-17.

## Decision

No endpoint is qualified for an immediate cEDS pilot because no genotype-confirmed accessible model, local assay validation, or project-specific resource quote is documented. The leading conditional endpoint is ultimate tensile strength in a donor-derived, self-assembled dermal fibroblast ring. Maximum tangent modulus can be secondary. This is a candidate for qualified laboratory review, not a validated cEDS assay [S398; E222].

Do not select a fallback mechanical endpoint from the reviewed sources. AFM indentation measures local micromechanics, not tensile strength of the engineered construct. Scratch closure measures a distinct cell behavior and can confound migration with proliferation; it may be a primary endpoint only for a separate, prespecified cell-behavior question. If tensile testing is unavailable, choose an endpoint only after the model and biological question are fixed. Keep #36 and #38 blocked.

For restoration claims, interpret function alongside native assembly, secretion, and matrix deposition. For compensation claims, require the prespecified function and adverse-outcome assessment. An increase in collagen V is not required for compensation. These are distinct claims [#174 assessment](issue-174-compensation-prerequisites.md) [#105 interpretation table](restoration-compensation-interpretation.md).

## Comparison of existing assay precedents

| Assay precedent | Direct measurement and biological units | Strengths | Limits for cEDS and feasibility | Role |
| --- | --- | --- | --- | --- |
| 3D fibroblast ring [S398] | Ultimate tensile strength and maximum tangent modulus of de novo rings. The study compared 11–15 rings per group, but did not report donor-level replication. | Directly measures mechanical function of fibroblast-derived matrix. Strength changed without a matching change in measured collagen content under one perturbation. | Juvenile normal fibroblasts; collagen I/III and fibronectin were detected, but type V was not measured. Donor independence, raw data, local instrument access, and costs are unknown. | Leading conditional endpoint. Treat rings as nested within donor and culture, not as independent donors. |
| Human cell-assembled matrix sheets [S418; E232] | Sheet strength, thickness, hydroxyproline, glycosaminoglycans, and proteomics across 21 donors. Strength used six sheets per donor; proteomics used three technical replicates per donor. | Demonstrates donor-level variation and joint measurement of matrix proteins and sheet mechanics. Strength coefficient of variation was 33%. | Donors had end-stage renal disease; no cEDS or COL5A1 genotype was tested. Only COL1A1, not COL5A1 or COL5A2, was reported to correlate with strength. Mechanical and proteomic specimens were not shown to be one-to-one matched. The process took eight to twelve weeks. | Useful donor-variation precedent, not a qualified cEDS endpoint or ready fallback. |
| Local AFM and cell-response measures [S428; S429] | The Col5a1+/− mouse meniscus study measured PCM and adjacent ECM indentation, viscoelasticity, cell strain transmission, and calcium responses. The dermal-equivalent study measured AFM indentation and fibroblast responses. | Can address a specific cell-adjacent mechanosensing question. The mouse study includes a true haploinsufficiency model and multiple nested observations. | Meniscus is fibrocartilage, not dermis. The human dermal-equivalent study found AFM indentation did not predict fibroblast behavior in its collagen-gel conditions. Local modulus is not tensile strength of the engineered construct. | Use only as a mechanism-specific secondary measure, paired with function. |
| Scratch closure or migration [S33; S38; #104] | Measures cell movement or gap closure in cultured fibroblasts. | May address a defined cell-migration or repair hypothesis with accessible imaging. | Closure can reflect proliferation, and does not quantify construct tensile strength. Published human reports lack sufficiently transparent donor-level data for a qualified baseline. | Not a fallback for construct tensile mechanics. It may be a primary endpoint for a separate, prespecified cell-behavior question, with proliferation and viability controls. |

## Measurement error and biological variation

Separate instrument error from culture and donor variation. A multi-laboratory AFM study showed that SNAP calibration reduced hydrogel modulus variability to about 1% and doubled consistency for living-cell elasticity measurements [S472]. This controls technical calibration error. It does not remove biological variation among donors or validate an AFM endpoint for cEDS.

Mechanical loading also changes engineered-skin strength: 10% and 20% strain produced stronger constructs than unstrained controls in one adjacent study [S471]. Record loading and restraint when relevant. This result is not a cEDS or fibroblast-ring finding.

The 21-donor matrix-sheet study reported 33% donor variability in strength [S418]. It also reported substantial variability in type V relative protein signals. These observations support donor-level replication, not use of technical sheets or proteomics replicates as independent people. Its data lack a donor-level public matrix for new analysis [E232].

The ring study's group sizes count rings, while the article does not establish how many independent donors contributed. A large ring count therefore cannot substitute for independent donor replication. Estimate repeatability across cultures and donors before choosing a sample size or threshold [S398].

## Conditional recommendation and advancement gate

If a qualified laboratory confirms a genotype-verified dermal model and tensile-testing capacity, evaluate ring ultimate tensile strength as the primary function candidate. Record maximum tangent modulus as a secondary mechanical outcome. Analyze donor-level contrasts, with rings nested within independent donor and culture units.

For M2 or claims of correcting a disease-associated defect, require a reproducible baseline difference against matched controls. A compensation question may test a prespecified function without a demonstrated baseline deficit, but must not describe the effect as correction of an established defect. In either case, standardize ring dimensions and culture conditions, blind measurement where feasible, and check viability or cell number. Record operator, instrument calibration, culture batch, and passage. Report donor-level uncertainty separately from technical repeatability.

For a restoration experiment, pair mechanics with qualified measurements of both type V chains, native assembly, and matrix deposition. For a compensation experiment, measure the chosen function and adverse remodeling. Do not infer mechanism from correlated outcomes alone. No effect size or sample size can be set from the adjacent models.

Suspend selection if model access, donor units, test capacity, measurement repeatability, or complete costs remain unknown. Do not replace construct-scale tensile function with AFM or staining solely because those methods are available. Scratch closure remains eligible for a separately prespecified cell-behavior question. No adequate fallback mechanical endpoint was identified in the reviewed sources.

## Related metadata correction

While checking #104, I found an outdated GSE117680 mutation summary in three maintained documents. The published sample crosswalk classifies P1 and P2 as COL5A1 haploinsufficiency, P3 as dominant-negative COL5A1, and P4 as dominant-negative COL5A2 [S1; S3; sample inventory]. The correction is now applied in the [lab-review checklist](lab-review-checklist.md), [#173 baseline report](issue-173-human-functional-baseline.md), and [collaboration brief](collaboration-resource-brief.md). This correction reinforces mechanism separation and does not establish present cell access.

## Sources, provenance, and limitations

This bounded comparison reused published reports and repository appraisals from #104, #160, #164, and #167. New direct source verification focused on the AFM calibration method [S472]. No raw dataset, sample-level values, or private information were accessed or downloaded. No reuse beyond citation and factual summary is claimed. Existing source records describe the ring article's restricted publication rights and author-request data, and the sheet study's copyrighted aggregate data [S398; S418].

No patient material, experiment, external contact, purchase, or transfer occurred. No treatment candidate or quantitative threshold was selected. Qualified laboratory and biomechanics review remains required before using a measurement in experimental work.

## Independent review

An independent critical reviewer verified that the report distinguishes engineered-construct mechanics from native tissue mechanics. The reviewer also confirmed that the baseline-difference gate applies to M2 and defect-correction claims, while a separately prespecified compensation function may proceed without a demonstrated baseline deficit. No material issue remains in these corrections. The endpoint remains conditional and requires qualified laboratory review. #36 and #38 remain blocked.
