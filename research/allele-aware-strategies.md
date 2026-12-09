# Allele-aware COL5A1 strategies

Issue [#7](https://github.com/lurifaxel/eds/issues/7). Exploratory targeted assessment, 2026-12-02. Independent review pending. No treatment is recommended.

## Decision question

Which experimental strategy most efficiently distinguishes increased functional output from a change in RNA alone? Gene specificity and allele specificity are different. An intervention can target COL5A1 while affecting both the intact and mutant alleles. A mutation-specific repair may instead act only on a particular mutant sequence.

The initial context is confirmed COL5A1 loss of function with a usable intact allele. A dominant-negative variant requires a separate analysis. Gene-wide activation could also increase harmful mutant product. Do not equate transcript abundance, editing, or a corrected reading frame with functional collagen V.

## Important adjacent evidence

[Splice modulation in COL7A1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11363305/) reduced abnormal intronic inclusion and increased type VII collagen protein in cells from two patients. The studied variants and collagen type differ from cEDS. This precedent does not establish correction of any COL5A1 variant or functional collagen V.

A [COL3A1 exon-skipping study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11354334/) reported efficient skipping without apparent phenotype rescue in its tested cells. Intracellular collagen III increased, while patient-cell matrix deposition decreased. The study did not support skipping the two investigated exons. This is a material negative result for assuming that frame-preserving collagen exon skipping restores function. It does not show that all exon skipping fails.

[EYA1 CRISPR activation](https://pmc.ncbi.nlm.nih.gov/articles/PMC11101721/) increased EYA1 transcript in patient-derived fibroblasts. Separate editing corrected an inversion in that model. EYA1 is not collagen; neither result establishes COL5A1 activation, allele selectivity, or cEDS rescue.

## Provisional comparison

Ranking reflects near-term information gain, not therapeutic effectiveness. No COL5A1 strategy below has demonstrated functional rescue in genotype-confirmed cEDS in this targeted search.

| Order | Strategy and applicability | Best next discriminator | Major limitations |
| --- | --- | --- | --- |
| 1 | COL5A1 miR-29 site protection. Potentially applicable across null variants retaining the same target site. | Confirm endogenous site and isoform use, then compare blocker, mismatch control, and broad inhibitor in donor-paired cells. | The human site evidence is a corrected reporter study. Site protection is gene-directed, not necessarily allele-specific. Delivery and off-target effects are unknown. |
| 2 | COL5A1 promoter activation, such as CRISPRa. A usable intact allele and promoter are required. | Test multiple independent guides with non-targeting controls and allele-resolved RNA. Compare protein and matrix endpoints. | Both alleles may activate. Expressed mutant chains may interfere. Fibroblast delivery and durability are unproven. |
| 3 | Variant-specific splice correction. Consider only when a defined aberrant splice event can be redirected toward a productive transcript. | Sequence full splice products before and after treatment, with untreated and control oligonucleotides. | Applicability is variant-specific. Exon skipping can produce dysfunctional chains or worsen dominant-negative effects. Normal-sized protein is not proof of function. |
| 4 | Variant correction by DNA or RNA editing. Requires a correctable sequence and measured allele selectivity. | Measure both alleles and unintended edits, then test functional protein and matrix. | Individual variants, editing outcomes, delivery, durability, and safety govern feasibility. DNA edits can be permanent. |
| Park | Broad miR-29 inhibition. Useful as a mechanistic comparator only. | Compare response and broader matrix markers with a site-directed approach. | It affects multiple genes and has context-dependent adverse preclinical evidence. |

The first rank assumes a blocker and endogenous site assay can be qualified. Both are currently unavailable or unvalidated here. Promoter activation or variant-specific correction can move first when donor data and reagents favor them.

A [2026 COL5A1 report](https://pmc.ncbi.nlm.nih.gov/articles/PMC13181039/) found normal and 139-base pseudoexon-containing products for c.1774-95C>T in a mutant minigene. A frameshift was predicted. Patient fibroblast RNA and protein were unavailable, so a null mechanism is unconfirmed. An ASO was not tested. This variant makes splice correction a concrete conditional lead, not a validated patient-cell target. It could outrank the general site-blocker experiment if an eligible donor and assays become available.

A separate de novo COL5A1 splice variant, c.2089-7_2089dupGTACACAG, was reported in a child described as cEDS [S403]. Mutant and reference minigenes were transfected into Flp-In-293 cells.
The mutant construct produced an 8-nt exon 22 extension, confirmed by sequencing, with a predicted frameshift [E224]. Endogenous patient RNA and collagen V protein were not tested.
Secretion, assembly, matrix function, and splice correction were also untested. This supports variant-specific diagnostic splice analysis, not a treatment claim.
It does not validate c.1774-95C>T.

### Public sequencing data check

The article links sequencing data to [BioProject PRJNA1356708](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1356708). NCBI SRA metadata list three public runs named proband, father, and mother: SRR35934443, SRR35934442, and SRR35934441. Their libraries are PCR-selected genomic amplicons, not RNA libraries. Each run contains one spot and 143 or 144 bases. These reads do not provide patient RNA-splicing evidence or establish endogenous pseudoexon inclusion. No sequence files were downloaded or reanalyzed. Metadata were retrieved from NCBI E-utilities on 2026-12-03; see source S139.

Reproduce the metadata check with these NCBI E-utilities calls:

- [SRA search](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=sra&term=PRJNA1356708&retmode=json)
- [Record summary](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=sra&id=41366059,41366058,41366057&retmode=json)

Independent review confirmed the SRA metadata and scope. The reviewer did not inspect read contents.

An [independent COL7A1 study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8302632/) found an unintended out-of-frame splice product after an exon-targeting oligonucleotide in normal fibroblasts. Check unexpected isoforms and both alleles rather than only the intended product.

## What the evidence can and cannot distinguish

The [human COL5A1 miR-29 reporter](https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2022.837581/full) supports sequence-dependent reporter regulation in HEK293T cells. It does not demonstrate endogenous site occupancy or blocker activity in dermal fibroblasts. The paper has [two](https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2025.1657780/full) [corrections](https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2026.1995652/full). The [GSE45564 analysis](gse45564-assessment.md) gives exploratory RNA signals after a broad family-reactive inhibitor, with unresolved donor independence.

An [ELN promoter activator](https://pmc.ncbi.nlm.nih.gov/articles/PMC3498887/) increased remaining-allele expression in deletion fibroblasts. In another patient line, mutant transcript increased when nonsense-mediated decay was blocked. This supports a gene-directed analogy, not allele-selective COL5A1 activation or a protein-safety conclusion.

A [COL6A1 editing study](https://pubmed.ncbi.nlm.nih.gov/35457228/) reported improved matrix after inactivating a dominant-negative allele in four patient fibroblast lines. It is not evidence that silencing an already null COL5A1 allele restores output. Another [COL6A1 guide study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10996683/) initially found edits in the wild-type allele. Measure both alleles rather than assume selectivity from guide design.

For confirmed haploinsufficiency, blocking the remaining allele or globally suppressing nonsense-mediated decay may worsen output or increase abnormal products. These are mechanistic concerns, not measured outcomes here. Splice-site variants may yield expressed abnormal chains rather than a null allele. [Direct COL5A1 patient evidence](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0020121) supports variant-specific RNA assessment.

## Next discriminating experiment

First validate patient genotype and null mechanism, COL5A1 isoforms, endogenous site use, and allele-informative markers. Establish the assay qualification gates in the [feasibility brief](assay-feasibility.md). If a blocker and specific controls can be designed, compare site blockade, matched mismatch control, broad inhibitor, and vehicle in paired cultures. Include several independent patient and control donors when available, and analyze donor-level contrasts.

Prespecify detectable effect thresholds, donor-level uncertainty, target engagement, viable cell counts, intact and mutant RNA, assembly, secretion, deposition, and matrix function. Measure collagen I and III and activation markers as competing outcomes. Confirm site dependence with an independently justified orthogonal perturbation where feasible. Sequence and quantify unintended effects on the intact allele.

No site engagement or no reproducible increase in intact-allele RNA with adequate sensitivity challenges the site-blocking hypothesis. Increased RNA without assembled protein challenges restoration at the protein stage. Matrix failure despite confirmed protein improvement challenges functional rescue. If no blocker can be qualified, test promoter activation as an independent gene-directed comparator rather than declaring the first hypothesis false.

This experiment is proposed, not performed. Donor access, reagents, thresholds, delivery, costs, and specialist review remain open. No human safety or treatment claim follows.

## Search limitations

This was a bounded search of primary literature and existing repository assessments, not a systematic review. The evidence includes related collagen disorders and different genes. Published interventions may have been missed. Neither direct patient-cell COL5A1 rescue nor negative proof of all possible strategies was established.

## Independent review

The configured AI scientific reviewer checked the direct variant, comparator studies, ranking, and falsification criteria. Its requested clarifications are incorporated. The review did not verify raw data or delivery feasibility and does not replace qualified specialist review.
