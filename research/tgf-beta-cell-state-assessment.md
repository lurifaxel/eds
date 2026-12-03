# TGF-β mechanosignaling as downstream compensation

Issue [#45](https://github.com/lurifaxel/eds/issues/45). Assessed 2026-12-03. This bounded review is exploratory and not a treatment recommendation.

## Decision

Park global TGF-β activation or inhibition as a cEDS compensation strategy. Retain matrix-dependent TGF-β activity as a context-specific measurement question.

Col5a1-haploinsufficient mouse studies report increased TGF-β-associated measures in unwounded skin and reduced latent TGF-β activation in cultured corneal myofibroblasts. The corneal authors favor a mechanical explanation, but did not isolate it. These findings do not establish a single systemic signaling direction.

Neither study tested a TGF-β intervention that improved cEDS-relevant tissue function. Signaling markers alone cannot establish functional rescue.

## Evidence and context

| Study | Model and measurement | Functional observation | Limitation |
| --- | --- | --- | --- |
| Machol et al. 2022 ([S15](https://pmc.ncbi.nlm.nih.gov/articles/PMC9029232/)) | Serum TGF-β1 was higher in 1–3-month male Col5a1+/Neo mice (n=5–7). Samples were not acid-activated. Unwounded 8-week female skin had more pSMAD2-positive cells per dermal area (n=3). | Wounded female skin showed greater αSMA signal at days 4 and 6. | Serum and skin used different sexes, ages, and cohorts. pSMAD2 counts were per area, alongside increased cellularity. This does not show greater signaling per fibroblast. No pathway intervention was tested. |
| Sun et al. 2024 ([S16](https://pmc.ncbi.nlm.nih.gov/articles/PMC10996040/)) | Col5a1+/− corneas were injured. Derived corneal myofibroblasts activated latent TGF-β less efficiently in culture. | Wound closure was delayed; scars were larger and atrophic. Corneal matrix organization and fibrillogenesis were impaired. Smad4 nuclear localization was reduced at three weeks. | Cornea-specific injury context differs from unwounded skin. Cultured myofibroblasts were first induced with TGF-β1. The study did not test a TGF-β rescue intervention. |

## Public perturbation dataset

Muise et al. 2020 ([S106](https://pmc.ncbi.nlm.nih.gov/articles/PMC7659620/)) deposited the RNA-seq experiment as GEO [GSE152250](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE152250). It includes primary cardiac and lung fibroblasts sampled at 6, 24, and 48 hours after 5 ng/mL TGF-β1.

GEO labels three control and three TGF-β1 samples per cell type and time. The paper calls these independent replicates, but names one commercial lot per fibroblast type. Independent donor replication remains unclear.

The expression matrix reports Ensembl R82 FPKM. The dataset includes no cEDS or COL5A1-haploinsufficient fibroblasts.

The reproducible extraction maps GSM sample records to FPKM matrix barcodes. It confirms COL5A1 and COL5A2 are directly measured. Ratios below compare TGF-β1 with control group medians.

| Cell type | Time | COL5A1 ratio | COL5A2 ratio |
| --- | ---: | ---: | ---: |
| Cardiac fibroblast | 6 h | 0.98 | 1.06 |
| Cardiac fibroblast | 24 h | 2.48 | 2.09 |
| Cardiac fibroblast | 48 h | 4.59 | 2.94 |
| Lung fibroblast | 6 h | 1.60 | 1.40 |
| Lung fibroblast | 24 h | 5.42 | 2.60 |
| Lung fibroblast | 48 h | 8.49 | 2.31 |

These are descriptive FPKM ratios, not inferential differential-expression results. The dataset does not include cEDS cells, collagen protein, matrix function, or TGF-β inhibitor RNA-seq samples.

The same summaries show increased ACTA2 and SERPINE1 RNA with TGF-β1, especially at 24 and 48 hours. This is compatible with a broad myofibroblast response, not independent matrix compensation.

The corneal study found no significant difference in measured αSMA expression after myofibroblast induction. It also reported similar measured LTBP1, LAP, and TGF-β1 transcript. Thrombin-induced contraction increased TGF-β activation in controls more than in haploinsufficient cells.

Aprotinin did not change latent TGF-β activation in that assay. The authors therefore favored impaired mechanical activation over proteolytic activation in their tested conditions. Because cell and matrix genotypes covaried, this mechanism was not isolated.

## Competing explanations

- Skin pSMAD2 counts may reflect changed cell composition or myofibroblast abundance, not higher signaling per cell.
- Corneal myofibroblasts may fail to mechanically activate matrix-bound latent TGF-β because their matrix has different mechanics.
- Organ-specific matrix composition, injury stage, age, sex, and mouse line could explain the different observations.
- These studies do not establish a direct contradiction or a patient-wide TGF-β abnormality.

## Therapeutic interpretation

Global TGF-β inhibition could reduce repair-associated signaling where latent activation is already low. It could also affect many matrix-producing cells and organs.

Global TGF-β activation could increase myofibroblast persistence, matrix deposition, or scarring where signaling is already elevated. Neither direction is supported as a cEDS treatment.

Changes in pSMAD2, Smad4 localization, αSMA, or COL5A1 RNA would not establish compensation. A useful intervention must improve a prespecified matrix or tissue-function endpoint.

## Independence from collagen V restoration

No study reviewed shows that correcting TGF-β signaling improves function without changing collagen V production or matrix assembly.

In GSE152250, TGF-β1 exposure coincided with increased COL5A1 and COL5A2 RNA in both fibroblast types at later timepoints. This adjacent model cannot establish what mediates any functional effect.

Any future test should measure collagen V chain expression, assembly, secretion, and deposition alongside target engagement. Qualify sensitive assays and prespecify margins before interpreting unchanged collagen V.

A functional benefit without improved collagen V would support compensation only after those assay gates. A benefit mediated by higher functional collagen V would instead support restoration.

## Feasibility and resumption criteria

No public TGF-β perturbation dataset in genotype-defined COL5A1-haploinsufficient human fibroblasts was identified in this bounded review. GSE152250 provides an adjacent human fibroblast perturbation dataset, but it does not address cEDS or functional outcomes.

Run `python3 scripts/analyze_gse152250_tgf_beta.py` to reproduce the descriptive summary in [the extraction record](gse152250-tgf-beta-summary.json). The script does not estimate statistical significance or treatment effects.

Reconsider a specific perturbation only after qualified haploinsufficient cells and matrix-function assays become available through [#36](https://github.com/lurifaxel/eds/issues/36). Distinguish active from total latent TGF-β and specify tissue and mechanical context.

Measure viability, cell state, collagen V assembly and deposition, matrix organization, and one prespecified function. Monitor myofibroblast persistence and excess matrix remodeling.

Park the route if a reproducible TGF-β defect cannot be shown in the qualified model. Discontinue a specific direction after target engagement without functional benefit or with adverse remodeling.

## Provenance and review

Primary articles and GEO metadata were checked directly on 2026-12-03. Sources S15–S16 and S106–S107 are registered. No laboratory work was performed.

Independent critical review found no material error. The reviewer verified all 36 GEO sample-to-matrix mappings and 48 reported summaries. Wording now distinguishes observed activation from the authors' mechanical interpretation.

Qualified specialist review remains necessary before experimental protocol adoption or efficacy claims.
