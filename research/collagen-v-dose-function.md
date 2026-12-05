# Collagen V dose and matrix function

Issue [#42](https://github.com/lurifaxel/eds/issues/42). Assessed 2026-12-02. This is a bounded primary-literature review, not a systematic review.

## Decision

No transferable collagen V restoration threshold can be estimated. Existing studies mostly reduce Col5a1 or compare genotypes. They do not titrate restoration in cEDS-relevant cells or tissues.

Genotype, Col5a1 RNA, collagen V protein, fibril structure, and mechanical outcomes are distinct measurements. The mouse studies disagree across tissue, sex, timing, injury, and endpoint. Their values must not be pooled into one dose-response curve.

The strongest next step remains assay validation and a controlled dose-response in genotype-confirmed COL5A1-haploinsufficient fibroblasts. Prespecify assembled secreted collagen V, deposited matrix, fibril organization, and functional endpoints. Issue [#36](https://github.com/lurifaxel/eds/issues/36) covers model and assay readiness; [#38](https://github.com/lurifaxel/eds/issues/38) covers donor and laboratory feasibility.

## Verified evidence

| Study and model | Dose or target engagement | Matrix and functional observations | Limits for restoration |
| --- | --- | --- | --- |
| Human COL5A1-haploinsufficient dermal fibroblasts, Wenstrup et al. 2004 ([PMID 15095409](https://pubmed.ncbi.nlm.nih.gov/15095409/)) | Genotype-defined haploinsufficiency; no intervention dose series. | Long-term cultures deposited less than half the hydroxyproline as collagen despite near-normal total collagen synthesis. They formed significantly fewer fibrils. | Hydroxyproline measures collagen broadly. The study does not connect a measured type V protein percentage to a restoration threshold. |
| Human COL5A1 splice-null family, Bouma et al. ([PMID 11278977](https://pubmed.ncbi.nlm.nih.gov/11278977/)) | One proband fibroblast strain had mutant transcript at about 8% of normal in untreated cells; cycloheximide raised it toward equimolar abundance. | One affected strain secreted about 65% of control α1(V) relative to type I; one affected relative's skin biopsy showed a broader fibril-diameter distribution with the median described as similar. | One family, one affected/control culture pair, and one affected/control biopsy pair; no collagen V titration, deposited-collagen rescue, or mechanical endpoint. The 65% value is not a therapeutic threshold. See [the full-text appraisal](bouma-fulltext-appraisal.md) and [assay evidence](functional-collagen-assays.md). |
| Constitutive Col5a1+/− mouse patellar tendon, Johnston et al. 2017 ([PMCID PMC5632109](https://pmc.ncbi.nlm.nih.gov/articles/PMC5632109/)) | Male postnatal-day-30 tendons showed 37.8% lower Col5a1 RNA and about 50% lower collagen V protein by immunoblot. Female RNA reduction was 37.6%; female protein was not reported. This molecular cohort was separate from the adult injury and mechanics cohorts. | Adult day-150 uninjured tendons showed about 36% lower RNA. Adult injury cohorts were assessed separately for mechanical recovery; groups began at n=15, with 10–12 analyzed after exclusions. | Juvenile molecular measurements do not calibrate adult injury mechanics. Protein was assessed using two pooled samples. Lifelong haploinsufficiency and injury are loss models, not restoration. |
| Acute inducible Col5a1 knockdown during adult male mouse patellar tendon injury, DiStefano et al. 2022 ([PMCID PMC10108665](https://pmc.ncbi.nlm.nih.gov/articles/PMC10108665/)) | Peak Col5a1 RNA reductions were 1.4-fold in heterozygous and 2.6-fold in homozygous knockdown. Collagen V protein was not measured. | Heterozygous knockdown increased stiffness versus injured WT, significant at six weeks and a trend at three weeks. Homozygous knockdown did not show that stiffness increase. Modulus, max stress, work-to-failure, and toughness did not differ by genotype. Fibrils shifted larger with knockdown. | This non-monotonic response followed acute loss at injury, not restoration. It does not show broad recovery or define a functional protein dose. |
| Stage-specific inducible knockdown during adult male mouse tendon injury, Taylor et al. 2026 ([PMCID PMC13207416](https://pmc.ncbi.nlm.nih.gov/articles/PMC13207416/)) | Heterozygous and homozygous Col5a1 deletion began on post-injury day 5 or 21. RNA showed allele-dependent reduction; collagen V protein was not measured. Mechanical n=14 per genotype and timepoint before exclusions; TEM n=4 animals per genotype and timepoint. | Day-5 knockdown reduced stiffness, maximum load, and maximum stress at three and six weeks. Day-21 groups showed no significant difference in these endpoints versus controls at six weeks. Fibril distributions also differed by timing and genotype. | Day-5 and day-21 groups had unequal induction-to-harvest intervals. Control genotype and injection descriptions conflict. A significant-versus-nonsignificant contrast does not prove a timing interaction. Fibrils are nested within animals, not independent replicates. |
| Col5a1+/− female mouse patellar tendon healing, Carlson et al. 2023 ([PMCID PMC11009080](https://pmc.ncbi.nlm.nih.gov/articles/PMC11009080/)) | Lifelong haploinsufficiency; no intervention dose series. | Healing was impaired, cellularity remained elevated, stiffness failed to increase after injury, and fiber realignment was delayed. | Female mouse tendon model; not a restoration experiment. Supports the chronic haploinsufficiency phenotype, not a dose threshold. |
| Adult inducible Col5a1 knockdown in mature female mouse patellar tendon, Leiphart et al. 2025 ([PMCID PMC12701723](https://pmc.ncbi.nlm.nih.gov/articles/PMC12701723/)) | After 30 days, null-group Col5a1 RNA was reduced about 48%; protein was not quantified. | Null tendons had lower maximum load versus heterozygotes and lower maximum stress versus WT. Stiffness and modulus did not differ. Fibril diameter distributions changed. | Female-only, short-term, adult loss model. It conflicts with broad claims that adult knockdown has no mechanical consequence. It does not test restoration. |
| Developmental versus adult Col5a1 deletion in male mouse supraspinatus tendon, Eekhoff et al. 2025 ([PMCID PMC13063014](https://pmc.ncbi.nlm.nih.gov/articles/PMC13063014/)) | Developmental tendon-targeted deletion and adult inducible knockdown at 120 days; RNA was measured. Protein was not quantified in this study. | Developmental null tendons had lower modulus and maximum stress; developmental heterozygotes did not differ from WT. Adult-induced groups assessed at 300 days showed no detected quasistatic mechanical deficit. | Different tendon, sex, duration, and design from female patellar results. Failure to detect a difference is not evidence of equivalence. No restoration arm. |

## Interpretation

1. **Measured protein is uncommon.** The 2017 constitutive mouse model reports about half-normal collagen V protein. Most inducible studies report RNA or allele status only.
2. **No linear dose-response is established.** Acute modest knockdown increased one structural property, while stronger knockdown did not. Other mechanical endpoints were unchanged.
3. **Timing matters in injury models, but the causal timing contrast is unresolved.** The stage-specific paper has unequal induction intervals and control ambiguities.
4. **Adult homeostasis results conflict by sex and tissue.** Adult female patellar tendons showed altered failure properties after knockdown. Adult male supraspinatus tendons showed no detected quasistatic changes.
5. **Developmental matrix formation may have lasting effects.** This is consistent across tendon studies but cannot establish whether later restoration reverses an established matrix.
6. **Human fibroblast endpoints are not interchangeable with tendon mechanics.** Broad collagen deposition and fibril counts are informative. Relative type V secretion also helps, but none defines a therapeutic threshold.

The available text reports means, variability, sample counts, fold changes, or significance for selected endpoints. It does not provide a harmonized raw dataset or directly comparable restoration effects. We did not digitize figures or calculate effect sizes from plots.

## Requirements to change this conclusion

- Measure both COL5A1 and COL5A2 expression, assembled secreted type V collagen, and matrix-deposited protein in matched genotype-confirmed cEDS and control fibroblasts.
- Test multiple restoration levels with matched controls and distinguish COL5A1 haploinsufficiency from dominant-negative variants.
- Include assay recovery, detection limits, cell viability, donor identity, passage, and culture conditions.
- Relate target engagement to prespecified fibril and functional outcomes, with donors as biological replicates.
- Estimate uncertainty and assay variance before choosing a meaningful effect threshold. Preserve null and harmful results.

These requirements are research design criteria, not an experimental protocol. No laboratory work, patient recruitment, or treatment recommendation was performed.

## Provenance and review

Primary articles and records were verified on 2026-12-02. Bouma et al. PMID 11278977 was reassessed on 2026-12-05 from publisher-indexed full-text passages; the article page returned an internal error and its direct PDF endpoint returned HTTP 403. Values are transcribed, not recalculated. PMID 15095409 remains abstract-level in this assessment.

Registry entries S83–S87 and E49–E53 catalogue the mouse studies and findings. Existing source S27 was corrected: PMID 26713685 describes in-vitro fibroblast repair assays, not an in-vivo wound study. E22 was narrowed accordingly.

Independent review identified cohort-attribution and CSV-quoting corrections, which are incorporated. The reviewer also verified the RNA/protein distinctions, mature female counterexample, and limits on pooling nested fibrils. The reviewer has no verified clinical or laboratory credentials. Qualified specialist review remains pending.
