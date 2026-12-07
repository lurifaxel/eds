# Issue #149 analysis plan

Frozen 2026-12-07 before inspecting the GSE297406 target values. The issue body is the scope and resource authority.

## Question and hypotheses

Does passage 15 versus passage 5 materially alter baseline COL5A1 or COL5A2 RNA in the study's human dermal fibroblast source?

- **Hypothesis:** Passage-related culture changes materially shift collagen V transcripts and can confound patient/control or rescue comparisons.
- **Alternative:** Changes are small, donor- or batch-dependent, broad across collagen genes, or not reproducible from the deposit.
- **Limit:** This is a cultured, commercially sourced non-cEDS fibroblast study. Passage is not a direct measure of donor age or senescence causality.

## Fixed panel and contrast

- Targets: COL5A1 and COL5A2.
- Matrix comparators: COL1A1, COL1A2, COL3A1, COL11A1, and COL11A2, where directly measured and mapped.
- Cell-state markers: CDKN1A, CDKN2A, MKI67, PCNA, and TOP2A, where directly measured and mapped.
- Primary contrast: passage 15 versus passage 5, separately within this study and source.
- Practical reference: a 20% change, corresponding to log2 ratios of approximately +0.263 or −0.322 on a valid log2 abundance scale. This is a provisional decision aid, not an established threshold.
- Do not add genes after viewing collagen V values. Do not equate replicate batches with independent donors or match batch numbers across passages without direct provenance.

## Analysis gate

First verify sample titles, source, replicate units, mapping, count scale, primary-paper processing, target coverage, and reuse terms. If units are independent culture replicates, an unpaired contrast may describe the effect within this commercial cell source; it cannot estimate donor-to-donor variation. Fit the paper's stated TMM-normalized log2-CPM/limma approach only if sample units and design justify it and its settings can be reproduced. Otherwise report per-sample values and descriptive group summaries without inferential claims. Use batch-paired ratios only if the matching is explicit and biologically meaningful.

Report target and comparator effects, uncertainty when supported, sample-level values only in ignored local storage, and sensitivity to missing or zero-count features. Do not infer protein, assembly, matrix function, clinical benefit, or senescence causality. Do not pool with GSE226189 (#146), GSE282384 (#131), or other cohorts.

## Provenance and stop conditions

Use the official GEO processed count table and sample records. Do not download raw reads. Record file sizes, SHA-256 hashes, access date, mapping source, software versions, and transformations. Keep source counts and sample-level derived values under ignored `data/issue-149-passage/`. Track only aggregate outputs.

Stop if target mapping or count scale is unsupported, if replicate provenance prevents the planned estimand, if the paper already reports the target results adequately, or if rights cannot be established within the scope. Resource limits are 90 minutes of local CPU, 4 GB RAM, and 50 MB of processed downloads. No cloud, costs, outreach, patient access, laboratory work, or restricted sharing. Keep issue #36 blocked.

## Interpretation and follow-up

Concordant target shifts larger than the fixed comparators would support a passage-sensitive baseline in this cell source, not a cEDS mechanism. Similar changes across collagen comparators argue against selectivity. Wide or inconsistent estimates are inconclusive, not proof of no effect. Advance no therapeutic candidate from this assessment. Reopen only if independent donor-resolved passage data or relevant cEDS functional results become available.
