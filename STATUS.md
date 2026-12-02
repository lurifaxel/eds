# Status

Updated 2026-12-02. Bootstrap research is exploratory and has not produced treatment recommendations.

## Completed

- Established research instructions, evidence standards, registries, templates, and a prioritized roadmap.
- Reviewed primary studies and public dataset records in [the initial assessment](research/initial-assessment.md).
- Retrieved GEO series and sample records for GSE117680 and GSE264169. [The manifest](research/geo-acquisition-2026-12-02.json) records the executed run.
- Verified that COL5A1 and COL5A2 are inferred in LINCS 2020, not directly measured landmark genes.
- Implemented and tested a standard-library GEO acquisition script. Failed refreshes preserve the previous manifest and referenced files. No differential expression or connectivity analysis was run.

## Portfolio

T01, T02, and T03 are prioritized. T04 and T05 remain exploratory. See [tracks](TRACKS.md), [scores](research/prioritization.md), and [decision D001](research/decisions.md).

A targeted primary-source review is documented in [portfolio evidence](research/portfolio-evidence.md). A separate AI agent critically reviewed selected claims. Qualified independent expert review remains pending. Reassess by 2027-03-02 or sooner after material changes.

## COL5A1 regulation

[Issue #10 assessment](research/col5a1-regulation.md) identifies a testable miR-29b hypothesis and an RNA–protein counterexample. No functional rescue in cEDS has been established. A separate AI reviewer checked key claims. Specialist review remains necessary before validated efficacy claims or clinical work.

Follow-up primary studies identify isoform-specific splicing and a protein-processing counterexample. A separate AI reviewer checked these additions; functional effects in cEDS remain unknown.

## Dataset audit

[Sample curation](research/geo-sample-curation.md) found perfect case and scan-date confounding in GSE117680. GSE264169 has unresolved treatment labels and count mappings. Do not use the human contrast as an unqualified cEDS drug-ranking signature.

## Perturbation data

[Issue #2 audit](research/perturbation-fibroblast-audit.md) identifies limited LINCS fibroblast coverage and a directly measured dermal RNA dataset. Both have substantial context and metadata limitations. A separate AI reviewer checked the results; specialist review remains appropriate for biological interpretation.

## Mouse wound intervention

[Issue #6 appraisal](research/wound-intervention-appraisal.md) identifies pre-injury drug dosing, reporting inconsistencies, and a negative cell-transfer control. A separate AI reviewer checked the interpretation and corrected an overbroad timing statement.

## Independent datasets

[A bounded GEO search](research/independent-dataset-search.md) did not find a second genotype-verified human cEDS expression series. Search coverage is incomplete. Independent review is pending.

## Functional assays

[Issue #5 assessment](research/functional-collagen-assays.md) outlines a staged allele-to-matrix screen and its limitations. Independent review is pending.

## Next actions

Continue [COL5A1 regulation](https://github.com/lurifaxel/eds/issues/10), especially feedback and splicing. Prioritize #1, #2, and #6 alongside follow-up assay design.

1. [Curate sample metadata and mutation classifications](https://github.com/lurifaxel/eds/issues/1). Verify accession-to-variant mappings and mouse count columns.
2. [Audit perturbation resources and fibroblast coverage](https://github.com/lurifaxel/eds/issues/2). Verify data access, release-specific annotations, and terms.
3. [Design expression feasibility analysis](https://github.com/lurifaxel/eds/issues/3). Prespecify contrasts and assess confounding before analysis.

4. [Define functional collagen assays](https://github.com/lurifaxel/eds/issues/5) and [critically assess mouse wound compensation](https://github.com/lurifaxel/eds/issues/6).
5. Maintain lighter exploratory work in [#7](https://github.com/lurifaxel/eds/issues/7) and [#8](https://github.com/lurifaxel/eds/issues/8).

## Open limitations and review

Human cases are few and include different genetic mechanisms. Mouse wounds differ from human cultured fibroblasts. Some mouse treatment and count mappings need clarification.

Qualified human review is required before validated efficacy claims or clinical work. Exploratory research can proceed while specialist review is pending. No project license has been chosen. Check each source's terms before redistribution.
