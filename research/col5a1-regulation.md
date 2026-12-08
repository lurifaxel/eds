# Functional COL5A1 output: targeted evidence assessment

Issue [#10](https://github.com/lurifaxel/eds/issues/10). Checked 2026-12-02. This targeted search is exploratory, not a systematic review or a treatment recommendation.

## Decision

A useful next question is whether miR-29b inhibition changes intact-allele expression and assembled collagen V in genotype-confirmed COL5A1-haploinsufficient fibroblasts. Evidence supports testing this mechanism, not clinical use. Direct cEDS rescue, specificity, and functional matrix effects remain unproven.

The strongest adjacent human result uses vascular EDS cells, not cEDS cells. Its pooled measurements prevent assessment of independent donor responses. Broad collagen changes and fibrosis-related effects are important competing outcomes.

## Evidence by regulatory layer

| Layer and model | Observation and comparator | Interpretation and limitation |
| --- | --- | --- |
| Human COL5A1 promoter | A promoter-reporter deletion study found multiple start sites and a proximal region binding nuclear factors, including Sp1. [Lee and Greenspan, 1995](https://pmc.ncbi.nlm.nih.gov/articles/PMC1135848/) | Reporter and binding assays identify regulatory elements. They do not establish selective activation of the intact allele in cEDS. |
| cEDS dermal fibroblast RNA | Eight of 28 informative probands had nearly absent expression from one COL5A1 allele. Cycloheximide treatment revealed approximately equal allele products. [Wenstrup et al., 2000](https://pmc.ncbi.nlm.nih.gov/articles/PMC1378044/) | This supports unstable mutant RNA in these cells. Translation inhibition is a diagnostic probe, not evidence of functional protein rescue. The cohort was selected for informative polymorphisms. |
| Mouse cell lines and miR-29b | Full-text review found miR-29b overexpression lowered, and siRNA knockdown raised, endogenous `Col5a1` RNA and whole-cell protein in NIH/3T3 and MC3T3-E1 lines. Reporter mutation supported sequence-dependent regulation. [Zhang et al., 2018](https://pubmed.ncbi.nlm.nih.gov/28829698/) | Mouse cell lines only. No human cEDS cells, COL5A2, secreted or assembled collagen, matrix deposition, or functional endpoint. Repeat experiments do not establish donor replication. See the [full-text reassessment](issue-71-three-paper-reassessment.md). |
| Human vascular EDS fibroblasts | A miR-29b-3p inhibitor increased COL5A1 RNA and intracellular α1(V) immunoblot signal versus a negative-control inhibitor. [Chiarelli et al., 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11727028/) | The disease involves COL3A1, not COL5A1 haploinsufficiency. RNA and protein samples were pooled from three patients. Immunoblot triplicates were technical replicates. |
| Human cardiac fibroblasts | Inhibition of miR-145-5p increased COL5A1 and α-SMA versus inhibitor control. A COL5A1 3′UTR reporter responded to the mimic in HEK cells. [Wang et al., 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13593628/) | This is an adjacent tissue model with broader fibroblast effects. The study does not demonstrate assembled collagen V rescue in cEDS skin. One of two COL5A1 GapmeRs did not significantly reduce the target. |
| Human corneal fibroblasts | Substance P increased COL5A1 RNA during an induced fibrosis model. The figure legend reports no significant increase in collagen V secretion at two or four days. [Słoniecka and Danielson, 2019, Fig. 2](https://pubmed.ncbi.nlm.nih.gov/31399750/) | The abstract broadly describes increased collagen secretion, whereas the type V figure legend reports no effect. This is not a cEDS model. A nonsignificant result is not proof of no effect. |

## Splicing, processing, and feedback evidence

In four COL5A1-haploinsufficient fibroblast samples, both exon 64A and 64B transcripts were detected despite loss of stable expression from one allele. The two exons encode alternative segments in the C-propeptide. This does not establish that either isoform improves collagen assembly. [Mitchell et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3999617/)

In one primary skin fibroblast model, TGF-β shifted the exon 64 splicing ratio toward 64B. The COL5A1 splicing change was not significant in two of three external datasets. A total COL5A1 RNA increase observed by RNA-seq did not validate by ddPCR. These experiments do not establish cEDS rescue. [Alli-Oke et al., 2026](https://link.springer.com/article/10.1186/s12860-026-00579-7)

A different COL5A1 splice-site variant produced an expressed abnormal transcript. Splice-site variants therefore cannot all be assumed to produce a null allele. Variant-specific transcript and protein testing remains necessary. [Symoens et al.](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0020121)

In an unrelated pulmonary fibrosis model, ADAMTS14 knockdown reduced COL5A1 RNA in patient-derived lung fibroblasts. Separate ADAMTS14-deficient primary lung fibroblast matrix proteomics showed increased collagen V signal. Peptide patterns supported reduced cleavage at reported sites. The authors interpret this as accumulation of inadequately processed collagen V. Their proposed matrix-feedback mechanism is not established in cEDS. [Ganzleben et al., 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13586800/)

These observations strengthen the case for measuring isoform balance, protein processing, and matrix function. They do not establish that changing splicing or inhibiting ADAMTS14 would restore functional collagen in cEDS.

## IL-33 depletion in human dermal fibroblasts

[Gatti et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7794291/) report increased COL5A1 RNA and cellular α1(V) immunoblot signal after IL-33 siRNA treatment. The comparator was scrambled siRNA in cytokine-activated normal human dermal fibroblasts. Figure 5 reports four independent experiments. The methods state that cells from at least two donors were pooled. Independent donor responses cannot be inferred.

This is a molecular perturbation in non-cEDS cells, not evidence that an IL-33 drug restores functional collagen V. The protein assay used cell lysates and does not establish trimer assembly, secretion, deposition, or matrix rescue. The observed broader myofibroblast-associated shift raises a competing fibrosis concern.

The results describe 24 hours of cytokine activation, while the gene-silencing methods describe 12 hours before harvest. Resolve that timing discrepancy before replication. A mouse neutralizing-antibody experiment did not reproduce a particular kidney collagen transcription result. It does not establish that extracellular blockade mimics intracellular siRNA depletion.

The associated [GSE149917](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE149917) contains human fibroblast microarrays under IFN-γ with or without TGF-β. A targeted descriptive reanalysis verified sample metadata and probe mappings. Its context-specific RNA differences do not establish functional collagen V or a treatment effect. See the [assessment](gse149917-assessment.md). Independent critical review is pending.

## Important constraints and competing explanations

- miR-29b affects multiple extracellular matrix genes. The vascular EDS study also found increased intracellular type I collagen signal. Increased α1(V) alone does not demonstrate a correctly assembled heterotrimer.
- The vascular EDS paper pooled patient material before qPCR and immunoblotting. Technical replicates cannot establish reproducibility across donors or quantify biological variability.
- Fibroblast activation, culture conditions, tissue origin, and donor genotype may explain responses. A rise in total COL5A1 RNA could reflect mutant RNA rather than productive intact-allele output.
- The corneal study's abstract and type V figure legend differ in their broad description. The figure-specific result should not be generalized to all timepoints or tissues.
- miR-145-5p inhibition changes cardiac fibroblast phenotype. A higher COL5A1 signal alone cannot establish beneficial matrix remodeling.
- Evidence for a causal transcriptional feedback loop or therapeutic splicing intervention in COL5A1 haploinsufficiency remains insufficient. The adjacent models do not establish absence or efficacy.

## Falsifiable next step

First assess feasibility and costs for a blinded, paired donor-cell experiment with genotype-confirmed haploinsufficient and control fibroblasts. Use independent donors as biological replicates and prespecify minimum effect sizes and uncertainty bounds.

Compare a miR-29b-3p inhibitor with a matched negative control. Confirm target engagement and quantify intact- and mutant-allele RNA separately where informative markers permit. Measure both collagen V chains, assembled secreted collagen, matrix deposition, fibril structure, and a relevant functional endpoint.

With an adequately sensitive prespecified assay, increased intact-allele RNA without increased assembled secreted protein would challenge restoration at the protein stage. No reproducible matrix improvement despite verified functional collagen increase would challenge the downstream rescue hypothesis. Include viability, broad collagen expression, and fibrotic markers as competing outcomes.

This is a proposed research design, not an executed experiment. Its choice, measurements, feasibility, and safety require domain expert and laboratory review before execution.

## Search and reproducibility

Searches targeted COL5A1 promoter, haploinsufficiency, miR-29, and fibroblast perturbations. Sources above are primary papers checked directly on 2026-12-02. Search results were not exhaustively screened. Full methods were not accessible for every source; the mouse miR-29 study is assessed from its indexed abstract.

## Independent critical review

A separate AI reviewer checked the initial regulation evidence and found no blocking factual errors. A second AI reviewer checked the added splicing and processing evidence against primary sources. That review clarified that cleavage was inferred from peptide patterns. The review prompted an explicit sensitivity requirement for interpreting negative experiments. This targeted review is not systematic or a substitute for specialist assessment.

## Full-text update, 2026-12-08

The Zhang full text was supplied locally and reviewed under issue #71. It clarifies that the reported bars summarize independent repeat experiments with individual samples run in triplicate. Exact culture-level independence remains unspecified; these are not independent donors. The article does not test COL5A2 or collagen V secretion, assembly, matrix function, or human cEDS cells. It does not change the untested status of H6 or the proposed donor-resolved assay.
