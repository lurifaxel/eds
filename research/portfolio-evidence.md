# Portfolio evidence: initial targeted review

Checked 2026-12-02. This targeted review is not systematic and needs independent critical review. Studies below are preclinical; none establishes a treatment for cEDS.

## T01: Functional collagen V restoration

**Experimental observation.** A heterozygous inactivating Col5a1 mouse model showed reduced type V collagen and altered fibril assembly. This supports studying dosage and fibrillogenesis, but it does not demonstrate that later restoration repairs established tissue. [Wenstrup et al., 2006](https://pubmed.ncbi.nlm.nih.gov/16492673/)

**Important counterexample.** In homozygous Col5a2-mutant mice, Col5a1 upregulation accompanied deposition of alpha1(V) homotrimers. The authors inferred that these homotrimers failed to restore normal heterotypic fibril formation in developing skin. This distinct model does not prove the same outcome in COL5A1 haploinsufficiency. It shows why COL5A1 RNA alone is an inadequate endpoint. [Chanut-Delalande et al., 2004](https://pmc.ncbi.nlm.nih.gov/articles/PMC480903/)

**Contextual counterevidence.** In a separate constitutive Col5a2-null model, embryos formed detectable fibrils, unlike Col5a1-null embryos. The authors proposed partial compensation by α1(V) homotrimers. This was an inference from different knockout models, not a direct rescue experiment. Both homozygous models were embryonic lethal. Park et al. dispute the earlier interpretation of the pN allele as functionally null. They propose that stable mutant α2(V) chains form aberrant heterotrimers. This competing explanation remains unresolved. [Park et al., 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4483463/)

**Testable hypothesis.** Increasing output from the intact COL5A1 allele could improve assembled, secreted collagen V and matrix function. Alternatively, chain availability, post-translational processing, secretion or pre-existing matrix could limit benefit. Assays should measure both chains, trimer assembly, deposition, fibril ultrastructure and mechanics.

## T02: Computational drug repurposing

**Experimental and computational observation.** The original L1000 study reported expected connections for 909 of 1,143 matched external perturbation queries. This benchmark was not a cEDS treatment validation. The authors noted that restricting analysis to landmark genes lost some connections. [Subramanian et al., 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5990023/)

**Critical limitation.** COL5A1 and COL5A2 are labeled best inferred in the LINCS 2020 gene metadata. They are not direct landmark measurements in that release. [LINCS 2020 gene metadata](https://s3.amazonaws.com/macchiato.clue.io/builds/LINCS2020/geneinfo_beta.txt)

**Competing explanation.** A negative connectivity score can reflect cell context, toxicity, generic stress, or unrelated expression differences. It does not show matrix rescue. Human cEDS fibroblast arrays include four cases with mixed mechanisms; donor-specific sensitivity and independent validation are prerequisites. See [the initial assessment](initial-assessment.md).

## T03: Downstream biological compensation

**Human cell observation.** Adding purified collagen V to cEDS fibroblast cultures was reported to restore a control-like fibronectin matrix and alter integrin-associated signaling. This study tested extracellular supplementation, not increased endogenous functional collagen or clinical benefit. Variant-specific generalization and independent replication require assessment. [Zoppi et al., 2012](https://pubmed.ncbi.nlm.nih.gov/22705941/)

**Mouse observation.** In an inducible fibroblast Col5a1 conditional knockout wound model, the authors reported improved wound closure after cilengitide or wild-type fibroblast transfer. This is acute conditional loss in mice, not lifelong human COL5A1 haploinsufficiency. Wound outcomes do not establish whole-body disease modification or patient safety. [Kelly-Scumpia et al., 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11389543/)

**Context matters.** One haploinsufficient mouse study reported increased TGF-beta signaling markers in unwounded skin. Another reported reduced mechanical activation of latent TGF-beta by corneal myofibroblasts. These measures differ in tissue, state and assay, so they do not prove a direct contradiction. Together, they caution against assuming one intervention direction across tissues. [Machol et al., 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9029232/); [Sun et al., 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC10996040/)

**Testable hypothesis.** Some downstream matrix or wound deficits may improve without genetic repair. An alternative is that expression or closure changes reflect altered cell composition, transient inflammation or fibrosis rather than durable functional improvement.

## T04: Genetic and RNA medicine

**Adjacent experimental evidence.** Allele-specific siRNA reduced mutant COL3A1 expression and improved matrix appearance in cultured fibroblasts from one patient with vascular EDS. Fibroblasts with another variant showed no change in extracellular matrix appearance with the same siRNA. This concerns a different gene, disease subtype and dominant-negative mechanism. It is not evidence that silencing helps COL5A1 haploinsufficiency. [Müller et al., 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3290443/)

**Untested cEDS hypothesis.** Variant-appropriate correction, splice modulation or activation of the intact allele may restore functional output. The intervention must be matched to the variant; silencing an already deficient allele cannot be assumed beneficial. Delivery, specificity, durable expression and long-term tissue safety remain unresolved.

## T05: Epigenetic rejuvenation and regenerative medicine

**Adjacent experimental evidence.** Transient reprogramming of middle-aged human dermal fibroblasts altered age-associated molecular markers and collagen I and IV measurements. Cells transiently lost identity during reprogramming. This study did not test COL5A1-haploinsufficient cEDS cells or establish correction of the causal allele. [Gill et al., 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9023058/)

**Competing explanation and limitations.** A younger-looking molecular clock or increased total collagen may not improve collagen V assembly or tissue mechanics. Cell identity, uncontrolled growth, delivery, durability and off-target effects are significant unanswered questions. Mouse wild-type fibroblast transfer is a distinct regenerative approach and does not establish that reprogramming is beneficial.

## Next evidence gates

1. Independently review these interpretations and inspect variant-specific source details before assigning conclusions high confidence.
2. Define quantitative protein and matrix endpoints with appropriate donors, controls and blinded assessment.
3. Reconcile sample metadata before computing any disease signature. Evaluate direct-measurement alternatives to L1000.
4. Seek evidence that candidate mechanisms improve relevant tissue function, not only RNA, cell markers or model-specific proxies.

## GSE149917 targeted IL-33 siRNA array analysis

**Descriptive computational observation.** The GEO-processed human dermal fibroblast arrays directly measure COL5A1 and COL5A2. Their siRNA-minus-scrambled mean differences are near zero under IFN-γ alone and positive under IFN-γ plus TGF-β. The 3-array groups have substantial variability, pooled donors, and mixed marker directions. Values are on the GEO-reported quantile-normalized scale. This is not an independent replication of the primary paper's qPCR or intracellular protein assays. Neither assembled collagen V nor matrix function was measured. No treatment ranking follows. See the [reproducible assessment](gse149917-assessment.md) and [results](gse149917-results.json). The CXCL8 feature is labeled `IL8` on GPL10904; this synonym mapping is documented and verified against NCBI Gene 3576. Independent review reproduced all 11 differences and found no material error; replicate pairing remains unclear.


## GSE167339 FAK inhibition in strained human fibroblasts

**Descriptive computational observation.** Two donors show lower COL5A1/COL5A2 and collagen I/III normalized RNA after strain plus FAK inhibitor versus strain plus matched DMSO. EGR1, MFGE8 and MMP1/3/10 increase. Donor 2's library-specific checks preserve these directions. The study is non-cEDS and RNA-only; the article also reports reduced collagen-gel remodeling/contraction under FAK inhibition. These results do not establish matrix benefit or cEDS treatment potential. Donor 3 hash conditions remain unresolved. See the [provisional analysis](issue-145-gse167339-faki-matrix-turnover.md).
