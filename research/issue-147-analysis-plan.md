# Issue #147: NRF2 and collagen V regulation analysis plan

**State:** Frozen before inspecting COL5A1/COL5A2 target-level results.
**Question:** In human primary papillary dermal fibroblasts, do two independent NRF2 siRNAs alter COL5A1/COL5A2 RNA, and are effects selective relative to fibrillar-collagen and redox markers?

## Scope

This is a non-cEDS perturbation analysis. It tests NRF2-depletion associations, not NRF2 activation, causal mediation, collagen V restoration, or therapeutic efficacy. The study's stable-shRNA protein and fibril experiments will be reported separately from transient-siRNA RNA-seq.

## Frozen target panel and contrasts

The fixed panel is COL5A1, COL5A2, COL1A1, COL1A2, COL3A1, COL11A1, COL11A2, ZNF469, ELN, NQO1, SLC7A11, and NFE2L2. These targets cover collagen V, fibrillar-collagen comparators, the proposed ZNF469 mediator, elastin, and NRF2 target engagement.

The primary contrasts are siNrf2_1 versus siCtrl and siNrf2_2 versus siCtrl. Do not combine siRNAs or count them as biological replicates. The shared control is not duplicated as separate biological evidence. A paired or donor-blocked model is permitted only if donor matching is explicit in the source metadata. Otherwise report per-library values and descriptive contrasts without inferential P values.

## Measurement and inference

Verify accession-to-library mapping, donor units, control identities, sample pairing, gene identifiers, count scale, and reuse terms before modeling. Use raw integer gene counts and an appropriate count model if supplied values and design support it. If only normalized or transformed estimates are available, do not treat them as raw counts; use the documented scale and restrict claims accordingly.

Report all panel estimates, uncertainty, detection, and the direction for each siRNA. Apply Benjamini–Hochberg correction across all prespecified gene-by-siRNA contrast tests if inferential testing is justified. Do not test additional genes after seeing panel outcomes.

Selection criteria are not used to drop observations unless the source study documents exclusion before analysis. Report all available donors and any source-excluded libraries. Treat the stable-shRNA assays as distinct, with their own sample unit and endpoint.

## Interpretation gates

Concordant target directions across siRNAs support a repeatable perturbation association, not specificity or mediation. Effects similar to COL1A1/2 or COL3A1 do not support collagen-V-selective regulation. Discordance or broad matrix changes favor nonspecific, off-target, or context-dependent explanations.

RNA effects do not establish protein abundance, secretion, assembly, deposition, fibril architecture, or function. Stable-shRNA fibril findings cannot be assigned to COL5A1/2 unless the study directly measures those chains.

The mouse constitutively active Nrf2 study is contextual, not a matched activation contrast. Species, intervention direction, assay, and tissue context differ. Do not infer the opposite response from NRF2 knockdown.

## Stop conditions and reproducibility

Stop inferential analysis if donor units, control mapping, count scale, direct target coverage, licensing, or appropriate normalization cannot be verified. Preserve descriptive values and the reason for stopping. Do not download raw reads, use cloud resources, contact authors, purchase resources, or conduct experiments.

Keep source files local and ignored. Record source URLs, access date, bytes, SHA-256, software versions, transformations, and commands. Independent review is required before integration.
