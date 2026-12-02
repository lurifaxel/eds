# Initial assessment: expression and perturbation evidence

Checked 2026-12-02. This is exploratory research, not treatment advice.

## Assessment

Public datasets can generate testable hypotheses about fibroblast expression and wound repair.
They cannot establish increased functional type V collagen or clinical benefit.
The human expression study is small and mixes mutation mechanisms.
The mouse intervention study concerns a conditional model and wound tissue, not direct human treatment evidence.
Independent replication, variant-specific experiments and functional protein assays are essential.

## Mechanisms and observations

- Type V collagen commonly contains two alpha-1(V) chains and one alpha-2(V) chain.
  It helps regulate heterotypic collagen fibril formation and diameter.
  [Chiarelli et al., 2019](https://doi.org/10.1371/journal.pone.0211647)
- COL5A1 null alleles can cause haploinsufficiency.
  Structural COL5A1 and COL5A2 variants can instead exert dominant-negative effects.
  These mechanisms should not be pooled as interchangeable.
  [Chiarelli et al., 2019](https://doi.org/10.1371/journal.pone.0211647)
- Patient fibroblasts showed altered extracellular matrix organization and expression.
  Culture, small numbers and mixed variants limit generalization and causal interpretation.
  [Chiarelli et al., 2019](https://doi.org/10.1371/journal.pone.0211647)
- In a mouse wound model, the authors reported altered integrin signaling and improved wound repair following experimental interventions.
  Cilengitide and wild-type fibroblast transfer were studied separately.
  These results do not establish benefit or safety in people with cEDS.
  [Kelly-Scumpia et al., 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11389543/), [GEO GSE264169](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE264169)
- COL5A1 transcriptional regulation remains an open research question here.
  Expression changes alone cannot establish correct protein assembly, secretion, deposition or fibril function.

## Dataset inventory

| Resource | Directly verified content | Principal limitations and use |
| --- | --- | --- |
| [GSE117680](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE117680) | Human cultured skin fibroblast arrays, GPL6244; four cEDS donors and nine controls. | Small, mixed-genotype case series; scan date is perfectly confounded with case status. See [sample audit](geo-sample-curation.md). |
| [GSE264169](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE264169) | Mouse wounded skin RNA-seq, 35 samples; two platforms; raw count files and SRA data. | Conditional Col5a1 model, bulk tissue and wound timing confound cell composition. Separate intervention and timepoint contrasts; check sample-to-count mapping. |
| [GSE92742](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE92742) | LINCS L1000 perturbation profiles and metadata. | Cell context, exposure and inference limit transfer to cEDS fibroblasts. Check exact release and cell coverage before querying. |
| [LINCS 2020 gene metadata](https://s3.amazonaws.com/macchiato.clue.io/builds/LINCS2020/geneinfo_beta.txt) | COL5A1, Entrez 1289, and COL5A2, Entrez 1290, both have `feature_space` = `best inferred`. | These are computationally inferred, not direct L1000 landmark measurements in this release. Confirm other releases independently. |
| [Every Cure MATRIX](https://docs.dev.everycure.org/releases/public_data_releases/) | Public knowledge graph, drug and disease lists are documented. | Graph associations and predictions are hypothesis-generating. Disease coverage, prediction access, version and constituent licenses need verification. |
| [Open Targets Platform](https://platform.opentargets.org/) | Target-disease evidence resource for triangulation. | Check disease identifiers, individual evidence and release before use. Association does not prove a therapeutic effect. |

The 2019 paper identifies two COL5A1 null alleles, c.2988del and c.1165-2A>G.
It describes COL5A1 c.4178G>A and COL5A2 c.2499+2T>C as structural dominant-negative variants.
The publication lists strains P1 to P4 in that order, but accession-level mapping should be checked against sample metadata before subgroup analysis.
Controls were unrelated and age-matched; patients included two females and two males.
Culture passage, donor variation and any unrecorded batch effects remain potential confounders.
[Chiarelli et al., methods](https://doi.org/10.1371/journal.pone.0211647)

GSE264169 contains day 14 and day 19 wounded skin comparisons, plus day 14 fibroblast-transfer and cilengitide experiments.
The series lists seven WT and seven conditional knockout samples at day 14, and three each at day 19.
The fibroblast-transfer arm has three listed samples; the cilengitide arm has four per listed group.
Do not combine experiments without verifying their platforms, controls, sample identities and raw count columns.
The published intervention is an experimental result, not a drug recommendation.
[GEO GSE264169](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE264169)

## Analysis protocol before ranking compounds

1. Record downloads, timestamps, source URLs, file hashes, versions, licenses and sample metadata.
2. Reconcile each sample with published variant, disease mechanism, tissue, donor, treatment, timing and batch.
   Flag unknowns and avoid unidentifiable comparisons.
3. Inspect array quality and normalization, gene annotation and count alignment.
   Prespecify contrasts, quality exclusions, covariates and multiple-testing correction.
4. Do not treat the human case-control contrast as disease-specific: case status and scan date are perfectly confounded.
   Two null-allele cases cannot support a reliable subtype signature alone.
5. Analyze mouse wound contrasts separately and assess cell composition and batch sensitivity.
   Do not treat wound closure, RNA changes and functional collagen as equivalent outcomes.
6. Check perturbation assay gene-space annotations, dose, time, controls, replicate quality and cell identity.
   Prioritize primary human dermal fibroblasts or validated relevant fibroblasts when available.
   Cancer cell lines may supply exploratory leads but do not represent cEDS tissue.
7. Treat signature reversal as a hypothesis, not proof of rescue.
   Compare against unrelated signatures and random controls; assess sensitivity to gene selection and dataset choice.
8. Seek independent replication and blinded experiments measuring allele-specific RNA, intact secreted type V collagen, matrix deposition, fibril structure and mechanics.
   Preserve negative results and consult disease and collagen specialists before interpreting translational relevance.

No computational differential expression, connectivity analysis or drug ranking has been performed for this assessment.
