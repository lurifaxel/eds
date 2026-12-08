# Bouma et al. full-text access and license check

Bounded follow-up to [issue #71](https://github.com/lurifaxel/eds/issues/71), checked 2026-12-05. It separates rights metadata from whether this runtime can retrieve the full text. It does not reassess the biology.

## Sources checked

- [Crossref's DOI metadata](https://api.crossref.org/works/10.1074/jbc.M011742200) reports a Creative Commons Attribution 4.0 URL for the version of record, beginning 2020-10-05. It separately lists an Elsevier text-mining license. This is publisher-deposited metadata, not direct access to the article.
- [Europe PMC's record](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A11278977&format=json) reports `isOpenAccess=N`, and that the item is not in Europe PMC or PMC and has no PDF in its service.
- [OpenAlex's record](https://api.openalex.org/works/https://doi.org/10.1074/jbc.M011742200) labels the DOI landing-page location hybrid OA/CC-BY but provides no PDF URL and reports no repository full text. This discovery metadata does not establish a retrievable copy.
- The direct [JBC full-text](https://www.jbc.org/article/S0021-9258(19)34461-8/fulltext), [JBC PDF](https://www.jbc.org/article/S0021-9258(19)34461-8/pdf), and ScienceDirect PDF endpoints returned HTTP 403 from this runtime. The indexed ScienceDirect page remains available to search with publisher text snippets.
- Elsevier's [Article Retrieval API documentation](https://dev.elsevier.com/documentation/ArticleRetrievalAPI.wadl) requires an API key with verified ScienceDirect/API entitlement or approved-integration entitlement for full-text retrieval, subject to the caller's content rights and format permissions. No such key or entitlement is available in this runtime.

## Interpretation and next step

The Crossref record strengthens the evidence that the version of record carries a CC BY 4.0 license; the exact URI is `http://creativecommons.org/licenses/by/4.0/`. It does not mean that a direct download succeeds here. Europe PMC's indexing fields and OpenAlex's OA classification differ, so those services are retained as discovery metadata rather than treated as the licensing authority. Direct publisher retrieval remains blocked in this runtime.

The existing appraisal continues to rely on text passages indexed from the publisher and does not claim direct inspection of the full PDF. No PDF was downloaded or retained, no article text or figures were redistributed, and no library entitlement was used. This access check does not change any biological interpretation. If project-owner library access is available, retrieve and review the published version there; no purchase or external request was made.

## Later full-text update, 2026-12-08

A local PDF supplied for this project was identified against the PubMed title, authors, journal, and DOI, then reviewed directly. The prior assessment's direct-retrieval limitation no longer applies to the present appraisal. Its full-text details and SHA-256 are in the [three-paper reassessment](issue-71-three-paper-reassessment.md).

Crossref's CC BY 4.0 metadata remains distinct from direct publisher retrieval and Europe PMC indexing. The article PDF remains local and was not committed. The new review verified the earlier RNA, protein, and fibril findings without claiming restoration or functional rescue.

Sources S312–S315 record the metadata and API documentation. The full-text content assessment and its limitations remain in [the Bouma appraisal](bouma-fulltext-appraisal.md).
