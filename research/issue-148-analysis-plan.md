# Issue #148 analysis plan

Frozen 2026-12-07 before inspecting target-gene values. Issue #148 is the authority for scope and resource limits.

## Question and hypotheses

Does papillary versus reticular dermis, or isolated fibroblast subtype, materially change baseline COL5A1/COL5A2 RNA?

- **Hypothesis:** Compartment or subtype shifts collagen V RNA enough to confound comparisons across sampling protocols.
- **Alternative:** Any shift is small, donor-inconsistent, platform-specific, or part of broad collagen variation.
- **Functional limit:** RNA abundance does not establish collagen V protein, fibril assembly, deposition, matrix function, or clinical effect.

## Fixed panels and comparisons

- Targets: COL5A1, COL5A2.
- Comparators: COL1A1, COL1A2, COL3A1, COL11A1, COL11A2, when directly measured and reliably mapped.
- Primary comparison within each dataset: papillary versus reticular samples, matched by donor where metadata permit.
- Secondary comparison: papillary cluster versus papillary single-cell-derived preparations, only where donor pairing and assay provenance are explicit.
- GSE109822 single-cell results from one donor are descriptive only. Cells are not independent biological replicates.
- GSE104318 nominal technical duplicate arrays may be averaged only after confirming the scale and duplicate provenance. Missing GSM2795172 remains missing.
- Analyze platforms separately. Do not equate spatial whole-dermis profiles with isolated or cultured fibroblast profiles.

## Estimation and decision aid

Report donor-level log2 differences or ratios, all available donor values, missingness, and descriptive intervals where calculations are valid. Do not make cell-level or technical-array-based inferential claims. Use the provisional 20% within-donor difference only as a sensitivity reference, not a biological cutoff. Assess whether collagen V changes differ from the fixed fibrillar-collagen comparator response. Do not select additional markers after viewing COL5A1/COL5A2 results.

## Source and quality checks

Verify GEO records, primary publications, sample maps, replicate units, feature identifiers, assay scales, and source terms directly. Record source URLs, access dates, file sizes, SHA-256 hashes, and all transformations. Avoid raw read downloads. Keep inputs and donor-level derived values under the ignored `data/issue-148-dermal-subtype/` directory.

If donor mapping, target mapping, or rights are unresolved, stop that dataset and document the limitation. Do not impute absent samples or substitute datasets.

### Metadata correction, 2026-12-07

The original issue text and frozen plan incorrectly said GSM2795172 was missing. Official GEO records show GSM2795172 is Patient 3 cluster replicate 1. The absent label is Patient 3 single-cells replicate 1. This correction does not resolve the conflicting three-patient and six-donor metadata, so GSE104318 target contrasts remain stopped.

## Interpretation and advancement

Treat concordant donor-level collagen V shifts across separately analyzed datasets as evidence of baseline sensitivity to compartment or preparation, not disease biology. Broadly similar shifts across comparator collagens weaken a selective collagen V interpretation. Inconsistent effects or uncertain intervals do not establish absence. No disease or treatment inference is in scope. Do not change the blocked status of #36.

Advance only to a narrowly scoped follow-up if results identify a reproducible, decision-relevant sampling confound or an unresolved feature that can be resolved with authorized data. Suspend if source provenance prevents donor-aware interpretation. Discontinue this analysis after completing all feasible checks or exhausting the issue's 90-minute CPU, 4-GB RAM, or 100-MB processed-download limit. No cloud, paid resource, external sharing, lab/patient work, or outreach.
