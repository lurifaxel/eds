# Search for independent human cEDS expression data

Issue [#3](https://github.com/lurifaxel/eds/issues/3). Search date: 2026-12-02. This is a bounded metadata search, not a systematic review.

## Decision

Do not treat GSE117680 alone as a disease-specific signature. Its case status is perfectly confounded with scan date. See [the sample audit](geo-sample-curation.md).

The searches below did not identify a second, genotype-verified human cEDS expression series. They do not prove that none exists. Search terminology, database indexing, controlled-access resources, and unpublished data can hide relevant studies.

## Reproducible search

NCBI E-utilities `esearch` used database `gds`, JSON output, and `retmax=100`. A repeated search returned the following counts on 2026-12-02. The earlier responses were not preserved. The repeated responses and accession summaries are [archived with timestamps and checksums](geo-search-2026-12-02/manifest.json):

| Query | Series count | Result |
| --- | ---: | --- |
| `"classical Ehlers Danlos" AND Homo sapiens[Organism] AND gse[Entry Type]` | 1 | GSE117680 |
| `"Ehlers-Danlos" AND Homo sapiens[Organism] AND gse[Entry Type]` | 19 | See identifiers below. |
| `"COL5A1" AND Homo sapiens[Organism] AND gse[Entry Type]` | 7 | GSE117680 was not returned. |
| `"classical" AND "Ehlers" AND Homo sapiens[Organism] AND gse[Entry Type]` | 8 | Includes unrelated Hodgkin lymphoma records. |

Reproduce the exact disease query using [NCBI ESearch](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gds&term=%22classical+Ehlers+Danlos%22+AND+Homo+sapiens%5BOrganism%5D+AND+gse%5BEntry+Type%5D&retmode=json&retmax=100). Counts and indexing can change. Replace the `term` parameter to repeat the other queries.

The broad EDS query returned GSE341764, GSE241724, GSE277910, GSE270410, GSE270199, GSE239914, GSE239908, GSE218012, GSE190786, and GSE181180. It also returned GSE137108, GSE137107, GSE117680, GSE102042, GSE77758, GSE77756, GSE77753, GSE58312, and GSE5180.

The COL5A1 query returned GSE297061, GSE307802, GSE317056, GSE216843, GSE149917, GSE58312, and GSE57767.

The separate-word query also returned GSE190786, GSE117680, GSE28079, GSE21254, GSE21253, GSE21252, GSE21251, and GSE8388. Its lymphoma records demonstrate that broad keyword matches need manual screening.

Titles and summaries were screened. This was not a complete sample-by-sample genotype audit of every result. In particular:

- [GSE270199](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE270199) and [GSE270410](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE270410) have generic EDS titles. Their summaries concern COL3A1-associated disease, not independent COL5A1 cEDS replication.
- [GSE218012](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE218012) concerns hypermobile EDS and hypermobility spectrum disorders. It cannot be substituted for genetically defined cEDS.
- [GSE102042](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE102042) concerns vascular EDS. Its controls are shared with GSE117680 and cannot serve as independent controls for that cohort.
- [GSE181180](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE181180) contains pluripotent cells. It is not a validated independent dermal fibroblast cEDS cohort.

## Consequences for analysis

A fully adjusted disease-versus-scan-date contrast is not identifiable in GSE117680. Cross-disease or cross-tissue datasets can generate hypotheses but cannot repair that design limitation. Reusing shared controls does not create independent replication.

Next, seek contemporaneously processed genotype-defined cEDS fibroblasts and controls, with donor, passage, culture, and batch metadata. Assess orthogonal protein and functional evidence independently. Any future signature analysis needs prespecified contrasts, quality control, uncertainty, and independent validation.

## Review

An independent automated reviewer identified missing search-response provenance. The search was repeated and the new responses were archived. Review of the revised version remains pending. No new differential expression, connectivity analysis, or drug ranking was performed.
