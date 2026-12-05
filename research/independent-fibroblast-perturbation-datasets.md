# Independent fibroblast perturbation datasets

Issue [#83](https://github.com/lurifaxel/eds/issues/83). Checked 2026-12-04. This is a feasibility audit, not a cEDS treatment ranking.

## Decision

Two newly verified datasets directly measure COL5A1 and COL5A2 in human dermal fibroblasts. Neither is a cEDS model or establishes donor-level independent validation. GSE241261 is the strongest cell-type match, but its submitted normalized matrix has three completely empty BPTES columns and no verified donor/lot diversity. GSE253089 has raw counts and one perturbation, but its sample-to-donor mapping is unresolved and its perturbation is EPHB2 siRNA under TGF-β stimulation.

Use GSE253089 only for a separately prespecified, new-assay exploratory analysis if donor mapping and treatment labels can be reconciled. Use GSE241261 only after resolving its BPTES matrix discrepancy and acquiring an appropriate raw or estimated-count input. Neither should be presented as independent validation of a cEDS response. No drug shortlist follows from this audit.

## Ranked inventory

| Resource | Direct targets and sample design | Cell type and perturbation | Proposed role and limits |
| --- | --- | --- | --- |
| [GSE253089](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE253089) | 10 samples, 60,623 Ensembl gene rows, five samples per group. Raw counts directly include COL5A1 (`ENSG00000130635`) and COL5A2 (`ENSG00000204262`). | Primary human dermal fibroblasts; EPHB2 esiRNA versus control esiRNA, both stimulated with TGF-β1 at 10 ng/mL. GEO calls the perturbation “KO” in titles, but the protocol describes esiRNA knockdown. | Potential new-assay exploratory benchmark for one genetic perturbation. The paper says at least five NHDF lines were used, but GEO does not map each sample to a line or donor. Pairing and donor independence are unknown. This is not drug perturbation or cEDS evidence. |
| [GSE241261](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE241261) | 72 samples, 17,714 gene rows, six replicates per listed condition. Both collagen genes are direct symbol rows. | ATCC PCS-201-012 adult primary dermal fibroblasts; 11 mitochondrial/metabolic perturbations and DMSO, each for six hours. GEO identifies one product, not donor/lot diversity. | Cell-type-relevant perturbation panel for new-assay exploratory calibration after input reconciliation. The shared normalized-count file has 17,714 blank values in each of BPTES replicates 4–6, affecting every gene. The paper reports one BPTES outlier removed, so the file and methods do not reconcile. Submitted values are not raw counts for DESeq2. |
| [GSE305928](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE305928) | 12 samples, direct count features for both genes; metadata donor independence unresolved. | Primary human dermal fibroblasts; latrunculin A, control, and recovery labels. | Existing exploratory resource only. Recovery-time metadata conflict and sample identity issues remain documented in the [prior audit](perturbation-fibroblast-audit.md). |
| [GSE42613](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE42613) | Three fibroblast isolates; microarray probes for both genes were previously verified. | Human neonatal dermal fibroblasts; miR-29b mimic versus control. | Existing non-cEDS expression perturbation; not drug-response validation. See [prior cross-check](mir29-dataset-crosscheck.md). |
| [GSE18651](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE18651) | Three cultures per condition; microarray probes directly measure both genes. | IMR-90 fetal lung fibroblasts; knockdown perturbations. | Existing non-dermal, single-line resource; not independent skin-fibroblast validation. |

### GSE253089 interpretation

The associated paper (DOI [10.1002/art.42858](https://doi.org/10.1002/art.42858)) reports EPHB2 silencing under TGF-β1 reduces myofibroblast-associated features, while impairing fibroblast migration and wound closure. This is a plausible matrix-versus-repair tradeoff for T03, not evidence that EPHB2 is abnormal or therapeutically actionable in cEDS. The GEO matrix titles call samples “EPHB2-KO”; methods identify esiRNA transfection, so this must be described as knockdown rather than genomic knockout.

The series matrix and raw-count supplement were downloaded and checksummed. The ten GEO sample accessions have titles 17897X1–X10, but the paper's stated use of multiple NHDF lines does not identify which samples share a line. Do not model samples as ten independent donors. Both collagen genes are present in all ten raw-count columns. No unplanned differential-expression test was run for this inventory.

### GSE253089 public sample-unit audit

Issue [#96](https://github.com/lurifaxel/eds/issues/96) checked GEO, ten linked BioSample records, SRA relationships, and the ENA run report on 2026-12-04. It also checked the primary article's accessible RNA-seq design. The [machine-readable map](gse253089-sample-mapping.json) records each GSM, BioSample, SRA sample, experiment, and ENA run accession, plus source-response hashes.

The ten GSMs map one-to-one to ten BioSample, SRA sample, SRA experiment, and ENA run records. Each run is paired-end RNA-seq. BioSample records label human dermal fibroblasts and TGF-β1; each reports its collection date and location as missing. None identifies a donor or named cell line. Separate BioSample accessions establish separate submitted sample records, not independent donors or cultures.

GEO titles and BioSample genotype fields call the groups `EPHB2-WT` and `EPHB2-KO`, five samples each. The primary study describes EPHB2 esiRNA versus nontargeting esiRNA under TGF-β1. The labels therefore describe the perturbation groups, not inherited or engineered genomic genotypes. The article reports five RNA-seq samples per group. It also describes paired NHDF lines for related qPCR measurements, but does not map those lines to the ten GEO RNA-seq samples. Matching suffixes `1`–`5` across groups do not establish donor pairing.

The publisher page lists `art42858-sup-0015-Supinfo.doc` as Appendix S1 (93 KB). Direct download from this runtime returned HTTP 403. The subsequent closure entry for [issue #96](https://github.com/lurifaxel/eds/issues/96) records that the project owner reviewed the full appendix: its RNA-sequencing section (p. 8) confirms the TGF-β1-stimulated NHDF EPHB2-esiRNA versus nontargeting-control comparison and GSE253089, but provides no map from the ten libraries to donors or cell lines, no matched RNA-seq pairs, and no RNA-seq donor term. No local appendix copy or checksum is available, so this report attributes those details to the issue closure rather than claiming independent file access here. The accessible article, archive records, and owner-reported appendix review still do not resolve donor identities or pairing. Therefore, the nominal five samples per condition cannot be treated as independent donors or paired donor replicates. No project differential-expression contrast was fit. An independent critical review found no material error and agreed that deferring a new inferential contrast is cautious, not evidence against the published effect. Reopen analysis only if an explicit public or authorized sample-to-donor/cell-line crosswalk becomes available. This is a feasibility limitation, not evidence against an EPHB2 effect.

### GSE241261 interpretation

The associated study (DOI [10.1016/j.crmeth.2025.101027](https://doi.org/10.1016/j.crmeth.2025.101027)) profiles acute mitochondrial perturbations in ATCC adult dermal fibroblasts. GEO identifies source product PCS-201-012; it does not report a donor identifier or distinct lots. The study is a stress-response panel, not a cEDS or treatment-rescue model.

The downloaded matrix has 74 fields: gene ID, symbol, and 72 sample columns. Both COL5A1 and COL5A2 have values in 69 columns. Every one of 17,714 gene rows is blank in BPTES replicates 4–6. The paper's methods describe removal of one BPTES outlier. Do not impute these values or assume the other three BPTES columns are valid replicates. The GEO page lists SRA records, but this audit did not remap reads or recreate Salmon estimates.

## Model, assay, and provenance checks

- Both datasets are assay-distinct from GSE167128 RNAtag-seq and from each other. Do not pool matrices or apply a decoder across them without assay-specific preprocessing and validation.
- The reviewed CellGemma paper and pinned decoder inventory do not establish whether either accession or its perturbagens appeared in model training. Treat model exposure as unknown, not absent.
- GSE253089's raw count file is directly suitable for a new, prespecified count analysis after sample mapping and metadata resolution. It does not justify a decoder without enough independent biological units.
- GSE241261's supplied normalized values may support descriptive checks, but they are not integer raw counts. Obtain raw FASTQ/SRA or author-provided estimated counts and reproduce the published quantification before count-based inference.
- Both are publicly downloadable from GEO. No dataset-specific reuse license was located in the reviewed GEO records or papers. Public access does not resolve redistribution terms. Raw files remain uncommitted under `data/geo/`.
- The acquisition script records source URLs, retrieval time, file sizes, and SHA-256 checksums in [the acquisition manifest](independent-fibroblast-datasets-acquisition.json). It also records matrix sample metadata, target feature presence, and missing count columns.

## Prespecified next step

Before modeling GSE253089, reconcile each GSM accession with the original study's donor/line and transfection metadata. If that map is unavailable, preserve the dataset as a non-independent exploratory resource and do not claim donor-level validation. If mapping confirms distinct donor lines, use donor-level grouping for any split and compare only the matched esiRNA/control contrast under TGF-β1. Treat COL5A1/2 as RNA outcomes, with migration and wound-closure findings as a potential countervailing functional endpoint.

If sample mapping confirms paired donors, the pilot should use a donor-blocked count model and leave whole donors out together. If mapping instead confirms unpaired groups, use a condition-only model and do not describe the result as paired. Report raw counts and normalized estimates for COL5A1/2, plus uncertainty and the complete sample map. Do not select candidate genes from genome-wide rank changes. Stop if cell-line identity, control identity, or treatment assignment remains ambiguous.

Before modeling GSE241261, reconcile the BPTES count omission against SRA and the article's exclusion record. Analyze each perturbagen against DMSO only with the original assay's normalization and batch structure. Do not infer functional collagen production from transcript counts.

Because GSE241261 does not establish independent donor units, any feasible pilot is limited to per-perturbagen descriptive or within-study inference. It cannot provide donor-held-out validation. Prespecify target-gene outcomes and analyze other genes only as a secondary, clearly labeled screen.

Neither dataset is ready for CellGemma validation. Neither supports cEDS efficacy, protein assembly, secretion, matrix function, or patient recommendations. Independent critical review is required before either supports a significant portfolio decision.
