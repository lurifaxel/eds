# Human skin fibroblast miRNA-29 CLIP and COL5A1

Issue [#39](https://github.com/lurifaxel/eds/issues/39). Checked 2026-12-02. This bounded source audit does not establish a cEDS treatment effect.

## Finding

Thiagarajan et al. used primary neonatal foreskin dermal fibroblasts at passages 3–4. They transfected a psoralen-biotin modified miRNA-29 family precursor at 5 nM for 24 hours, then performed Ago2 and probe-dependent RNA capture. A mock transfection was the control. The shared seed means this is not evidence specific to miR-29b. It is experimental evidence that the introduced probe can capture associated RNAs in this fibroblast context. It does not establish endogenous native miRNA-29 occupancy at physiological abundance.

The article reports FERMT2, SPARC, COL4A1, and COL4A2 as selected direct fibroblast targets. It validates their expression response after miRNA-29 inhibition. The accessible article text does not name COL5A1 or COL5A2. This does not show that either gene was absent from the complete targetome.

The main article states that NGS data are available upon request. It links a 7 MB supplemental archive with figures, pathway tables, oligonucleotide sequences, and western blots. The archive is advertised by the publisher, but its direct download returned HTTP 403 during this audit. The article does not provide a public sequence-read accession. Consequently, this audit could not verify whether COL5A1 or COL5A2 occurs in the fibroblast target list, quantify enrichment, or resolve transcript isoforms and binding regions.

The published CLIP processing mapped short paired reads to GRCh38 using GENCODE v25, then annotated genes using Ensembl v85. The article describes probe-dependent capture and seed-site analyses. Public processed counts, read-level controls, and a gene-level target table were not available for independent reanalysis here. Even a gene-level enrichment result would not by itself establish endogenous site occupancy or functional regulation in cEDS cells.

## Relevant comparisons

The corrected human COL5A1 3′UTR reporter study supports sequence-dependent reporter regulation in HEK293T cells. It does not establish an endogenous site in dermal fibroblasts. Its corrections are recorded in S50–S52.

GSE45564 showed exploratory higher COL5A1 and COL5A2 array signals after a miR-29a-labelled inhibitor in normal dermal fibroblasts. Donor independence is unresolved, and the reagent is family-reactive. These expression observations do not demonstrate direct binding, cEDS rescue, assembled collagen V, or matrix function. See [the dataset assessment](gse45564-assessment.md).

The 2025 CLIP study used healthy neonatal fibroblasts, not genotype-confirmed cEDS fibroblasts. Its inhibition experiments also report broader effects on fibroblast proliferation and extracellular matrix deposition. These findings make miR-29 biologically relevant, but do not establish a COL5A1-specific effect or a selective target-site blocker.

## Decision on H8

H8 remains an untested, conditional hypothesis. The evidence supports continued consideration of target-site protection as a research comparator. It does not support ranking a COL5A1 blocker as an experimentally validated lead. Endogenous COL5A1 site use, relevant isoforms, blocker engagement, allele-resolved output, assembled secretion, and matrix function remain untested.

Do not treat lack of COL5A1 in the main-text examples as a negative binding result. Do not infer direct engagement from the GSE45564 expression shift. The provisional site-blocker ranking in [the allele-aware strategy assessment](allele-aware-strategies.md) remains conditional on confirming the endogenous site and qualifying an assay.

## Next discriminator and blocker

The decisive computational discriminator is access to the fibroblast miRNA-29 CLIP target table or raw reads, including probe and mock controls, replicate structure, gene-level enrichment, mapped regions, and transcript annotations. Check COL5A1 and COL5A2 separately. A usable target-table hit would support probe-dependent association, not endogenous native occupancy. No hit in an adequately covered targetome would weaken this study-specific lead, not prove absence of binding in other contexts.

The next experimental discriminator is site-specific perturbation in genotype-confirmed COL5A1-haploinsufficient fibroblasts, after target engagement and assay qualification. Compare a site blocker with mismatch, broad anti-miR-29, and vehicle controls. Measure isoform and allele-resolved RNA, assembled secreted collagen V, deposition, matrix organization, and prespecified function. Include viability and broader matrix or fibrosis markers. This design is proposed, not performed, and requires qualified laboratory review.

The data dependency is external. No author contact was made. Resume computational inspection if the archive or target data become accessible. Keep the laboratory follow-up linked to blocked issue #36.

## Sources and reproducibility

- Thiagarajan et al., 2025, [primary article and supporting information](https://febs.onlinelibrary.wiley.com/doi/10.1002/1873-3468.70051), DOI 10.1002/1873-3468.70051, PMID 40285401, PMCID PMC12183617. The article is CC BY. NCBI BioC and the publisher article were checked on 2026-12-02.
- The publisher's [supporting-information link](https://febs.onlinelibrary.wiley.com/action/downloadSupplement?doi=10.1002%2F1873-3468.70051&file=feb270051-sup-0001-Supinfo.zip) was listed but returned HTTP 403 through direct retrieval on 2026-12-02. This is an access limitation, not evidence that the file is universally unavailable.
- No datasets, measurements, or external files were downloaded or committed. No expression or enrichment analysis was run.

## Independent review

A separate AI reviewer verified the article conditions, selected targets, data-access statement, and interpretation. The reviewer clarified that the probe supports family-level, not miR-29b-specific, inference. That correction is incorporated above. The review did not access raw target data and is not qualified specialist review. Specialist review remains necessary before experimental protocol adoption or efficacy claims.
