# Public RNA-seq availability for the 2026 Col5a1 bone study

**Issue:** [#107](https://github.com/lurifaxel/eds/issues/107)

**Date checked:** 2026-12-05

## Question and rationale

Does Machol et al. (2026), DOI [10.1093/jbmr/zjag110](https://doi.org/10.1093/jbmr/zjag110), provide public sample-level tibial RNA-seq data with enough metadata to support a reproducible reanalysis?

The abstract reports bulk tibial RNA-seq from 8-week-old male Col5a1 haploinsufficient mice and describes minimal gene-expression changes. A public dataset could permit a targeted audit of sample counts, direct Col5a1/Col5a2 measurements, and the reported transcriptome result. This access assessment does not assess bone phenotype equivalence or human fracture risk.

## Sources and bounded method

- Inspected the PubMed record and official Oxford Academic article landing page for the article title, DOI, public abstract, and supplementary-file listing [S294, S295]. The full article body and its data-availability statement were not available in the public page view; no paid or institutional access was used.
- Opened the publisher-hosted supplementary PDF. The accessible PDF contains one page titled “Supplemental data” and one table describing percent change in bone parameters between 8 weeks and 6 months, calculated from group means. It contains no RNA-seq reads, count matrix, sample-level expression table, or library metadata [S295]. The PDF was not retained or redistributed.
- Queried Europe PMC for PMID 42436635. Its record identifies DOI 10.1093/jbmr/zjag110, marks the paper as not open access and not in PMC, and reports no accession-number cross-reference [S296]. These metadata fields are an indexing result, not proof that no repository deposit exists.
- Queried NCBI GEO DataSets and SRA for the exact article identifier `zjag110`; both returned zero records [S297, S298]. Queried the ENA `read_study` endpoint for the exact article-title phrase; it returned an empty result [S299]. A bounded web search for the exact DOI/title plus GEO, SRA, ENA, and accession terms surfaced the article and secondary bibliographic pages but no data accession [S295].

The queries were limited to exact-title/identifier searches and the publisher-linked supplement. No exhaustive repository-wide search, full-text acquisition, author contact, or differential-expression analysis was performed.

## Findings

**Established from accessible records:** the abstract reports no detected differences in the listed bone measures across the stated ages/sexes and “minimal” expression changes in 8-week male tibiae. The one-page official supplement contains a group-level longitudinal bone-parameter table, not transcriptomic data. The searched GEO, SRA, and ENA records did not surface a matching study accession.

**Not established:** whether the inaccessible full-text data-availability statement names a repository not cross-linked by the searched metadata; the RNA-seq library count, biological replicate structure, sequencing design, normalization, sample map, or availability of raw reads and processed counts. The abstract and group-level supplement cannot establish equivalence or reproduce an RNA-seq analysis.

## Decision

Classify this as **public supporting files exist, but sample-level RNA-seq data and metadata sufficient for reanalysis were not located**. No reanalysis is justified from the accessible material. Close this bounded feasibility issue as a no-go; do not repeat the search absent a new accession, a publicly accessible full-text statement, or an author-provided public data link. The mouse bone result remains context-specific and does not establish human fracture risk or a treatment effect.

## Sources

See S294–S299 in the source registry. Access checked 2026-12-05. No data or article PDF was committed.
