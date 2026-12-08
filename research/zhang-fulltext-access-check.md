# Zhang et al. full-text access check

Bounded follow-up to [issue #71](https://github.com/lurifaxel/eds/issues/71), checked 2026-12-05. This is an access and provenance check, not a new appraisal of experimental results.

## Question and rationale

Is the 2018 Zhang et al. article on miR-29b regulation of mouse *Col5a1* available through a publisher or verified institutional repository in addition to its PubMed abstract and DOI-linked Figshare supplement? A lawful full text could clarify constructs, cell types, controls, biological replication, and whether the abstract overstates direct endogenous regulation.

## Search and sources

- The [PubMed record](https://pubmed.ncbi.nlm.nih.gov/28829698/) identifies DOI 10.1080/03008207.2017.1370465 and provides the abstract. It describes mouse osteoblast and fibroblast cell lines, reporter constructs, miRNA overexpression/knockdown and CRISPR/Cas9 perturbations, and endogenous RNA/protein measurements.
- The [publisher DOI landing page](https://www.tandfonline.com/doi/full/10.1080/03008207.2017.1370465) was not accessible from this runtime. No publisher PDF was retrieved.
- A targeted search of Oita University's repository domain did not surface the article. The search did surface a 2017 conference-program abstract with the same title and authors, but that is not the journal paper or a substitute for its methods and results.
- The DOI-linked [Figshare version 1 supplement](https://doi.org/10.6084/m9.figshare.5938771.v1) remains available under CC BY 4.0, as documented in [the deposit audit](doi-linked-deposit-audit.md). It contains figure legends, plotted reporter figures, and a primer table, not a full article or raw replicate values.
- The [OpenAlex work record](https://api.openalex.org/works/https://doi.org/10.1080/03008207.2017.1370465) labels the work closed access and reports no repository full-text location. OpenAlex is a discovery index with incomplete repository coverage; this result does not prove that no author manuscript exists.

## Result and interpretation

No verified publisher or institutional full text was located in this bounded check. The evidence remains the PubMed abstract and the limited supplementary files. The supplement clarifies that the described reporter work used mouse NIH/3T3 and MC3T3-E1 cells and reports n=3 without defining its biological unit; it does not resolve full methods, independent replication, effect sizes from raw data, or collagen V assembly and matrix function.

The article therefore remains unresolved under #71. Do not treat the repository-index result as a definitive absence or use it to infer a biological null. Reassess if a publisher/library view or a confirmed author/institutional manuscript becomes available. No purchase was made, and no article PDF was downloaded or retained.

## Inputs, provenance, and limits

Access outcomes were checked 2026-12-05. The OpenAlex API record is catalogued as S307; the PubMed article record is S19, and the Figshare item is S266. Search coverage was limited to the exact DOI/title, the publisher DOI page, the Oita University repository domain, and OpenAlex metadata. No authenticated library account or private institutional repository access was used.

No expression analysis or model work was performed. This access-only update does not alter any biological conclusion or priority. Qualified specialist review is not applicable to the access finding; the underlying mechanistic evidence remains limited by abstract/supplement-only access.

## Later full-text update, 2026-12-08

A local PDF supplied for this project was identified against the PubMed title, authors, journal, and DOI, then reviewed directly. It resolves the full-text gap for this targeted appraisal. The earlier bounded search remains an accurate record of what was publicly discoverable on 2026-12-05; it did not establish that no lawful copy existed.

The article details, model limitations, replication unit, and therapeutic interpretation are in the [three-paper reassessment](issue-71-three-paper-reassessment.md). The PDF remains in ignored local storage. Its SHA-256 is recorded there. No raw replicate values are supplied for reanalysis, and the article does not test human cEDS cells or functional collagen V.
