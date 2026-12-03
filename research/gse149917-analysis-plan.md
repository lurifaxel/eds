# GSE149917 IL-33 siRNA analysis plan

Issue [#59](https://github.com/lurifaxel/eds/issues/59). Prepared 2026-12-03 before inspecting target-gene values.

## Question

Do GEO-processed arrays show consistent COL5A1/COL5A2 RNA changes after IL33 siRNA under IFN-γ alone and IFN-γ plus TGF-β? Do selected activation markers change alongside them?

## Design and units

Use the human fibroblast subseries GSE149917, not its mouse-kidney sibling. GEO lists 12 HumanHT-12 v4 arrays. The design has three siRNA and three scrambled samples under each cytokine context. The source paper says fibroblasts from at least two donors were pooled. Treat array replicates as within-pool experimental samples, not independent donors.

## Prespecified panel

Primary targets: COL5A1 and COL5A2. Target engagement: IL33. Context markers: COL1A1, COL3A1, TAGLN, ACTA2, IL6, CXCL8, CCL7, and CCL8. Retain all unambiguous platform probes separately. Do not select probes by observed response.

## Processing and contrasts

Use the GEO series matrix as the primary input if its processing scale is documented. Record its URL, retrieval time, size, and SHA-256. The expected FTP annotation URL returned HTTP 404 during scoping. Use the official GPL10904 SOFT platform record instead, and archive its URL and hash. Use raw IDAT files only if processed values or annotation are inadequate, and document the reason before processing.

Compare siRNA versus scrambled controls separately within IFN-γ and IFN-γ plus TGF-β. Report per-sample probe values, group means, sample standard deviations, and descriptive differences. Keep probes separate. Report the difference between context-specific effects as descriptive only. Do not pool cytokine contexts or infer donor-level uncertainty.

## Mapping amendment

The official GPL10904 SOFT table labels the CXCL8 feature as `IL8`. NCBI Gene 3576 lists IL8 as a synonym for human CXCL8. The analysis maps this verified alias and preserves the platform symbol in results. Other absent targets are retained with an explicit unmapped status.

## Interpretation limits

The series is from one study using pooled normal human dermal fibroblasts. It has no cEDS genotype, assembled collagen V, secretion, deposition, matrix function, or clinical endpoint. RNA changes cannot establish functional collagen V restoration. Intracellular siRNA depletion is not equivalent to extracellular IL-33 neutralization or a drug.

The analysis can refine the published transcript context and competing myofibroblast/inflammatory markers. It cannot independently replicate the original study or justify candidate ranking. Preserve missing probes and null or mixed results. If metadata, probe mapping, or processing cannot be verified, stop and document infeasibility.
