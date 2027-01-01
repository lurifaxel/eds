# Issue 230: does collagen XI modify the effect of Col5a1 haploinsufficiency?

Status: provisional public-source audit, 2026-12-30. Unresolved. Independent AI source check of Figure 6 completed 2026-12-31. Full audit review remains pending. Expert review is needed before any use beyond research triage.

Plan source: [#230](https://github.com/lurifaxel/eds/issues/230), Luna P1 T03. Analysis run on Haiku 5.5.

## Question and prespecified contrast

Question: does reduced collagen V change its effect depending on collagen XI status, beyond the sum of the two independent developmental effects?

Contrast, fixed before analysis: on fibril number per area at the same developmental stage, with the same tissue and age context.
On the loss scale, interaction term = effect(double deficit) minus effect(V-reduced alone) minus effect(XI-reduced alone), on the absolute scale. A positive value would mean the double deficit is worse than additive.
The ratio-scale version is also reported: expected retained fraction under independence = fraction(V) x fraction(XI).

Decision thresholds:
- Retain a structural interaction only if the interaction term's 95% confidence interval excludes zero in the same tissue and age context, with replication in an independent dataset.
- Downgrade requires an adequately powered, same-context comparison and a justified equivalence margin. No numeric margin was specified.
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

Both manuscripts were available for local source review. Neither tests a collagen V by collagen XI interaction, so neither changes the contrast. They are relevant to the XI-only part of the decomposition.

Overlap: both papers come from the same laboratory (McKay Orthopaedic Research Laboratory) as PMC7722227 (the Scx-Cre knockout paper). The Cohen et al. paper states it uses the Scx-Cre Col11a1 model described in that earlier work. The Ye et al. paper's model citation does not clearly point to PMC7722227 in the extracted text, so its line overlap is unverified. Shared models and laboratories do not establish independent replication or shared animals. Cohort overlap remains unverified. They are not the same model as S569, which is a germline heterozygous Col5a1 and cho line. No cohort overlap with S569 is claimed.

Unverified: any contradictory or human evidence, and quantitative per-genotype n and intervals (the extraction did not capture them).

## What S569 reports

Model: heterozygous Col5a1 and heterozygous or null Col11a1 mice, plus compound genotypes, in tendon (FDL). Mouse, developmental stage, not adult.

- P60 Col5a1+/- FDL (n = 7 vs 6 wild type littermates): cross-sectional area reduced, stiffness reduced, maximum load, maximum stress and modulus not significantly different. Adult mechanics are not a matched structural test of the interaction.
- P30: Col5a1+/- fibril structure described as comparable with wild type. Fibril numbers are not reported in the extracted text for P30.
## Figure 6 extraction, 2026-12-31

[Original panels](https://pmc.ncbi.nlm.nih.gov/articles/PMC3121453/figure/F6/) and S569 methods, E18 mouse flexor digitorum longus tendon. V and XI denote Col5a1 and Col11a1. The first two counts are from the diameter methods. Panel B percentages are printed reductions in fibrils per square micrometre relative to WT. No bar heights were digitized.

| V | XI | Images | Fibrils | 6A median (nm) | 6A Q3−Q1 (nm) | 6A Q4−Q3 (nm) | 6B reduction |
|---|---|---:|---:|---:|---:|---:|---:|
| +/+ | +/+ | 34 | 2643 | 35.1 | 7.1 | 17.4 | reference |
| +/− | +/+ | 39 | 2124 | 37.7 | 7.2 | 17.6 | 20% |
| +/+ | +/− | 41 | 1974 | 43.2 | 10.0 | 24.2 | 29% |
| +/− | +/− | 58 | 1252 | 39.0 | 11.1 | 37.6 | 26% |
| +/+ | −/− | 43 | 2050 | 35.1 | 14.6 | 68.5 | 28% |
| +/− | −/− | 57 | 1094 | 34.8 | 16.1 | 75.5 | 44% |

The upper tail broadens in the compound groups. Q4 depends on the sampled maximum and sample size. A pooled tail cannot establish an animal-level interaction. The methods describe two 0.18 μm² fields per image and 54–94 fibrils per field. Even the implied WT minimum (34 × 2 × 54 = 3672) exceeds 2643. Preserve the printed counts and seek clarification before relating them to density.

## Additive check on reported point estimates

Using rounded percentages, density contrast D = compound − XI alone − V alone + WT, in percentage points of WT. This reverses the loss-scale sign above. Positive D indicates less loss than additive expectation. Negative D indicates excess loss.

- XI heterozygous: 26% loss versus 20 + 29 = 49% additive or 100 × (1 − 0.80 × 0.71) = 43.2% multiplicative. D ≈ +23 points.
- XI null: 44% loss versus 20 + 28 = 48% additive or 100 × (1 − 0.80 × 0.72) = 42.4% multiplicative. D ≈ +4 points.

Assuming percentages were rounded to the nearest integer, rounding alone permits approximately +21.5 to +24.5 points for XI heterozygotes and +2.5 to +5.5 for XI nulls. These are rounding bounds, not sampling intervals.

Neither point estimate favors excess loss on the additive scale. The authors describe synergy. The V-only comparison with WT was nonsignificant, other mutants differed from WT at p < 0.001. The compound null differed from the other mutants at p < 0.001. These pairwise comparisons cannot establish or exclude interaction.

Independent AI source review (Codex review230, 2026-12-31) verified panel B labels, signs, tail widths and sampling caveats. No qualified human review. Public read access, reuse rights unverified. Local source snapshots only. SHA-256 for [PMC HTML](https://pmc.ncbi.nlm.nih.gov/articles/PMC3121453/) 0cfbdaf1c62b36b16cce4b2beca0d7f8b628273aa04fe3c3f9a2d67d02acbfbd and [panel JPEG](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/815f/3121453/dc0ec0633ecd/zbc0271164680006.jpg) c9e36fbf034d7f05e3ae2ec52e2f74decf16019e62a3f219081f55ec5c67bc95.

## Mapping to the prespecified criteria

- Same tissue and age context: partly. E18 tendon fibril number is one context. Adult mechanics are a different outcome.
- Biological unit: fibrils per area in the developmental tendon. Mice are the unit of replication. The text reports 2 to 7 tendons from 2 to 6 animals at E18, and image counts (for example 34 images and 2,643 fibrils for wild type; 39 images and 2,124 fibrils for Col5a1+/-). It does not state which counts feed Fig 6B, so per-genotype n for the fibril-number percentages is unclear.
- Uncertainty: 6B shows error bars of unspecified type. The legend reports ANOVA comparisons without animal-level intervals or a factorial interaction test.
- Controls: wild-type littermates appear as controls. Littermate matching for the compound cross is stated only generally.
- Scale: percentage reduction, not a fibril-number density, in the text reviewed.

## Verdict

Unresolved. No provisional structural interaction is retained. The paper's synergy wording is not supported by the prespecified additive contrast, which cannot be evaluated without intervals. There is no adequate contradiction either, so the result is not a downgrade.

Missing data needed to resolve:
1. Fig 6B values with per-genotype n, mean or median, and 95% intervals for fibril number at E18, with error-bar definitions and nesting by mouse and tendon.
2. Equivalent fibril-number data at P30, if it exists.
3. A same-experiment Col5a1 and Col11a1 combined-genotype tendon dataset with intervals. The two papers in the plan do not provide one.
4. Any human or non-tendon evidence on the double deficit. None was found in this pass.

## Limitations and scope

- Mouse tendon only. Developmental E18 structure is not adult function. The two new papers are adult or postnatal XI-only studies and add no evidence on the interaction.
- No functional endpoint matched to the fibril-number contrast.
- No inference about human benefit, adult rescue or treatment.
- Public sources only. Reuse licenses are not verified. No raw data were downloaded or stored.

## Next decision

The original compound genotypes and published correspondence details are already available in S569. Seek per-mouse diameter distributions and densities, animal and tendon counts by group, field selection and aggregation rules, and the analysis unit. Estimate uncertainty separately by XI dosage if recoverable. Otherwise leave the interaction unresolved and prioritize #224. Keep any unpublished material local.

## Additional public leads

The [2025 ORS abstract](https://www.ors.org/wp-content/uploads/AM25/1769.pdf) reports a developmental patellar comparison with a different Col5a1 knockout and Col11a1 knockdown design.
It suggests structural changes but does not supply a comparable animal level factorial interval for the prespecified contrast.
It lacks an XI-only arm and cannot estimate the factorial interaction.
Its P30 patellar knockout design also differs from the E18 FDL comparison.

A [human Achilles association study](https://bjsm.bmj.com/content/47/9/569) reports common variant haplotype associations.
These are not cEDS null allele comparisons and do not establish causal buffering.

For either XI dose, estimate the contrast from mouse level densities with uncertainty accounting for litter and nested fields.
If using WT normalized values, propagate uncertainty from the shared WT denominator.
The published percentages do not supply the required animal level variances or covariance.
No confidence interval or interaction significance can be reconstructed from them.

Independent AI review supports the unresolved verdict. Full verification of every image count remains incomplete.

The [2024 ORS abstract](https://www.ors.org/wp-content/uploads/AM24/1314.pdf) reports a related postnatal Achilles comparison.
Its compound null and heterozygous design does not establish independent replication of the E18 factorial contrast.
Cohort independence remains unverified.
