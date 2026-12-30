# Issue 230: does collagen XI modify the effect of Col5a1 haploinsufficiency?

Status: provisional public-source audit, 2026-12-30. Unresolved. Independent review is pending. Expert review is needed before any use beyond research triage.

Plan source: [#230](https://github.com/lurifaxel/eds/issues/230), Luna P1 T03. Analysis run on Haiku 5.5.

## Question and prespecified contrast

Question: does reduced collagen V change its effect depending on collagen XI status, beyond the sum of the two independent developmental effects?

Contrast, fixed before analysis: on fibril number per area at the same developmental stage, with the same tissue and age context.
Interaction term = effect(double deficit) minus effect(V-reduced alone) minus effect(XI-reduced alone), on the absolute scale. A positive value would mean the double deficit is worse than additive.
The ratio-scale version is also reported: expected retained fraction under independence = fraction(V) x fraction(XI).

Decision thresholds:
- Retain a structural interaction only if the interaction term's 95% confidence interval excludes zero in the same tissue and age context, with replication in an independent dataset.
- Downgrade if an adequately powered, same-context comparison has an interval that excludes any interaction larger than the prespecified margin.
- Otherwise mark unresolved.
- A ranking of genotypes is not evidence of synergy.
- Functional protection requires matched functional data. None is assessed here.

## Sources checked

| Source | Access | Content relevant to #230 |
|---|---|---|
| [Wenstrup et al. 2011, J Biol Chem](https://pmc.ncbi.nlm.nih.gov/articles/PMC3121453/) (S569) | Read, public full text | Mouse tendon: Col5a1+/-, Col11a1 (cho/+ and cho/cho), and compound genotypes at E18 and P30 |
| [Collagen XI regulates fibril acquisition in tendon](https://pmc.ncbi.nlm.nih.gov/articles/PMC7722227/) | Read, public full text | Tendon-specific Col11a1 knockout (Scx-Cre). XI only. No Col5a1 arm |
| Ye et al. 2025, J Biomech Eng 147(1), [DOI 10.1115/1.4066570](https://doi.org/10.1115/1.4066570) (the plan's "multi-tissue" paper, PMC11500803) | Read by the analyst from the author's downloaded PDF. PMC ID matched by content, not by a PMC page | Tendon-targeted Col11a1 knockout (Col11a1 DTen/DTen) in ACH, FDL, SST and ACL. XI only. Col5a1 comparisons are cited from earlier studies, not from this experiment |
| Cohen et al. 2024, Connect Tissue Res 65(6):497-510, [doi 10.1080/03008207.2024.2432324](https://doi.org/10.1080/03008207.2024.2432324) (the plan's "patellar/Achilles" paper, PMC11759649) | Read by the analyst from the author's downloaded manuscript. PMC ID matched by content, not by a PMC page | Scx-Cre Col11a1 knockout (heterozygous and homozygous) in patellar and Achilles tendon, P0 to P30. XI only, no Col5a1 arm |

Both papers came from the project owner's downloads, after the bot-challenge failure. Neither tests a collagen V by collagen XI interaction, so neither changes the contrast. They are relevant to the XI-only part of the decomposition.

Overlap: both papers come from the same laboratory (McKay Orthopaedic Research Laboratory) as PMC7722227 (the Scx-Cre knockout paper). The Cohen et al. paper states it uses the Scx-Cre Col11a1 model described in that earlier work. The Ye et al. paper's model citation does not clearly point to PMC7722227 in the extracted text, so its line overlap is unverified. Their XI-only effects are not independent replications of one another and may overlap with PMC7722227. They are not the same model as S569, which is a germline heterozygous Col5a1 and cho line. No cohort overlap with S569 is claimed.

Unverified: any contradictory or human evidence, and quantitative per-genotype n and intervals (the extraction did not capture them).

## What S569 reports

Model: heterozygous Col5a1 and heterozygous or null Col11a1 mice, plus compound genotypes, in tendon (FDL). Mouse, developmental stage, not adult.

- P60 Col5a1+/- FDL (n = 7 vs 6 wild type littermates): cross-sectional area reduced, stiffness reduced, maximum load, maximum stress and modulus not significantly different. Adult mechanics are not a matched structural test of the interaction.
- P30: Col5a1+/- fibril structure described as comparable with wild type. Fibril numbers are not reported in the extracted text for P30.
- E18 fibril number (text, Fig 6B): Col5a1+/- about 20% reduction, not significant. Reduced-XI genotypes 26 to 29% reduction (p < 0.001). Col11a1-/-; Col5a1+/- about 44% reduction, significant versus other reduced genotypes (p < 0.001).
- The paper concludes "synergistic rather than redundant" roles. This rests on the comparison of the double deficit with the other genotypes and on the authors' reading of the rank order.

## Additive check on reported point estimates

Using the reported percentages only (no intervals, no per-genotype n):
- Additive expectation on the absolute percent scale: 20% + 26 to 29% = 46 to 49% reduction for the XI-null plus V-het combination, versus 44% observed.
- Multiplicative expectation on retained fractions: 0.80 x 0.71 to 0.74 = 0.57 to 0.59 retained, i.e. 41 to 43% reduction, versus 44% observed.
- The heterozygous combination (Col5a1+/-; Col11a1+/-) is reported at 26 to 29%, below the additive expectation of about 46 to 49%. This is opposite in direction to a supra-additive synergy.

Reading: the observed 44% lies between the additive (41 to 43%, multiplicative) and additive-sum (46 to 49%) expectations, so the numbers cannot distinguish the models. They are compatible with additivity and do not show super-additive synergy. They do not show the super-additive interaction the question asks about. Without intervals, the interaction term cannot be said to be zero or non-zero.

## Extraction caveat

The extracted text lists "Col11a1 +/-, Col11a1 +/-, Col5a1 +/-, and Col11a1 -/-" for the 26 to 29% group. The repeated genotype label is ambiguous. The genotype assigned to each percentage must be checked against Fig 6B before any number here is used. This is the single largest uncertainty in the table above. An independent Haiku 5.5 review (2026-12-30) confirmed the quoted sentences and the absence of intervals and interaction tests, and flagged the same ambiguity.

## Mapping to the prespecified criteria

- Same tissue and age context: partly. E18 tendon fibril number is one context. Adult mechanics are a different outcome.
- Biological unit: fibrils per area in the developmental tendon. Mice are the unit of replication. The text reports 2 to 7 tendons from 2 to 6 animals at E18, and image counts (for example 34 images and 2,643 fibrils for wild type; 39 images and 2,124 fibrils for Col5a1+/-). It does not state which counts feed Fig 6B, so per-genotype n for the fibril-number percentages is unclear.
- Uncertainty: none reported. Only p values are given. No interaction test is stated; the analysis is one-way ANOVA by genotype.
- Controls: wild-type littermates appear as controls. Littermate matching for the compound cross is stated only generally.
- Scale: percentage reduction, not a fibril-number density, in the text reviewed.

## Verdict

Unresolved. No provisional structural interaction is retained. The paper's synergy wording is not supported by the prespecified additive contrast, which cannot be evaluated without intervals. There is no adequate contradiction either, so the result is not a downgrade.

Missing data needed to resolve:
1. Fig 6B values with per-genotype n, mean or median, and 95% intervals for fibril number at E18, with the genotype labels fixed.
2. Equivalent fibril-number data at P30, if it exists.
3. A same-experiment Col5a1 and Col11a1 combined-genotype tendon dataset with intervals. The two papers in the plan do not provide one.
4. Any human or non-tendon evidence on the double deficit. None was found in this pass.

## Limitations and scope

- Mouse tendon only. Developmental E18 structure is not adult function. The two new papers are adult or postnatal XI-only studies and add no evidence on the interaction.
- No functional endpoint matched to the fibril-number contrast.
- No inference about human benefit, adult rescue or treatment.
- Public sources only. Reuse licenses are not verified. No raw data were downloaded or stored.
- Source S569 title in the registry ("Coordinate interactions of collagens V and XI in developing tendon") differs from the published title ("Regulation of Collagen Fibril Nucleation and Initial Fibril Assembly Involves Coordinate Interactions with Collagens V and XI in Developing Tendon", J Biol Chem 2011;286:20455-20465). Registry correction pending.

## Relation to other issues

- [#197](issue-197-preserved-function.md): preserved function in Col5a1 models. Not the same question; #230 asks about interaction, not preservation.
- #195: lacks exposure-matched families, so it is not used here.

Review by 2027-03-30, or sooner on new evidence.

## Open items

Tracked 2026-12-30. Each item must be closed before the verdict can change.

1. Per-group sample sizes and 95% confidence intervals for Wenstrup et al. 2011 Fig 6A and Fig 6B. The text gives image and fibril counts, not per-genotype animal n, and no intervals. Source: [S569](https://pmc.ncbi.nlm.nih.gov/articles/PMC3121453/).
2. A combined collagen V and collagen XI dataset from the same experiment, with intervals, to test the interaction term directly. None of the sources checked provides one.
3. The corresponding-author address for Wenstrup et al. 2011. Axel will supply it from the first-page screenshot.
4. The non-additive tail signal in Fig 6A. This is a candidate from the figure, not a confirmed finding. The statistics are needed to confirm or reject it. Any claim of synergy stays unsupported until then.
