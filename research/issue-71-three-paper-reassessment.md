# Issue #71: three-paper full-text reassessment

Assessed 2026-12-08 from three locally supplied PDF files. The files remain in ignored `data/local-papers/issue-71/` and are not committed. Bibliographic identity was checked against PubMed records and DOI metadata. This is a targeted appraisal, not a systematic review.

## Decision

The Zhang full text strengthens mechanistic support for miR-29b regulation of mouse `Col5a1`. It does not show human cEDS rescue, COL5A2 regulation, or functional collagen V production. Retain miR-29b inhibition as an untested restoration hypothesis, not a candidate treatment.

The Bouma full text directly documents a familial COL5A1 splice-null mechanism and its RNA, secretion, and fibril observations. It strengthens the biological rationale for separating allele-specific RNA, secreted collagen, and tissue structure. It contains no treatment experiment.

The Viglio full text supports a limited observation: exogenous collagen V improved qualitative scratch closure in three pediatric cEDS fibroblast strains. It does not establish migration-specific rescue, durable matrix repair, tissue function, or clinical benefit. It remains one small human-cell evidence cluster.

These papers do not change track scores, intervention ranking, or the blockers in issues #36 and #38. Issue #71 is only partially resolved because the Zoppi full text remains unavailable under verified, permitted access.

## Sources and local provenance

