# Conditional Col5a1 mouse wound study: critical appraisal

Issue [#6](https://github.com/lurifaxel/eds/issues/6). Reviewed 2026-12-02. This appraisal concerns preclinical evidence, not treatment advice.

## Decision

The study supports a testable downstream wound-repair hypothesis. It does not show benefit from cilengitide started after injury. It does not establish restored functional type V collagen or efficacy in people with cEDS.

Before reanalyzing expression data, resolve the [GEO treatment and count ambiguities](geo-sample-curation.md). The most informative experimental follow-up would test post-injury interventions in a genotype-relevant model with prespecified mouse-level outcomes.

## What the study tested

[Kelly-Scumpia et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11389543/) used inducible fibroblast-specific conditional Col5a1 deletion in adult mice. Cre-negative floxed littermates were controls. This acute conditional model is not equivalent to lifelong human COL5A1 haploinsufficiency.

The authors report improved wound closure after systemic cilengitide compared with vehicle. Administration began 24 hours before wounding and continued until harvest. The study does not test starting this intervention after an injury.

The authors also report improved wound closure after wild-type fibroblasts were injected on day 3. They report no improved closure after conditional-knockout fibroblast transfer. This negative comparison argues against assuming any fibroblast injection is sufficient. It does not identify which properties of wild-type cells matter.

A biochemical total-collagen assay and wound size were measured. These endpoints do not establish assembly, secretion, or function of collagen V specifically. Bulk wound RNA reflects mixed cell populations and can change with tissue composition.

## Reporting and design uncertainties

- Figure 3B labels flow cytometry as day 14, while the results text describes day 7. Figure 3E describes wound size at day 10. The results text refers to the same figure at day 14. The correct comparison time needs clarification.
- Figure 3H describes fibroblast transfer but labels the treated group `cilengitide` in its sample-size text. Do not infer the intended label or treated-group sample size.
- Figure 3C lists wild-type `n=4` alongside two males and three females. Figure 2B also lists a group size inconsistent with its sex counts. These discrepancies require source clarification.
- Figure 3A reports 36 and 52 atomic-force measurements from at least three mice per group. It reports a Mann–Whitney test without explaining how measurements nested within mice were handled. This raises a unit-of-analysis concern, not proof of an invalid test.
- The results and Figure 2 describe a twofold expression threshold. Methods describe threefold. Multiple-testing handling and the exact code require clarification before reproducing gene lists.
- Randomization and blinded outcome assessment were not located in the main article. Absence from the article does not establish that they were absent from the experiment.

The [primary paper PDF](https://escholarship.org/content/qt1jh2p26q/qt1jh2p26q.pdf), pages 4–8 and 13–14, contains these descriptions. The [GEO series](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE264169) contains additional conflicting treatment fields.

## Competing explanations and next test

Closure could reflect altered inflammation, cell composition, contraction, or wound-specific effects rather than corrected collagen production. The authors did not establish the contribution of inflammation to impaired repair. These explanations are not mutually exclusive.

A separate [Col5a1 heterozygous mouse study](https://pubmed.ncbi.nlm.nih.gov/26713685/) reported slower wound healing and altered fibroblast behavior. It provides a more genotype-relevant model, but it does not establish intervention benefit.

A future test should prespecify post-injury timing, matched controls, mouse-level analysis, blinded assessment, relevant tissue function, and adverse outcomes. A null result is informative only with confirmed exposure and adequate sensitivity. Seek independent replication and qualified oversight before any translational interpretation.

## Independent review

A separate AI reviewer checked the primary paper and corrected an overbroad statement about post-injury treatment. The review also identified an additional flow-cytometry timing discrepancy. This targeted review is not specialist assessment. No new animal experiment or clinical study has been conducted.
