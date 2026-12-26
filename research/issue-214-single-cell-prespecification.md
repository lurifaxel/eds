# Issue 214, single-cell part: prespecification

**Date:** 2026-12-26, written and committed **before any COL5A1, COL5A2 or COL1A1 value was read** from
the single-nucleus files. What was inspected beforehand is listed below, and none of it is gene
expression for the genes under test.

**Question.** In which cell populations of gut tissue are COL5A1 and COL5A2 expressed, and is the
fibroblast population in gut comparable to the skin fibroblast population, where the phenotype is
established? This is the single-cell part that #214 made conditional on confirming access first.

## Access, confirmed

The public GTEx bucket `adult-gtex` lists `single-cell/v11/h5ad-by-tissue/`, and the six files below
download over HTTPS. Their SHA-256 sums are in the report. Data: GTEx v11 single-nucleus multiome (the
CZI release), one h5ad per tissue, 200 to 870 MB each.

| tissue | role | nuclei | donors |
|---|---|---|---|
| Stomach | gut | 27,270 | 4 |
| Small_Intestine_Terminal_Ileum | gut | 27,680 | 4 |
| Colon_Sigmoid | gut | 25,327 | 4 |
| Colon_Transverse | gut | 25,648 | 4 |
| Skin_Sun_Exposed_Lower_leg | reference | 11,306 | **2** |
| Skin_Not_Sun_Exposed_Suprapubic | reference | 16,389 | **2** |

## What was inspected before this was written

File structure; the per-tissue lists of cell-type labels, nuclei per label and nuclei per donor; that
`layers/raw` holds integer counts while `X` holds normalised values; that features are 35,766 RNA genes
plus 1,085,062 ATAC peaks; that the three genes are present; and that the `accessibility-only` modality
has no RNA. No expression value of any gene under test was read.

## Rules

1. **Counts only.** Use `layers/raw` and only RNA features. Normalised `X` is not used.
2. **Exclude** nuclei with modality `accessibility-only` (no RNA) and nuclei flagged as predicted doublets.
3. **Cell types** are the file's own `CelltypeBroad` labels, unharmonised across tissues. The **primary
   population is `Fibroblast`**, because the skin fibroblast is the comparator with an established
   phenotype. Everything else is descriptive.
4. **Metric: donor-level pseudobulk CPM.** For each donor and cell type, CPM is 1,000,000 times the summed
   raw counts of the gene divided by the summed raw RNA counts of all RNA genes in that group. A
   donor-by-cell-type group needs at least **30 nuclei** to count. The tissue value is the mean over its
   qualifying donors, and every donor's value is reported alongside it.
5. **Primary reading.** Per gut tissue, the ratio of its fibroblast COL5A1 CPM to the **mean of the two
   skin tissues' fibroblast COL5A1 CPM**. At or above **0.25** supports comparability, at or below
   **0.10** does not, and **between is inconclusive** and stays so. A tissue with fewer than 2
   qualifying fibroblast donors is **not assessable**, not read. These bands are plausibility
   conventions carried over from the bulk comparison, not validated cut-offs.
6. **COL5A2 is exploratory** (the bands were prespecified for COL5A1 only), as in the bulk comparison.
7. **Descriptive only, not tested:** for every cell type in every tissue, its share of that tissue's
   COL5A1 counts against its share of nuclei, and the COL5A1 to COL1A1 CPM ratio within the fibroblast
   population. No p-values; the numbers of donors are far too small.

## Limits, stated in advance

- **Two skin donors and four gut donors**, so every mean rests on very few people and one donor can
  dominate. Donor values are reported so that this is visible.
- Single-nucleus RNA misses cytoplasmic and low-abundance transcripts, differs in depth between tissues,
  and CPM is compositional, so a change in one gene moves the others.
- `Fibroblast` is each tissue's own annotation. Skin and gut fibroblasts are not the same population,
  and the label does not mean they are comparable in function.
- **No mesothelial or peritoneal population is annotated in any of these files**, so nothing here
  addresses the peritoneum. Smooth muscle, glia, interstitial cells of Cajal and telocytes are
  reported descriptively where present.
- Expression is not function and is not disease. Conclusions are limited to relative single-nucleus RNA
  in these donors. No functional or clinical inference follows.
