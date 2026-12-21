# Does human COL5A1 3′ UTR variation give a dose-to-function anchor?

Issue [#191](https://github.com/lurifaxel/eds/issues/191). Assessed 2026-12-21 by Luna. **Provisional: independent critical review and qualified human genetics review are pending.** Research stays exploratory. No treatment recommendation, and no restoration threshold is derived or implied.

## Bottom line

1. **No human dose anchor exists on this record.** The 3′ UTR literature reports a direction that is internally coherent on paper (T allele of rs12722: higher reporter activity, greater stiffness in two of four in vivo studies, more injury risk in all three rs12722 meta-analyses). Each link is weak, and the links are not independent evidence of one causal chain. Outcome: **negative-to-inconclusive**. Under the issue's own rules, this completes the task.
2. **The measured quantity is not COL5A1 dose.** The only mRNA-stability measurement is a luciferase reporter on whole patient-derived 3′ UTR clones that differ at about seven linked sites. No study measures endogenous COL5A1 mRNA, protein or assembled collagen V by genotype in tendon or skin. GTEx V10 fine-mapping finds no credible set in cultured fibroblasts, either skin tissue or skeletal muscle, and none of the eight tissues that have one contains a 3′ UTR variant.
3. **The in vivo mechanical results do not replicate cleanly.** Two positive (Kirk 2016, about 30% stiffness difference in the quadriceps muscle-tendon complex; Kubo 2013, about 18% in knee-extensor tendon structures only), two null (Foster 2014 patellar tendon; Miyamoto-Mikami 2019 hamstring shear modulus, n=363), and one gene–gene study pointing the other way (Beckley 2022).
4. **The injury-risk meta-analyses agree on the sign for rs12722 but not on much else, and they depend on analysis choices.** Pabalan 2018 reaches uniformly significant, homogeneous results only after post hoc outlier removal, and its pre-outlier rs12722 dominant and codominant models were heterogeneous (I² 69% and 75%). Guo 2022 finds heterogeneity and no tendon-only association, and disagrees with Pabalan on rs13946. Lv 2018 chose its genetic model from the pooled data. **Correction to the issue's scoping text:** Pabalan's pre-outlier rs12722 homozygous and recessive models were already nominally significant (details below).
5. **Biobank-scale evidence does not support the locus for Achilles injury.** A UK Biobank plus Kaiser GWAS (12,354 cases) found three loci, none at COL5A1. Its candidate-SNP table tested COL5A1 only through rs1134170 (OR 1.00, p = 0.89), not rs12722 or rs13946. A rotator-cuff UK Biobank GWAS also reported no COL5A1 locus.
6. **Mapping check: no common single-nucleotide variant falls inside a mapped miR-29 site.** The lead pass was right for rs13946, rs12722 and rs3196378. **One common variant needs a qualification the lead pass did not make:** the rs16399 ATCT repeat polymorphism begins on UTR position 1086, the final A of the 8mer at 1079–1086. All three repeat-length alleles retain the 8mer, so no allele destroys the seed match.

## Decision rules, stated before appraisal

These follow the issue text.

- *Favorable:* a consistent direction survives critical appraisal across reporter, in vivo mechanics and risk data, with replication and no contradiction from biobank data.
- *Negative:* associations are heterogeneous, underpowered, unreplicated at scale or contradicted by biobank data.
- *Inconclusive:* name the single missing comparison.
- *Falsification of the direction claim:* two or more adequately sized, independent genotype-stratified mechanical studies find no difference, or a large biobank finds no locus signal.
- No numerical restoration threshold is derived from these data.

Result: the direction claim is **not falsified but not supported**. It fails the favorable criteria on replication and on contradiction by null mechanical studies and by the GWAS. It is inconclusive more than negative, because the biobank result concerns a different phenotype from the mechanical one (see Replication position).

## Provenance and access

Verified directly on 2026-12-21 through NCBI E-utilities: PubMed records for every cited paper, PMC full text where openly licensed, the NM_000093.5 GenBank record and dbSNP summaries. GTEx V10 SuSiE archive downloaded from the public GCS object and checked against the previously recorded MD5 and SHA-256 (S284).

**Network refusals, recorded rather than worked around.** The agent proxy refused `doi.org`, `www.biorxiv.org`, `pan.ukbb.broadinstitute.org`, `r10.finngen.fi`, `www.finngen.fi` and `api.ncbi.nlm.nih.gov` (variation API) with HTTP 403, and reported nine more refused hosts without naming them. Connections to the following also failed (no HTTP status returned) and `europepmc.org` returned HTTP 403: ScienceDirect, the Wiley/Physiological Society site, EBI (GWAS Catalog), gnomAD, Ensembl REST, the GTEx portal API, UCSC, TargetScan and PheWeb. Consequences:

- **Laguette 2011, Kirk 2016, Collins and September 2023, Foster 2014, Beckley 2022, Abrahams 2013 and 2014, Lim 2015 and Tashjian 2021 are appraised at PubMed-abstract level only.** For these I cannot say what the full texts report about multiplicity handling, exact genotype counts, or how alleles were defined.
- No GWAS Catalog, gnomAD constraint, TargetScan conservation or UK Biobank / FinnGen summary-statistic lookup was possible. The rs12722 p-value in the Achilles GWAS is therefore unknown to me.
- dbSNP frequencies come from the `global_mafs` field of the NCBI esummary response, not from gnomAD directly.

## Source appraisal

The four evidence classes are kept separate and never pooled.

### A. Reporter measurement (not endogenous output)

| Study | What was measured | Result | Limits |
| --- | --- | --- | --- |
| [Laguette et al. 2011](https://pubmed.ncbi.nlm.nih.gov/21609763/), *Matrix Biol* 30:338–45 (S530) | Firefly luciferase with COL5A1 3′ UTRs cloned from Achilles tendinopathy (AT) patients and asymptomatic controls; "C-form" predominant in controls, "T-form" in patients | Luciferase activity 69.0 ± 22.0% (N=24) for C-form versus 90.6 ± 13.7% (N=30) for T-form, p<0.001. A functional hsa-miR-608 site and further regulatory elements by deletion constructs. | Whole-UTR clones. [Abrahams et al. 2014](https://pubmed.ncbi.nlm.nih.gov/24085259/) (S543) describes the two forms as differing by **seven tightly linked polymorphisms**, including rs12722 and the rs71746744 repeat, so the effect cannot be attributed to rs12722. A reporter is not endogenous COL5A1 output. What N counts (clones, plasmid preparations, transfections) is not stated in the abstract. Abstract-level only. |

Arithmetic on the reported means: C-form activity is about 76% of T-form (69.0/90.6). This is a reporter ratio, not a dose.

### B. In vivo mechanical measurements in living people (healthy volunteers unless stated)

| Study | n and population | Genotype contrast | Result | Limits |
| --- | --- | --- | --- | --- |
| [Kirk et al. 2016](https://pubmed.ncbi.nlm.nih.gov/27717059/) (S531) | 80 recreationally active males, 19–31 y | rs4919510, rs1536482, rs12722 | rs12722 CT and TT about 30% greater mean quadriceps muscle-tendon stiffness at 50% and 60% MVC ramps; no difference at low intensity; rs1536482 trend not significant | Abstract only. Three variants and several intensities; whether multiplicity was handled is unknown to me. One sex. Muscle-tendon complex, not tendon. rs4919510 is in MIR608 on chromosome 10, not COL5A1. |
| [Kubo et al. 2013](https://pubmed.ncbi.nlm.nih.gov/23961408/) (S539; full text PMC3728528, CC BY 2.0) | 100 Japanese males; TT=2, CT=22, CC=76 | TT+CT versus CC | Knee extensors: stiffness 78.2 (SD 18.5) versus 66.2 (SD 19.3) N/mm, p=0.013 (my ratio 1.18); maximal strain 6.51% versus 7.61%, p=0.008. Plantar flexors: no differences. | Authors say a larger cohort is needed. Four SNPs were genotyped (COL1A1 was monomorphic) and two tendons tested; the full text I read states no multiplicity correction. TT+CT n=24. |
| [Foster et al. 2014](https://pubmed.ncbi.nlm.nih.gov/24643429/) (S538) | 84 recreationally active Caucasian men and women, 18–39 y | rs12722 | **Null:** patellar tendon volume p=0.933, elastic modulus p=0.206, composite Z p=0.647 | Abstract only. The abstract calls C "the rare C allele"; dbSNP reports C as the more frequent allele in several European-ancestry samples (ALSPAC lists C=0.449 as the minor-allele entry, so T≈0.55 there). I cannot resolve this allele-labelling inconsistency without the full text. |
| [Miyamoto-Mikami et al. 2019](https://pubmed.ncbi.nlm.nih.gov/31791263/) (S540; PMC6889657, CC BY 4.0) | 363 healthy young adults (shear-wave elastography); 1,559 Japanese athletes (injury history) | rs12722 | **Null:** no effect on straight-leg-raise, sit-and-reach or hamstring passive stiffness; no genotype difference between muscle-injury and no-injury groups | Japanese ancestry, where T≈0.17–0.21 (dbSNP). Hamstring muscle, not tendon. |
| [Beckley et al. 2022](https://pubmed.ncbi.nlm.nih.gov/36553626/) (S541) | 106 healthy participants | rs12722 plus COL11A1, COL11A2 variants | Combinations including rs12722 CC associated with **decreased** knee hyperextension. | Abstract only. Gene–gene combinations, not rs12722 alone. CC is the lower-stability genotype in the reporter literature, so if hyperextension tracks laxity this points toward stiffer, not looser, tissue. Sign relative to Kirk and Kubo is unclear. |
| [Abrahams et al. 2014](https://pubmed.ncbi.nlm.nih.gov/24085259/) (S543) | 106 white ultramarathon runners | rs71746744 | AGGG/AGGG over-represented among the fastest and the least flexible (sit-and-reach P=0.020). | Abstract only. A flexibility test, not a mechanical measurement. |

Not used: [Lim et al. 2015](https://pubmed.ncbi.nlm.nih.gov/26244122/) (177 Korean and Japanese students) reports a genotype difference in straight-leg raise. The abstract does not state which genotype is more flexible, so it cannot inform direction. It is not registered.

### C. Injury-risk associations (case–control and meta-analysis)

| Study | Scope | Reported result | Weight given here |
| --- | --- | --- | --- |
| [Pabalan et al. 2018](https://pubmed.ncbi.nlm.nih.gov/30350114/), *Sports Med Open* 4:46 (S532; PMC6197339, CC BY 4.0, read in full) | 8 articles, 11 studies, Caucasians only; rs12722 (9 study entries; 1,234 cases / 1,667 controls) and rs13946 (5 entries; 546 / 934) | See next table. "var" is the C allele for rs12722 (their A2 allele refers to the variant C allele; CC is reported as protective). | Low. See heterogeneity and outlier treatment below. |
| [Lv et al. 2018](https://pubmed.ncbi.nlm.nih.gov/29632650/), *Oncotarget* (S534; PMC5880610, CC BY 3.0) | rs12722; 9 studies, 1,140 cases / 1,410 controls | Best-fitting model chosen from the data: recessive, TT versus TC+CC, OR 1.58 (1.33–1.89), I²=19%; tendon, ACL and tennis-elbow subgroups similar; Egger p=0.960 | Low. The genetic model was selected from the pooled data; the authors state the T-allele form "might increase mRNA stability and level". |
| [Guo et al. 2022](https://pubmed.ncbi.nlm.nih.gov/35241120/), *J Orthop Surg Res* (S535; PMC8895797, CC BY 4.0) | 21 cohorts; rs12722 2,164 cases / 5,079 controls | rs12722 T versus C OR 1.14 (1.03–1.28), TT+TC versus CC OR 1.28 (1.08–1.52); **significant heterogeneity** (random effects); the association "was not found in tendon injury or muscle injury", only ligament. rs13946 overall null; rs13946 TC versus CC in tendon subgroup OR 3.68 (1.94–6.98). | Low. Disagrees with Pabalan on rs13946 and on tendon versus ligament. |
| [Collins and September 2023](https://pubmed.ncbi.nlm.nih.gov/37243491/), *Scand J Med Sci Sports* (S533) | Review of polymorphisms in commercial injury tests | rs12722 among the three most common; "premature or even not viable" to use as injury-risk markers; many GWAS effect alleles rare in non-European populations | Sceptical counterweight, abstract only. |
| [Edmonds et al. 2026](https://pubmed.ncbi.nlm.nih.gov/42990781/) (S544) | Female-stratified ACL rupture candidate genes, 19 studies | rs12722 most frequently reported; positive estimates concern CC under a recessive model, arise from South African samples with documented participant reuse, and conflict with null prospective evidence; no female-stratified GWAS | Abstract only. Reinforces non-independence of the positive estimates. |

Pabalan's pooled estimates, from its Tables 2 and 3 (all ORs relate to the variant C allele, ORs below 1 mean protective):

| rs12722, all Caucasian studies | OR (95% CI) | p | I² | Comment |
| --- | --- | --- | --- | --- |
| Pre-outlier homozygous (CC versus TT) | 0.69 (0.54–0.89) | 0.003 | 21% | Significant and homogeneous before outlier removal |
| Pre-outlier recessive | 0.72 (0.52–0.99) | 0.04 | 48% | Marginal |
| Pre-outlier dominant | 0.90 (0.68–1.21) | 0.49 | 69% | Null, heterogeneous |
| Pre-outlier codominant | 0.87 (0.69–1.10) | 0.24 | 75% | Null, heterogeneous |
| Post-outlier dominant (7 studies) | 0.72 (0.61–0.86) | 0.0003 | 0% | Outliers removed after a Galbraith plot; they are the studies cited as refs 29 and 31 |
| Post-outlier codominant (8) | 0.78 (0.69–0.87) | 0.0001 | 0% | |
| Tendon subgroup, pre-outlier homozygous | 0.87 (0.59–1.27) | 0.46 | 47% | Tendon-only effect absent before outlier removal; the pooled signal is carried by ligament (ACL rupture), where homozygous OR 0.59 (0.43–0.82), p=0.001, I²=0% |
| rs13946, pre-outlier, all four models | 0.79–1.12, p 0.54–0.94 | all NS | 63–72% | Becomes OR 0.35–0.37 (p 0.009–0.01) with outlier treatment, from **three** studies, two of them from one article |

Issues with this meta-analysis beyond the outlier dependence: (i) outlier removal was data-driven and removes the two largest sources of heterogeneity; (ii) studies not in Hardy–Weinberg equilibrium were included in the main analysis, and the two studies that reported opposite A1 and A2 allele effects were merged; (iii) the stated power of 99% assumes d=0.20, an effect-size metric not suited to case–control odds ratios; (iv) the authors did not test publication bias because fewer than 10 studies were pooled; (v) they note linkage disequilibrium among the variants, so the signal could belong to any of rs12722, rs71746744 or rs16399; (vi) injury phenotypes mix Achilles tendinopathy, tennis elbow and ACL rupture; (vii) several included entries come from overlapping South African and Australian groups, and Edmonds 2026 documents participant reuse among the South African samples; Pabalan does not assess this overlap.

**Correction to the issue's scoping text.** The issue says pre-outlier rs12722 and rs13946 results were "non-significant and heterogeneous" and became significant "only after outlier treatment". That is accurate for rs13946 and for rs12722 dominant and codominant models, but not for the rs12722 homozygous model (significant, I²=21%) or the recessive model (p=0.04, I²=48%). The abstract's wording conflates them. This does not rescue the finding: those same two models lose significance or heterogeneity in the tendon-only subgroup (recessive I²=70%), and the other two meta-analyses reach different conclusions.

### D. Biobank, GWAS-scale and eQTL evidence

| Source | Result | Interpretation |
| --- | --- | --- |
| [Kim et al. 2021, Achilles tendon injury GWAS](https://pubmed.ncbi.nlm.nih.gov/33606446/) (S536; PMC8282631), Kaiser Permanente Research Bank plus UK Biobank, European ancestry, 12,354 cases / 483,080 controls (abstract) | Three genome-wide significant loci (near CDCP1/TMEM158, MPP7, SOX21/GPR180). Candidate-gene replication (their Table 4): **COL5A1 tested only as rs1134170, OR 1.00, p=0.89**; MIR608 rs4919510 OR 0.97, p=0.09; all 14 candidate genes p>0.05. | **Does not test rs12722 or rs13946 in its published tables.** The genome-wide scan covered imputed variants, so a COL5A1 locus effect of the size claimed would have been detectable. My back-of-envelope: for TT frequency 0.20, OR 1.58 (Lv) and these case numbers, the log-OR standard error is about 0.02, so z≈22. This ignores phenotype misclassification (electronic-record codes for Achilles injury, not chronic tendinopathy in athletes) and it concerns a different phenotype from the mechanical studies. It argues against effects of the claimed size on this phenotype in European-ancestry population cohorts. It does not test injury in athletes. |
| [Tashjian et al. 2021, rotator cuff GWAS](https://pubmed.ncbi.nlm.nih.gov/32663566/) (S537), UK Biobank 5,701 cases | Three loci (GLCCI1, THSD7A, ZNF804A); three TNC SNPs confirmed from 20 previously reported SNPs in 12 genes | No COL5A1 locus. Abstract-level: I do not know whether any COL5A1 SNP was among the 20. |
| GTEx V10 SuSiE fine-mapping, [`research/issue-191-gtex-v10-col5a1-susie.json`](issue-191-gtex-v10-col5a1-susie.json), archive S284 | COL5A1 has a credible set in 8 of 50 tissues (cortex, frontal cortex, hippocampus, nucleus accumbens, putamen, EBV lymphocytes, tibial nerve, testis). **None in cultured fibroblasts, sun-exposed or non-sun-exposed skin, skeletal muscle or arteries. No credible set in any tissue contains a 3′ UTR variant.** | An eQTL would be the direct readout of steady-state mRNA by genotype, which is what the stability hypothesis predicts. Absence from SuSiE summaries is weak evidence: effects below GTEx's power, a cultured-fibroblast or skin sample unlike tendon, and a nominal rs12722 association below the fine-mapping threshold would all be invisible here. The nominal single-tissue statistics could not be reached (GTEx API refused). No tendon tissue exists in GTEx. |

## Direction of effect

The reported chain, assembled from the sources above, runs as follows. The T allele of rs12722 marks the 3′ UTR form with higher luciferase activity (Laguette), that reporter is read as higher mRNA stability, T carriers show greater stiffness in two of four mechanical studies (Kirk +30%, Kubo +18% in one of two tendons; Foster and Miyamoto-Mikami find none), and TT genotype is associated with more soft-tissue injury (Lv, Guo) and CC with less (Pabalan), all three pointing the same way for rs12722 but differing on size, heterogeneity and tendon versus ligament.

How confident each link is:

| Link | Confidence | Why |
| --- | --- | --- |
| T-form of the 3′ UTR gives higher reporter activity | Low–moderate | One lab, one reporter, abstract-level, seven linked variants differ |
| Reporter activity reflects endogenous COL5A1 mRNA stability | Very low | Not measured. GTEx finds no 3′ UTR eQTL in COL5A1 credible sets |
| Higher COL5A1 output gives greater tissue stiffness | Low | 2 positive, 2 null, 1 contradictory; no mechanism data |
| T allele raises injury risk | Low | Meta-analyses agree on sign but not on size, heterogeneity, rs13946 or tendon versus ligament; UK Biobank-scale Achilles GWAS finds no COL5A1 locus |

**Is this "the opposite direction to every mouse study in #42"? Not as the issue frames it.** The issue says the human literature "runs in the opposite direction", which is correct in the sense of dose range: the common human variants are discussed as raising COL5A1 output, whereas the mouse studies in [`collagen-v-dose-function.md`](collagen-v-dose-function.md) reduce it. The sign of the dose-to-stiffness relationship is not opposite to the mouse results. Where the mouse studies find a mechanical effect of reduced Col5a1, it is mostly a decrease (Taylor 2026 day-5 knockdown, Carlson 2023 impaired healing and failure of stiffness to rise, Leiphart 2025 lower maximum load, Eekhoff 2025 developmental null modulus), which matches human variants with higher output being stiffer. DiStefano 2022 is the exception (heterozygous knockdown increased stiffness versus injured wild type), which is opposite. The human cEDS tendon measurement agrees with the majority: Nielsen et al. 2014 ([S407](https://doi.org/10.1096/fj.14-249656); abstract re-read 2026-12-21) report patellar tendon stiffness and Young's modulus about 50% lower in seven cEDS patients than in controls, with COL5A1 mutations in three of the four tested. Whether the cEDS and common-variant results lie on one continuum is untested, the measurements differ (tendon stiffness versus muscle-tendon complex), and this comparison is not used for any threshold.

**Higher stability tracking more injury risk is the opposite of what a "more collagen V is protective" reading predicts.** Nothing here explains it. The simplest reading is that stiffness and injury are not monotonically related, or that the injury associations are false positives or tag another variant. Either would undermine using the variant literature as a restoration dose-response.

**Confidence in the direction claim: low.** The sign chain is coherent only if every weak link holds, the mechanical evidence is split, and the largest independent datasets either do not test the variant or do not show the locus. Treat it as a hypothesis for qualified human genetics review. The review should challenge the direction claim, in particular the allele labelling (the C/T strand and the "rare C allele" in Foster) and the seven-variant haplotype structure.

## Replication position

- **Reporter:** one laboratory group (Laguette, Abrahams, Prince, Collins). No independent reporter replication was found. This is a search limit of NCBI-reachable records, not proof of absence.
- **In vivo mechanics:** two groups report an association, and two (Foster 2014, Miyamoto-Mikami 2019) report none. The largest sample (Miyamoto-Mikami, n=363) is null, but it measured hamstring muscle shear modulus rather than tendon, in Japanese participants with T≈0.2.
- **Injury risk:** three meta-analyses with partly overlapping primary studies. Participant reuse is documented (Edmonds 2026). All three are underpowered at the primary-study level (Pabalan says each component study lacked adequate power).
- **Population-scale:** the Achilles GWAS finds no COL5A1 locus; the rotator-cuff GWAS finds none; GTEx finds no 3′ UTR credible variant. The candidate-gene literature on exercise genomics has a poor replication record in general, and Collins and September 2023 apply this explicitly to rs12722.
- **Missing comparison (single most informative):** a genotype-stratified tendon or skin mechanical measurement in several hundred people alongside endogenous COL5A1 mRNA or protein from the same tissue, with rs12722, rs13946, rs3196378 and rs16399 genotyped together and haplotypes resolved. Failing that, rs12722 summary statistics for a musculoskeletal trait in a biobank GWAS (UK Biobank, FinnGen), which this session could not reach.

## Variant-to-UTR mapping, re-verified against sequence

Reproduce with the commands under "Reproduction". Inputs and outputs: [`issue-191-col5a1-utr-variant-map.json`](issue-191-col5a1-utr-variant-map.json).

- **Sequence.** NM_000093.5 (GenBank, 8,442 nt, CDS 386–5902) gives a 2,540 nt 3′ UTR, SHA-256 `aeaacd80fe7b7000a0b44f0fa3627a3632ca9f023004de30774de527ef927145`. This matches the UTR length in [`col5a1-mir29-transcript-map.md`](col5a1-mir29-transcript-map.md).
- **Seed sites re-derived from the RefSeq sequence** (TargetScan canonical definitions for miR-29a/b/c-3p): 6mer 553–558, 7mer-m8 1039–1045, 8mer 1079–1086, 8mer 1413–1420, 7mer-m8 1794–1800. Identical to #75.
- **Frame check.** UTR position 1 is chr9:134,842,304 (GRCh38, plus strand). For all 1,163 of those records the genomic offset equals dbSNP's own `NM_000093.5:c.*N` coordinate, and for all 1,000 SNVs the dbSNP reference base equals the base in the RefSeq UTR. The 1,219 returned uids collapse to 1,163 distinct parsed records (merged and allele-specific uids repeat the same rs). One record (rs886063685, UTR position about 867) could not be parsed; it is more than 150 nt from every site. The frame is correct to the base.
- **The three named variants** are confirmed at UTR positions 83 (rs13946, chr9:134,842,386), 267 (rs12722, chr9:134,842,570) and 733 (rs3196378, chr9:134,843,036). The reference bases are C at all three. rs11103544 is at 894 and rs71746744 (merged into rs10628678; GGGA duplication) at 870–873. **None of these is inside or adjacent to a mapped miR-29 site.** The closest approach is rs11103544 (894), 145 nt upstream of the 7mer-m8 at 1039–1045; rs3196378 (733) is 175 nt downstream of the 6mer at 553–558, rs12722 (267) is 286 nt upstream of it, and rs13946 (83) is 470 nt upstream.
- **rs1536482 is not in COL5A1 3′ UTR** (chr9:134,548,682, about 294 kb away) and rs4919510 is in MIR608 on chromosome 10, as the issue states. Both come from the dbSNP summaries.
- **rs16399.** dbSNP's ATCT repeat (reference allele two copies, g.134843389_134843396; alleles with one or three copies) spans UTR 1086–1093. Position 1086 is the terminal A of the 8mer TGGTGCTA at 1079–1086, and the repeat begins with that same A. The reference sequence reads `TGGTGCTA|TCT` at the site and `ATCTATCT` across the repeat. Simulating one, two and three copies of ATCT on the RefSeq UTR returns the 7mer-m8 at 1039–1045 and the 8mer at 1079–1086 in every allele, so **no allele disrupts the seed match**. What changes is the sequence immediately 3′ of the site (AU-rich repeat length), which is the type of context TargetScan's context score weighs. Whether miR-29 binding changes with repeat length is untested. rs16399 is common in every population dbSNP lists (allele entries of roughly 0.3–0.5), and Abrahams 2013 report it as independently associated with Achilles tendinopathy. This is a hypothesis-grade observation (grade D), not evidence of miR-29 involvement, and the repository's rule that a seed match alone does not establish function applies.
- **Rare variants inside sites.** dbSNP lists 13 further records inside a site: single-nucleotide changes at UTR 553, 1040, 1079, 1080, 1081, 1083, 1798 and 1800; deletions rs754634098 (1049–1093), rs1830157622 (1075–1089) and rs1564192416 (1079–1087); duplications rs1048885482 (1086–1090) and rs1830167907 (1410–1413). None has frequency data in the esummary, so none can be called common.

Conclusion on the issue's question: **no common single-nucleotide variant overlaps a mapped miR-29 site; one common repeat polymorphism (rs16399) overlaps the terminal nucleotide of the 1079–1086 8mer without removing it.** The tendon associations are therefore a different 3′ UTR mechanism from miR-29 and must not be cited as miR-29 evidence. The associations also do not bear on any site-blocker rationale.

## Evidence for the question the issue actually posed

Does a published human COL5A1 3′ UTR common-variant literature establish a direction, ideally a magnitude, linking COL5A1 transcript output to a measurable soft-tissue mechanical phenotype? **A direction is suggested but not established. A magnitude is not obtainable.** The only magnitudes (about 24% lower reporter activity for the C-form; 18–30% stiffness differences) come from different assay types in different tissues, with different units and populations. They are not commensurable with each other or with collagen V protein. The Pabalan odds ratios measure injury risk.

## Verdict for T01 threshold discussion (acceptance criterion 6)

A provisional human dose direction **may not** be carried into T01 threshold discussion. Even the sign is not established: the only human mRNA-stability measurement is a reporter on whole 3′ UTR forms rather than endogenous output, the in vivo stiffness results are split between two positives and two nulls, the injury meta-analyses agree on the rs12722 sign but differ on size, heterogeneity, rs13946 and tendon versus ligament, with one depending on post hoc outlier removal, and the largest independent datasets do not show the locus. Threshold setting stays blocked on #36 and #38. If a sentence is wanted in T01 text, it should say only that a common-variant literature exists, that it points weakly toward higher COL5A1 output being associated with stiffer tissue, and that it is unreplicated, allele-attribution is unresolved, and no dose-to-function anchor is established. No threshold, no percentage and no restoration target should be drawn from it.

## Limits

- Appraisal of nine papers is abstract-level (listed under Provenance). The two papers carrying the central direction claims (Laguette, Kirk) were not read in full.
- Allele labelling across studies (C/T versus the BstUI A1/A2 nomenclature and strand) was resolved from Pabalan's methods and Lv's discussion only. I did not verify it against each primary paper.
- Linkage disequilibrium between rs12722, rs13946, rs3196378, rs16399 and rs71746744 was not computed (no LD resource was reachable). The meta-analyses cite LD but do not resolve it.
- GTEx absence of a signal is weak evidence, as explained above. rs12722 was not tested individually in any dataset I could reach.
- Frequencies are from dbSNP's aggregated per-study entries.
- No independent reviewer has checked this report.

## Next actions

1. Independent critical review of this report. Brief the reviewer to challenge the direction claim, the allele labelling and the Pabalan reading, before anything is carried into #42's successor.
2. Qualified human genetics review before any statement that a common variant causally modulates COL5A1 output in humans.
3. If a route to the GWAS Catalog, UK Biobank or FinnGen summary statistics opens, look up rs12722, rs13946 and rs3196378 for tendinopathy, rupture and joint-hypermobility traits. That would close the biobank gap for the variant itself.
4. Resume if a genotype-stratified tendon or skin mechanical dataset with endogenous COL5A1 measurement appears, or if a biobank-scale COL5A1-locus association with a musculoskeletal trait is published.

## Reproduction

```sh
python3 -I scripts/analyze_issue191_utr_variants.py \
  --cache-dir data/issue-191-col5a1-utr-dosage-anchor \
  --output research/issue-191-col5a1-utr-variant-map.json
uv run --python 3.13 --with-requirements requirements-gtex-susie.txt \
  python scripts/extract_issue191_gtex_col5a1.py \
  --archive data/issue-191-col5a1-utr-dosage-anchor/gtex/GTEx_v10_SuSiE_eQTL.tar \
  --output research/issue-191-gtex-v10-col5a1-susie.json
python3 -m unittest tests.test_issue191_utr_variants
```

Raw responses and the GTEx archive stay under gitignored `data/`. The map JSON records SHA-256 of the GenBank record, the esearch response and the esummary response. The GTEx archive MD5 `fc34e5674b6b3026a432dc6b95693ba3` and SHA-256 `294891d94fa04556963fb67434ca33bf5f92a236d4f05ea208c3d9b4b13f211f` match S284.

## Registry rows

Sources S530–S545 (S407, S217 and S284 reused) and evidence E288–E300. The privately shared miR-CLIP workbook was not used for any part of this work.