| Paper | Verified publication record | Local input SHA-256 | Access and reuse note |
|---|---|---|---|
| Zhang et al. 2018, DOI [10.1080/03008207.2017.1370465](https://pubmed.ncbi.nlm.nih.gov/28829698/) | PubMed confirms title, authors, journal, DOI, and abstract. | `331c47a772f1e8621366ad0f386391a6019085a787183b60f1a4f31dcb52dcc7` | Full text was supplied locally. The article bears Taylor & Francis copyright; no open reuse license was verified. Keep the PDF local. Its separate Figshare supplement is CC BY 4.0. |
| Bouma et al. 2001, DOI [10.1074/jbc.M011742200](https://pubmed.ncbi.nlm.nih.gov/11278977/) | PubMed confirms title, authors, DOI, and the reported abstract results. | `d9539bbeebe77608a64c5fbe2d6aea110694e60d1c7dd84a05c2cb2f09b8a0b3` | Full text was supplied locally. PubMed labels the article free. Crossref records CC BY 4.0 for the version of record; the PDF remains local. |
| Viglio et al. 2008, DOI [10.1038/jid.2008.33](https://pubmed.ncbi.nlm.nih.gov/18305566/) | PubMed confirms title, authors, journal, DOI, and publication date. | `2842147adab8b41d6a5d7535305236206ee6ec49ed6521243f0f00c73cd13247` | The publisher-hosted article is available as a free article. No article-specific reuse license was verified. Keep the PDF local. |

Checksums identify the local files, not biological evidence or permission to redistribute them. The PubMed records establish bibliographic identity, not all full-text details. Full-text observations below were read from the local PDFs.

## Zhang et al.: miR-29b and mouse `Col5a1`

The authors studied mouse MC3T3-E1 osteoblastic cells and NIH/3T3 fibroblast cells. They tested mouse `Col5a1` promoter and 3′UTR reporter constructs, predicted miRNA sites, endogenous RNA, and cell-lysate protein. They did not use human cells or cEDS samples.

The reporter work found lower activity with the `Col5a1` 3′UTR. Mutating predicted miR-29 sites increased reporter activity. The authors mutated predicted sites as a combined set. miR-29b overexpression reduced endogenous `Col5a1` RNA and whole-cell protein in both lines. siRNA knockdown increased both measures in both lines. Knockdown did not affect the triple-mutant reporter. These results support sequence-dependent regulation in the transfected reporter context. They also show a consistent expression response in these cell lines.

The CRISPR experiment targeted mouse `Mir29b2`, not the `Col5a1` target sites. Six clones were screened; the reported clone had indels in both `Mir29b2` alleles. That clone showed higher endogenous `Col5a1` RNA and higher wild-type reporter activity. The paper did not report collagen V protein after CRISPR deletion.

The authors report means and standard deviations from at least three independent experiments, with individual samples run in triplicate. Figure 4 reports n=3–4. This describes repeat experiments, not independent human donors. The paper provides no raw replicate values for reanalysis. It does not test COL5A2, chain stoichiometry, secreted collagen, native trimer assembly, matrix deposition, fibrils, or function.

The measured protein was in whole-cell lysate. It cannot establish secretion or functional collagen V production. The treatment duration was 48 hours. No long-term response, target selectivity against other matrix genes, or adverse fibrosis outcome was assessed. The authors themselves describe miR-29b as a regulator of broader extracellular-matrix biology.

The paper supports a specific, falsifiable preclinical hypothesis: reducing miR-29b activity may raise `COL5A1` output in some contexts. It does not establish that inhibiting miR-29b will selectively increase the intact allele in COL5A1-haploinsufficient human fibroblasts. It also does not establish adequate α2(V), secretion, assembly, matrix incorporation, or functional benefit. The results are grade C for the cEDS therapeutic question under the repository protocol.

The prior supplement audit stated that the article did not define whether n represented independent experiments or technical replicates. The full text resolves this: it reports independent experiments and triplicate measurements. Donor-level biological replication remains absent. This correction is incorporated here and in the supplement audit.

## Bouma et al.: familial COL5A1 splice-null mechanism

The paper uses the historical EDS II label. A heterozygous exon 14 splice-acceptor substitution, A−2→G, segregated with four affected relatives and was absent in an unaffected relative. It activated a cryptic acceptor 100 nucleotides into intron 13. The inserted sequence caused a frameshift and premature stop in exon 17. Cycloheximide treatment increased mutant transcript relative to normal transcript, consistent with nonsense-mediated decay.

RNase protection in untreated proband fibroblasts estimated mutant transcript at about 8% of the normal transcript. This is an allele-specific ratio in one informative family, not a cohort-wide estimate. Proband fibroblasts secreted about 65% of control type V collagen relative to type I collagen. Protein comparisons centered on one affected and one control fibroblast line. This relative medium measurement is not a therapeutic threshold.

Selective salt precipitation supported the usual α1(V)₂α2(V) chain composition in secreted material despite reduced α1(V). It did not establish intact native trimer activity or matrix function. One affected son's dermal biopsy was compared with one age-, sex-, and race-matched control. The authors measured 500 fibrils per biopsy. Median diameters were similar, while the affected sample had more small and large fibrils and occasional irregular profiles. Those fibrils are nested observations, not independent people.

The paper therefore distinguishes three observations: mutant allele decay, reduced relative secreted collagen V, and altered fibril-size distribution. It does not show restoration, matrix mechanical properties, wound repair, or a treatment effect. It concerns a specific COL5A1 null allele and must not be generalized to dominant-negative COL5A1 variants or COL5A2-related cEDS.

The article's abstract and figure caption describe transmission electron microscopy. Its results prose calls the method scanning electron microscopy, while the methods describe transmission electron microscopy. Retain this internal modality inconsistency rather than resolving it by assumption.

## Viglio et al.: exogenous collagen V and scratch closure

The article studied three pediatric skin fibroblast strains with a classical EDS phenotype and a reduced COL5A1 allele-specific transcript signal. Two strains had frameshift variants. Sequencing did not identify a plausible causal coding or additional-region variant in the third strain. The paper described all three as COL5A1 haploinsufficient; that classification is more certain for the two frameshift cases than for the unresolved third case.

In a scraped-monolayer assay, cells were maintained with 5 μg/mL purified type V collagen before and for 48 hours after wounding. The authors report that treated EDS cultures covered the scraped area comparably to control cultures. The treatment images are qualitative. They provide no collagen V treatment effect estimate, replicate count, uncertainty interval, or proliferation control. The treated wound edge was sharper immediately after scraping, which is consistent with altered adhesion as well as later closure.

The separate IGFBP-1 experiment used 40 nM IGFBP-1. It tested a different intervention and included transwell measurements. Those controls and replicate statements cannot be assigned to the collagen V supplementation comparison. The article's reported restoration of fibronectin and integrin organization supplies a proposed context, but does not show that those changes caused the scratch result.

This is direct human cEDS-cell evidence for an in-vitro response to added collagen V, but it does not demonstrate endogenous collagen V restoration. Scratch closure can reflect adhesion, migration, proliferation, and cell survival. The experiment does not establish deposited fibril architecture, matrix mechanics, durability, wound strength, or patient benefit. The grade remains B for a limited cell observation, not clinical efficacy.

The earlier same-author short report cites the primary study. Donor overlap and culture independence are undocumented. Count it as the same evidence cluster, not replication. This full-text review confirms the existing appraisal and does not change its conclusion.

## Cross-paper implications and next discriminating evidence

The Zhang and Bouma papers together make allele-specific measurement especially important. A candidate may raise total COL5A1 RNA without increasing productive output from the intact allele. A splice-null allele may undergo nonsense-mediated decay, but variant mechanisms differ. Variant-specific transcript and protein behavior must be established before extrapolating.

For a restoration hypothesis, measure target engagement and allele-specific transcript. Then measure both collagen V chains, assembled secreted collagen, and deposited matrix. Finally, assess a prespecified functional endpoint. Whole-cell α1(V) signal or total RNA alone cannot establish that progression. Broad collagen and fibrotic markers are necessary counter-outcomes for miR-29 perturbation.

For supplementation, distinguish added collagen from endogenous protein. Use matched protein and vehicle controls, measure viability and proliferation, and quantify migration separately from scratch closure. Add matrix-organization and mechanical endpoints only with qualified assays and independent donor-level replication. These are preparation criteria for existing blocked issues #36 and #38, not authorization to experiment.

The highest-value next evidence is a donor-resolved study in genotype-confirmed COL5A1-haploinsufficient dermal fibroblasts. It should measure allele-specific RNA and assembled secreted collagen V. Existing issue #36 records that suitable cells, assays, resources, and expert review are unavailable. The new articles do not satisfy those dependencies.

## Queue and review disposition

The three local papers have now been directly inspected. The prior assessment of Viglio is confirmed. The Zhang full-text access gap and Bouma direct-inspection gap are resolved for this local appraisal. The remaining paper-level access gap in #71 is Zoppi et al.; the repository's existing access check says its institutional copy is restricted. No outreach or purchase was made.

No new candidate, experiment, or binding-site issue is warranted. Zhang does not provide position-resolved human fibroblast binding data. The reported mouse reporter mutations do not supply authorized human CLIP coordinates. Keep #36 and #38 blocked. Keep #70 blocked because the CLIP target list and permissions remain unresolved.

An independent AI reviewer checked the three local PDFs, PubMed records, genotype and model descriptions, endpoint separation, replication units, microscopy inconsistency, and recorded hashes. The reviewer found no material scientific error or overstatement. It did not independently verify Crossref license metadata. Crossref's DOI API was checked separately on 2026-12-08 and returned a CC BY 4.0 license URL for the version of record. This review is not qualified human specialist review.

## Reproducibility and limits

The local PDFs are ignored and were not staged. Their SHA-256 values are recorded above. No numeric values were digitized from figures. No raw-data reanalysis, external contact, experiment, purchase, or upload occurred.

Public source links were checked against [PubMed for Zhang](https://pubmed.ncbi.nlm.nih.gov/28829698/), [PubMed for Bouma](https://pubmed.ncbi.nlm.nih.gov/11278977/), and [PubMed for Viglio](https://pubmed.ncbi.nlm.nih.gov/18305566/). Article-specific experimental details were checked in the local full texts. This literature review does not certify local file provenance beyond matching their bibliographic metadata and recorded hashes.
