# Human skin fibroblast miRNA-29 CLIP and COL5A1

Issue [#39](https://github.com/lurifaxel/eds/issues/39). Checked 2026-12-03. This bounded source audit does not establish a cEDS treatment effect.

## Finding

Thiagarajan et al. used primary neonatal foreskin dermal fibroblasts at passages 3–4. They transfected a psoralen-biotin modified miRNA-29 family precursor at 5 nM for 24 hours, then performed Ago2 and probe-dependent RNA capture. A mock transfection was the control. The shared seed means this is not evidence specific to miR-29b. It is experimental evidence that the introduced probe can capture associated RNAs in this fibroblast context. It does not establish endogenous native miRNA-29 occupancy at physiological abundance.

The article reports FERMT2, SPARC, COL4A1, and COL4A2 as selected direct fibroblast targets. It validates their expression response after miRNA-29 inhibition. The accessible article text does not name COL5A1 or COL5A2. This does not show that either gene was absent from the complete targetome.

The main article states that NGS data are available upon request and advertises a supporting-information ZIP. The publisher download URL returned HTTP 403. However, the official PMC Cloud listing exposes the same 7,307,184-byte object as `PMC12183617.1/FEB2-599-1795-s001.zip`; it was retrieved on 2026-12-03 under the article's CC BY license. Its SHA-256 was `97a48deb6aa874cf1f42acf7504930722a51e754a056c7175c008be5ee14fb59`. The ZIP contains a supporting-information DOCX and a figure PDF. Inspection found figure captions S1–S8 and descriptions for tables S1–S4, but no fibroblast CLIP gene list, read data, gene-level enrichment table, or mapped binding regions. Figure S7 summarizes targetome GO-term enrichment without identifying its fibroblast genes. The paper has no public sequencing accession. Thus, COL5A1 or COL5A2 membership, enrichment, isoform use, and binding regions remain unresolved.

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

The public supplement has now been retrieved, but the decisive targetome and sequence data remain an external dependency. No author contact was made. Suggested request, not sent: “Could you share the dermal fibroblast miRNA-29 CLIP target list and associated enrichment/count table, plus raw or processed reads and probe/mock replicate metadata? We aim to check COL5A1 and COL5A2 membership, mapped regions, controls, and transcript annotations. We will follow your data-use terms and cite the study.” Resume computational inspection only if these files or equivalent accession become available. Keep the laboratory follow-up linked to blocked issue #36.

## Sources and reproducibility

- Thiagarajan et al., 2025, [primary article and supporting information](https://febs.onlinelibrary.wiley.com/doi/10.1002/1873-3468.70051), DOI 10.1002/1873-3468.70051, PMID 40285401, PMCID PMC12183617. The article is CC BY. NCBI BioC, the publisher article, and PMC Cloud object listing were checked on 2026-12-03.
- The publisher's [supporting-information link](https://febs.onlinelibrary.wiley.com/action/downloadSupplement?doi=10.1002%2F1873-3468.70051&file=feb270051-sup-0001-Supinfo.zip) returned HTTP 403 through direct retrieval. The same [PMC Cloud object](https://pmc-oa-opendata.s3.amazonaws.com/PMC12183617.1/FEB2-599-1795-s001.zip) was accessible and inspected. The [PMC Cloud documentation](https://pmc.ncbi.nlm.nih.gov/tools/pmcaws/) describes per-article files and supplementary media when available. No archive or extracted file was committed. The article states that NGS data are available upon request; there is no public sequence-read accession in the article.
- No raw reads or targetome data were downloaded. The supporting ZIP was downloaded to memory for inspection, not committed. No expression or enrichment analysis was run.

## Independent review

A separate AI reviewer verified the article conditions, selected targets, data-access statement, and interpretation. The reviewer clarified that the probe supports family-level, not miR-29b-specific, inference. That correction is incorporated above. The review did not access raw target data and is not qualified specialist review. Specialist review remains necessary before experimental protocol adoption or efficacy claims.
