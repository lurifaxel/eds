# Issue 214, single-cell part: COL5A1 and COL5A2 in gut cell populations

**Date:** 2026-12-26. **Rules:** [prespecified and committed before any gene value was read](issue-214-single-cell-prespecification.md).
**Script:** `scripts/analyze_gut_single_cell_collagen_v.py` (22 offline tests). **Data:** GTEx v11 single-nucleus
multiome, per-tissue h5ad files from the public `adult-gtex` bucket (S632), kept under gitignored `data/`.

## Result

COL5A1 is expressed in gut fibroblasts at 1.7 to 3.2 times the level in skin fibroblasts, in all four
gut tissues. Every tissue lands in the prespecified supporting band (ratio at or above 0.25), so the
plausibility reading is **supported**, by a wide margin. COL5A2 (exploratory) points the same way at 2.3
to 3.8 times.

| gut tissue | donors | fibroblast COL5A1 CPM (mean of donors) | ratio to skin fibroblast (95.4) | reading |
|---|---|---|---|---|
| Stomach | 4 | 217.6 | 2.28 | supports |
| Terminal ileum | 4 | 162.9 | 1.71 | supports |
| Sigmoid colon | 4 | 179.7 | 1.88 | supports |
| Transverse colon | 4 | 300.6 | 3.15 | supports |

Skin fibroblast COL5A1 is 73.5 CPM in the lower leg and 117.2 CPM in the suprapubic tissue (tissue means over two donors each); the reference is their mean. Donor-level values are kept only in the ignored `data/issue-214-single-cell/result.json`, not in this report.

**Where in the tissue.** COL5A1 counts are not confined to fibroblasts. Smooth muscle cells carry the
largest share in stomach (49% of counts against 16% of nuclei), sigmoid colon (64% against 68%) and
transverse colon (42% against 18%). Fibroblasts carry 34%, 46%, 22% and 29% of counts in stomach,
terminal ileum, sigmoid and transverse colon, and are enriched against their share of nuclei in all four.
Telocytes in transverse colon (12% of counts, 1% of nuclei) and glial cells (6 to 10% in sigmoid and
transverse colon) are enriched too. Epithelial cells contribute little. These are descriptive shares from
four donors, not tests.

The fibroblast COL5A1 to COL1A1 transcript ratio is 0.75 to 1.31 in gut and 0.59 to 0.65 in skin, so gut
fibroblasts carry relatively more COL5A1 against COL1A1 than skin fibroblasts do. This is a
transcript-level ratio and says nothing about collagen fibril composition.

## What this does and does not show

- It supports, at the RNA level, that the cells that make connective tissue in the gut wall express the
  gene whose loss causes cEDS, at least as strongly as the skin cells where the phenotype is established.
  That removes "the gene is not expressed there" as an objection to a gut-wall hypothesis.
- It does **not** show that haploinsufficiency changes gut wall mechanics, that fibrosis or adhesions
  follow, or anything about disease in a patient. Expression is not function.
- **Peritoneum is not addressed.** No mesothelial or peritoneal population is annotated in any of the six
  files, so a question about the peritoneal surface needs a dataset that samples it.
- The comparison is not between matched cell states. "Fibroblast" is each tissue's own label, and gut
  fibroblast subtypes differ from dermal ones. The skin reference rests on two donors per tissue, whose
  values differ several-fold, which is wide; even so, every ratio is far above the supporting threshold. The two skin donors are also two of the four gut donors, so the comparison is
  partly paired.
- Single-nucleus counts are sparse and CPM is compositional. The bands are plausibility conventions
  carried over from the bulk comparison, not validated cut-offs.
- Agreement with bulk (E358) is directional only: bulk gives 1.15 to 6.61 times skin in whole tissue, this
  gives 1.7 to 3.2 times in fibroblasts alone. Nothing here reconciles the two.

## Provenance

| file | size | SHA-256 |
|---|---|---|
| CZI_Stomach.h5ad | 500 MB | `01a37c2aac0ad97237719ff699a7e185516dac7082b4e6ea402125f90ba869ac` |
| CZI_Small_Intestine_Terminal_Ileum.h5ad | 386 MB | `4675b415da4fc8522082a39e4d4437ff665fbbebbde598ac7f83e3ebad8b4c5d` |
| CZI_Colon_Sigmoid.h5ad | 326 MB | `64fb0684a0af63620b953671021896f82939555c1dbfe9b4fc2a1c429ab59269` |
| CZI_Colon_Transverse.h5ad | 869 MB | `a7e4560c5e8a41aada96a22bcebd7b4d0bb6740861edf6f8707ea595bc576e66` |
| CZI_Skin_Sun_Exposed_Lower_leg.h5ad | 203 MB | `1a20fb6b1e58387b6987a7be728954ed0e71931f71ea402f9c5042f40391c6f7` |
| CZI_Skin_Not_Sun_Exposed_Suprapubic.h5ad | 244 MB | `270c0589ffc55168f476f6c6e2dbc34c5b35d288a44e614d9fa8d107a3b9111d` |

Reproduce: download the six files from `https://storage.googleapis.com/adult-gtex/single-cell/v11/h5ad-by-tissue/`
into `data/issue-214-single-cell/`, then run `python3 scripts/analyze_gut_single_cell_collagen_v.py`
in the environment pinned by `requirements-issue214-single-cell.txt` (Python 3.13.18, numpy 2.5.3, h5py 3.14.0; about 20 seconds). The files are not committed. Their data-use terms were not reviewed in this
pass; they are public GTEx releases, but the portal's terms should be read before any redistribution.
