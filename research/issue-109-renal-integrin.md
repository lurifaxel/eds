# Renal Col5a1 injury and cilengitide evidence

**Issue:** [#109](https://github.com/lurifaxel/eds/issues/109)  
**Date checked:** 2026-12-05  
**Primary study:** Su et al., *Science Translational Medicine* (2025), [doi:10.1126/scitranslmed.ads7714](https://doi.org/10.1126/scitranslmed.ads7714), [PubMed record](https://pubmed.ncbi.nlm.nih.gov/40203084/), [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC13281825/).

## Question and scope

Does this study independently replicate and materially broaden the Col5a1–integrin/cilengitide evidence reviewed in #40, and do its public transcriptomic records add cEDS-relevant validation? This assessment compares the primary kidney study with the 2024 skin-wound paper, checks the official GEO designs, and does not reanalyze expression data. It makes no drug recommendation or patient-level inference.

## Models and observations

**Mouse genotype and injury:** Su et al. used inducible `Col1a2CreERT;Col5a1fl/fl` mice, deleting both floxed Col5a1 alleles in collagen-I-expressing fibroblasts in adult animals. Tamoxifen-induced deletion began with adenine-diet injury. Compared with Cre-negative floxed controls, the conditional knockout mice had worse serum BUN and creatinine and greater kidney fibrosis at 28 days; the paper reports mean fibrotic area of 17.1% versus 9.5%. Collagen fibrils in fibrotic lesions were misaligned and larger in diameter. A separate unilateral ureteral obstruction (UUO) model showed greater fibrosis after conditional Col5a1 loss, but the reported cilengitide rescue experiment was conducted in the adenine model. [S303]

This is an adult fibroblast-specific conditional loss model, not lifelong heterozygous COL5A1 haploinsufficiency. It differs from the primary cEDS genotype and does not establish a renal phenotype in people with cEDS.

**Cilengitide intervention:** In the adenine model, cilengitide was given systemically at 20 mg/kg intraperitoneally every other day over the four-week injury period. In the conditional-knockout group, the paper reports improved BUN and creatinine and lower fibrosis; treated knockout measurements were not statistically different from vehicle-treated Cre-negative controls. This is a functional benefit in that mouse context. Because dosing covered the injury period, the experiment does not show reversal after a measured deficit was established. Cilengitide inhibits both αvβ3 and αvβ5; the pharmacologic outcome does not isolate αvβ3 as the causal receptor. The paper reports no fibroblast-specific survival or apoptosis endpoint under treatment. [S303]

**Genetically variable mouse strains:** The authors screened 16 strains by adenine-associated PBMC Col5a1 induction, classifying ratios above 2 as “responders” and below 2 as “non-responders.” Five strains per class were used in the cilengitide follow-up, with 7–8 mice per strain. The paper reports improved renal function and fibrosis in the pooled non-responder group, but not in the responder group. This is exploratory mouse stratification, not a validated human biomarker. Because the response class is assigned at strain level, pooling 30–36 mice across five strains and reporting Student’s *t*-tests leaves the handling of strain-level clustering and genetic background unclear. No cEDS patients were studied.

**Human observational associations:** The authors report associations between serum COL5A1 protein and kidney traits in a UK Biobank analysis, and higher renal COL5A1 mRNA in datasets of CKD with different causes. These are associations in general kidney-disease populations, not a cEDS cohort, and they do not establish that COL5A1 changes cause CKD or predict response to integrin inhibition. [S303]

## Public transcriptomic records

- [GSE290663](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE290663) is the same study’s 34-sample mouse kidney bulk RNA-seq series. Its accession record includes adenine injury time points, conditional-knockout and control groups, and a small conditional-knockout-plus-cilengitide group. GEO describes per-sample Salmon `quant.sf` files and links raw sequencing data. The samples are not independent validation or cEDS data. [S304]
- [GSE290664](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE290664) is the same study’s 11-sample kidney single-cell RNA-seq series: four adenine-injured conditional-knockout samples, four knockout-plus-cilengitide samples, and three controls. GEO provides filtered feature-barcode matrices and links raw sequencing data. The design is small, murine, and not a cEDS validation set. [S305]

The article and GEO records already provide the functional outcomes and the experiment’s molecular context. Reanalysis of these same-study records would not create independent replication, resolve αvβ3 versus αvβ5 specificity, or address transfer from adult fibroblast deletion to cEDS haploinsufficiency. No new expression contrast was fit.

## Relationship to the earlier skin study

Kelly-Scumpia et al. (2024) used an inducible Col1a2-lineage fibroblast-specific biallelic Col5a1 deletion in skin and reported improved wound closure after cilengitide, given daily starting 24 hours before wounding. Su et al. add kidney interstitial injury and renal-function outcomes, but the papers share authors Shen Li and Arjun Deb and use the same general conditional-loss strategy. This is a related-group, cross-organ extension, not independent replication. The 2024 study did not assess fibroblast-specific survival or distinguish αvβ3 from αvβ5 either. [S5, S306]

Together, the studies strengthen a **context-specific preclinical tissue-injury hypothesis** that integrin blockade can alter outcomes in conditional fibroblast Col5a1-loss models. They do not establish a generally beneficial mechanism in human cEDS. The anoikis findings in matrix-defective human EDS fibroblasts remain a distinct survival concern; these studies can coexist because genotype, tissue, target engagement, treatment timing, cell populations, and outcomes differ. Cilengitide’s dual αvβ3/αvβ5 pharmacology and absence of survival measurements remain material limitations.

## Decision

Update #40 and D011 to include renal injury as a second, same-group conditional-loss context. Retain the mechanism as a context-specific preclinical tissue-repair hypothesis, not a cEDS treatment candidate or a collagen V restoration strategy. Do not rank cilengitide or infer renal disease risk in cEDS. The result increases confidence that Col5a1-deficient fibroblast injury responses can vary across tissues, but does not reduce the need for receptor-specific experiments or qualified genotype-confirmed human cEDS models.

## Independent review

An independent AI critical review confirmed the conditional biallelic model, treatment timing, dual-receptor pharmacology, same-group relationship, and GEO sample designs. It emphasized that the UUO experiment supports the knockout-associated fibrosis phenotype, while the reported cilengitide rescue is in the adenine model. No material correction was needed. This is not qualified human specialist review.

## Sources and limitations

See S303–S306 and E162 in the registries. The GEO designs were checked from official accession records; data were not downloaded. This is a bounded primary-source assessment, not a systematic review. The murine studies do not establish treatment safety, efficacy, or indications in people with cEDS or CKD.
