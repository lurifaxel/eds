# Status

Updated 2026-12-02. Bootstrap research is exploratory and has not produced treatment recommendations.

## Completed

- Established research instructions, evidence standards, registries, templates, and a prioritized roadmap.
- Reviewed primary studies and public dataset records in [the initial assessment](research/initial-assessment.md).
- Retrieved GEO series and sample records for GSE117680 and GSE264169. [The manifest](research/geo-acquisition-2026-12-02.json) records the executed run.
- Verified that COL5A1 and COL5A2 are inferred in LINCS 2020, not directly measured landmark genes.
- Implemented and tested a standard-library GEO acquisition script. Failed refreshes preserve the previous manifest and referenced files. No differential expression or connectivity analysis was run.

## Next actions

1. [Curate sample metadata and mutation classifications](https://github.com/lurifaxel/eds/issues/1). Verify accession-to-variant mappings and mouse count columns.
2. [Audit perturbation resources and fibroblast coverage](https://github.com/lurifaxel/eds/issues/2). Verify data access, release-specific annotations, and terms.
3. [Design expression feasibility analysis](https://github.com/lurifaxel/eds/issues/3). Prespecify contrasts and assess confounding before analysis.

## Open limitations and review

Human cases are few and include different genetic mechanisms. Mouse wounds differ from human cultured fibroblasts. Sample-level mappings and potential batches need verification.

Expert review by collagen biology, clinical genetics, and statistical specialists is needed before interpreting translational relevance. No project license has been chosen. Check each source's terms before redistribution.
