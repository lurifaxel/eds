# Issue #170 analysis plan

Status: frozen before inspecting GTEx transcript count matrices. Protocol deviation documented 2026-12-11.

## Question

Do processed GTEx v9 long-read counts provide reproducible donor-level support for COL5A1 transcript models whose annotated 3′ ends retain or omit the five previously mapped miR-29 seed matches? COL5A2 is a fixed comparator only where annotation correspondence is clear.

This analysis can assess support for transcript models in cultured healthy fibroblast lines. It cannot establish exact polyadenylation, endogenous miRNA binding, allele selectivity, cEDS isoform use, or functional collagen V.

## Fixed targets and transcript-end classes

Use only COL5A1 and COL5A2. Reuse the five COL5A1 GRCh38 positions in [the #75 transcript map](col5a1-mir29-transcript-map.md): 134842856–134842861, 134843342–134843348, 134843382–134843389, 134843716–134843723, and 134844097–134844103. Do not rescan motifs, add sites, or inspect a wider gene panel.

For the fixed COL5A2 comparator, use only the two previously mapped positions, 189032951–189032957 and 189032873–189032880 on the negative strand. Include them only if their full site intervals and coding-region relationship crosswalk to the GENCODE v26 transcript model. Otherwise report the comparator as unresolved. These are sequence matches, not binding evidence.

For each transcript model, orient coordinates by strand and record which fixed sites lie within its annotated exons and downstream of its coding sequence. Classify models as:

1. **All-site model:** annotated 3′ structure includes all five sites.
2. **Partial-site model:** includes one to four sites.
3. **No-site model:** annotated 3′ structure includes none of the five sites.
4. **Unresolved model:** feature structure, coding sequence, genome build, or transcript crosswalk does not support a reliable class.

These are annotation classes, not verified cleavage-end isoforms. An apparent short model is not evidence of a true proximal end unless source evidence establishes completeness. Report model-level ambiguity separately.

## Sample units and exclusions

The biological unit is the independent donor-derived fibroblast line. Repeated sequencing runs or technical library replicates do not increase donor count. Include only unperturbed or explicitly matched control cultures with verified labels. Exclude PTBP1 knockdown and all other treated samples from the primary analysis. Do not infer control status from column order, sample name patterns, or expression values.

If the public sample crosswalk cannot map a count column to donor and treatment condition, exclude that column from the primary analysis. If independent donor identity cannot be verified, report descriptive sample support without a donor-replication claim.

## Predeclared evidence thresholds

For each model and donor, use the unnormalized transcript count as deposited. A model has **low read support** with 1–9 assigned reads in a donor and **usable assigned support** with at least 10 reads in a donor. Call a class **recurrent across donors** only when at least two independent eligible donors each have at least 10 reads in one or more class members.

These are operational reporting thresholds, not statistical significance or proof of a complete transcript end. Report eligible donor count and class-specific donor counts. Do not calculate inferential p-values or claim absence from zero counts. Where counts are unavailable for a matched GENCODE transcript, mark cross-annotation comparison unresolved rather than imputing correspondence.

For class-level donor support, use the maximum single transcript count across a donor's eligible libraries and class members. Do not sum or average library counts. This conservative rule prevents repeat sequencing or protocol libraries from inflating donor support.

## Analysis sequence

1. Verify the GTEx portal terms, file identity, checksum, annotation build, count scale, columns, and public sample metadata before reading target counts.
2. Resolve control condition and donor mapping from authoritative published or repository metadata. Keep unverified columns out of the primary analysis.
3. Inspect only GTF features required to map COL5A1 and COL5A2 models and the fixed COL5A1 sites. Cross-check transcript identity against GENCODE v26 where correspondence is explicit.
4. After the above checks, read counts only for the fixed targets and eligible controls. Summarize counts by end class and donor; never pool technical replicates as biological replicates.
5. Perform a sensitivity summary at any read count above zero and at the predeclared 10-read threshold. Do not treat either threshold as biological validation.
6. Publish aggregate findings only. Keep downloaded matrices, donor/sample-level outputs, and unpublished values under ignored `data/issue-170-gtex-transcript-ends/`.

## Decision rule

Change future assay-reference guidance only if multiple eligible donor lines show recurrent assigned support for a clearly resolved transcript class and annotation correspondence is independently checked. Even then, recommend covering both site-retaining and site-omitting references unless a true end is independently verified. If controls, donor mapping, or end completeness cannot be established, report feasibility only and retain the current uncertainty.

## Provenance and rights

Use the GTEx v9 public processed FLAIR annotation and transcript counts, plus the separate GENCODE v26 quantification, from the [official GTEx downloads page](https://gtexportal.org/home/downloads/adult-gtex/). The source paper identifies GRCh38 and these public processed resources. Review the current [GTEx terms](https://gtexportal.org/home/license) before retrieval and record local checksums, retrieval date, sizes, and relevant terms. The paper's PMC record permits text mining under a fair-use notice; do not redistribute its supplementary workbook or contents. Do not retrieve controlled raw reads, WGS, or identifiable genotype information.

## Protocol deviation

After the count files were opened, the official GTEx sample API confirmed tissue identity but did not establish the preparation or perturbation condition for the six `0008` sample IDs. Their count summaries are exploratory and excluded from the prespecified primary evidence. Do not describe them as baseline, untreated, or eligible controls without an authoritative sample-to-condition crosswalk. This deviation does not change thresholds or justify a treatment comparison.

## Completion and review

Deliver a reproducible script, focused offline validation, an aggregate report, source/evidence registry updates, and an independent critical review. Preserve null or infeasible findings. Keep #36, #38, and #70 blocked unless their documented prerequisites independently change.
