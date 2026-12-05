# Non-collagen-V matrix compensation in cEDS

Issue [#43](https://github.com/lurifaxel/eds/issues/43). Bounded primary-literature assessment, 2026-12-02. Provisional pending independent critical review.

## Decision

The reviewed cell studies show that extracellular matrix supplementation can reorganize selected fibroblast matrix readouts. They do not establish functional compensation for COL5A1 haploinsufficiency.

Type III collagen is a limited comparator. The PubMed abstract for Zoppi et al. reports collagen and fibronectin matrix modulation in EDS fibroblasts, but does not disaggregate the collagen-III response in cEDS or report EDA-positive versus total fibronectin outcomes. Detailed claims that collagen III restored total fibronectin but not the EDA-positive network in cEDS came from a PDF on an unverified third-party host and remain provisional under issue #71. No mechanical or tissue-function endpoint is reported in the abstract.

Do not attribute the collagen-V arm's EDA-positive fibronectin and integrin findings to the heterologous collagen-III arm in cEDS. The former addresses the deficient matrix component. It does not show that increasing endogenous collagen III would improve cEDS.

Cellular fibronectin also restored apparent matrix in older, broadly classified EDS fibroblasts. A separate study found fibronectin alone did not restore the full collagen and integrin phenotype in a COL5A1 structural-variant strain. Donor and genotype context may explain the difference. Neither study demonstrates functional rescue in COL5A1 haploinsufficiency.

The THBS1–LOX axis is mechanistically relevant but directionally unresolved. THBS1 was reduced in a Col5a1 haploinsufficient mouse model. Its crosslink profile differed from Thbs1-null mice. Increasing THBS1 cannot be presumed to normalize the cEDS matrix.

The reviewed evidence does not justify advancing a matrix-component treatment candidate. Retain cellular fibronectin and collagen III as conditional comparators for a qualified donor-cell study after issue #36. The screen should measure matrix organization and a prespecified functional endpoint, while tracking EDA-positive fibronectin, collagen V, proliferation, viability, and adverse remodeling.

A 2025 study of a recombinant COL5A1-derived peptide adds an adjacent comparator: in normal skin models, the fragment was associated with altered contraction and hardness of fibroblast-populated rat-tail collagen-I gels, generic collagen staining in reconstructed skin, and barrier-marker changes. It did not study cEDS cells or measure collagen V assembly or deposition. See the bounded [issue #108 assessment](issue-108-col5a1-peptide.md). The result does not change the conclusion above.

## Verified evidence

| Route | Observation | Model and limits |
| --- | --- | --- |
| Cellular fibronectin | Added cellular, but not plasma, fibronectin restored an apparently normal fibronectin matrix. | Human EDS fibroblasts. The abstract focuses on older EDS types III and IV. It does not genotype the samples or measure function. [S94](https://pubmed.ncbi.nlm.nih.gov/1802403/) |
| Fibronectin versus collagen supplementation | In type I EDS fibroblasts with COL5A1 G1181C, type V collagen restored collagen/fibronectin and integrin patterns. Fibronectin alone did not. | Human cells with a structural COL5A1 variant, not haploinsufficiency. Type III collagen rescued the separate COL3A1 vEDS strain. [S95](https://pubmed.ncbi.nlm.nih.gov/14970208/) |
| Heterologous collagen III | The PubMed abstract reports collagen-III-associated matrix modulation in EDS fibroblasts, but does not provide a cEDS-specific collagen-III result or distinguish total from EDA-positive fibronectin for that arm. | Detailed five-strain cEDS and EDA-specific claims remain provisional until publisher/library access or a confirmed author/institutional copy is available. The abstract does not report functional migration, mechanics, or tissue endpoints. [S11](https://pubmed.ncbi.nlm.nih.gov/22705941/) |
| EDA-positive fibronectin | EDA exon exclusion impaired mouse skin wound healing. Constitutive inclusion lowered fibronectin in many tissues and shortened lifespan. | Mouse models unrelated to cEDS. This supports regulated composition, not indiscriminate EDA-positive matrix augmentation. [S99](https://pubmed.ncbi.nlm.nih.gov/12847088/) |
| Fibrotic tradeoff | EDA-containing fibronectin was required for TGF-β1-driven myofibroblast induction in the tested fibroblast systems. | Not cEDS. Higher EDA-positive matrix may promote repair or fibrosis depending on context. [S98](https://pubmed.ncbi.nlm.nih.gov/9700173/) |
| THBS1 and collagen crosslinking | THBS1 was reduced in Col5a1-haploinsufficient mouse skin and tendon. Thbs1-null skin had reduced collagen crosslinking and altered LOX processing. | Mouse loss models, not rescue studies. The Col5a1 and Thbs1-null crosslink patterns differed despite some shared tissue features. [S15](https://pmc.ncbi.nlm.nih.gov/articles/PMC9029232/) [S97](https://pubmed.ncbi.nlm.nih.gov/29844053/) |

## Interpretation and contradictions

- Matrix appearance is not mechanical rescue. None of the non-collagen-V supplementation studies tested tissue strength or durable wound outcomes in cEDS.
- The fibronectin studies disagree on whether exogenous fibronectin restores matrix phenotype. They used different cohorts, classification systems, and endpoints.
- The reported collagen-III versus EDA-positive-fibronectin contrast in cEDS is provisional pending lawful full-text access; do not use it to rank matrix comparators yet.
- EDA-positive fibronectin is not an unqualified success marker. It participates in wound repair and TGF-β-dependent myofibroblast differentiation.
- THBS1 loss and Col5a1 haploinsufficiency share selected matrix features, but their crosslink measurements differ. This argues against assuming one shared deficiency mechanism.
- In the reviewed studies, no result supports increasing total collagen, fibronectin, crosslinking, or THBS1 without measuring composition and function.

## Dataset and computational feasibility

The Machol et al. study profiled skin and Achilles tendon from four-week-old male Col5a1-haploinsufficient mice. It reports RNA sequencing and targeted THBS1 measurements. The published record supplies no GEO accession that we could verify.

A bounded NCBI GEO DataSets search on 2026-12-02 returned no records for three exact queries. The [search record](matrix-compensation-data-search-2026-12-02.json) preserves query URLs and empty result sets. This does not exclude supplementary data or other repositories.

No expression analysis or drug ranking was performed. The public cEDS expression dataset remains unsuitable for unqualified disease-signature ranking because case and scan date are confounded. GSE305928 is non-cEDS and lacks verified donor pairing. Neither dataset can establish a functional compensation effect.

## Discriminating future observation

After #36 qualifies donors and assays, compare vehicle with cellular fibronectin and collagen III separately in genotype-confirmed COL5A1-haploinsufficient fibroblasts. Include structural-variant cEDS as a separate stratum when available.

Prespecify a functional endpoint, such as donor-level migration or a qualified matrix-mechanics assay. Control migration measurements for proliferation and viability. Measure total and EDA-positive fibronectin, endogenous collagen V, and added-protein persistence. Track myofibroblast markers and matrix accumulation as adverse remodeling signals.

Advance a route only if independent donors show reproducible functional improvement with verified exposure and acceptable adverse outcomes. Improved staining alone is insufficient. A null result without exposure or assay sensitivity is inconclusive.

For THBS1, first resolve the cEDS-model protein and crosslink profile against matched controls. Do not select an agonist or overexpression strategy from transcript direction alone.

## Priority effect and review

T03 allocation and track scores are unchanged. Issue #43 can close as a bounded assessment. Keep H3 exploratory. Retain cellular fibronectin and collagen III as mechanistic comparators, not treatment candidates.

Primary sources and identifiers were checked directly. No raw study files were copied. An independent AI reviewer found no material errors and requested clarifications, now incorporated. Qualified human review remains necessary before experimental protocol adoption or efficacy claims.
