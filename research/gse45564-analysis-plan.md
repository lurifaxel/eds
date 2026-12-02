# GSE45564 exploratory analysis plan

Issue [#32](https://github.com/lurifaxel/eds/issues/32). Recorded 2026-12-02 after COL5A1 and COL5A2 values were inspected. Those targets are not prespecified confirmatory tests.

## Question and contrast

Compare miR-29a inhibitor with control inhibitor in the six GEO-labeled biological replicates. The cells are normal human dermal fibroblasts, not genotype-confirmed cEDS cells. Donor independence, pairing, randomization, and treatment batch are unresolved.

The target hypothesis is higher COL5A1 and COL5A2 signals. Alternatives include broad matrix activation, probe effects, donor composition, and other confounding. RNA signals cannot falsify or establish assembled collagen V rescue.

## Exploratory context panel

Before inspecting the additional signal rows, select COL1A1, COL1A2, COL3A1, ACTA2, FN1, CTGF, TET1, TET2, and TET3. These represent broad matrix, cell-state, and reported perturbation context. They are not independent validation or a fibrosis diagnosis.

Use the current GEO GPL6244 gene-symbol annotation. Retain transcript clusters only when every listed gene symbol is identical to one panel gene. Report every qualifying cluster separately. Exclude clusters annotated to multiple distinct genes. Do not select probes based on observed effects or combine clusters as independent genes.

## Analysis and decision limits

Report each sample, group means, group standard deviations, log2 mean difference, and the ratio of geometric means. Standard deviations describe observed arrays, not between-donor uncertainty. No paired analysis is justified.

As an additional post hoc sensitivity check, omit one array per group in every combination. Report its range without treating it as a confidence interval.

Do not report p-values, confidence intervals, false-discovery rates, or adjusted significance without verified experimental independence and design. Therefore the requested inferential multiple-testing control is infeasible here. This limitation also prevents a statistically defensible null or positive donor-level conclusion.

Evaluate signal direction and broad co-response descriptively. Preserve zero, opposite, and ambiguous results. Independently validate the annotation mapping and calculations. Prespecify targets, exclusions, multiplicity, and decision thresholds in an independent donor-resolved experiment before accessing its outcomes.
