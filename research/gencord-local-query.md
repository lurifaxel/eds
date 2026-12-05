# GENCORD local regional query

Issue [#74](https://github.com/lurifaxel/eds/issues/74). Started 2026-12-05. Bounded follow-up to the failed remote indexed queries described in [cis-regulatory variation](cis-regulatory-variation.md); no biological null is inferred from access failure.

## Question and rationale

Can a local copy of the public eQTL Catalogue GENCORD fibroblast gene-expression summary-statistics file enable reproducible regional inspection at the preregistered COL5A1 and COL5A2 loci?

## Prespecified scope

- Dataset: eQTL Catalogue release 7, QTS000012/QTD000100, GENCORD primary fibroblasts, gene-level expression (`ge`), 186 catalogue samples.
- Query only the existing GRCh38 one-megabase TSS-centered windows: chr9:133,641,803–135,641,803 (COL5A1) and chr2:188,225,312–190,225,312 (COL5A2).
- Preserve distinct variants and molecular traits; deduplicate rows only if the catalogue format documents duplicated rsIDs for the same variant. ALT is the effect allele per the catalogue documentation.
- Report rows returned by the all-association table, significance fields and effect estimates without treating row counts as independent signals. Verify coordinates, variant ID, reference/alternate alleles and molecular-trait identity before comparing direction.
- No broadened loci, causal-variant claim, colocalization, cEDS inference, or intervention recommendation.

## Inputs, provenance, and licensing

The official eQTL Catalogue data-access page links the release 7 metadata and tabix file manifest and states that summary files are available by FTP. It recommends full-file downloads when many indexed requests would otherwise be made. It warns that frequent incomplete tabix requests can trigger firewall blocking. The official licence page states that catalogue data are CC BY 4.0.

- Metadata: [release 7 dataset metadata](https://raw.githubusercontent.com/eQTL-Catalogue/eQTL-Catalogue-resources/master/data_tables/dataset_metadata_r7.tsv)
- Official tabix FTP manifest: [tabix_ftp_paths.tsv](https://raw.githubusercontent.com/eQTL-Catalogue/eQTL-Catalogue-resources/master/tabix/tabix_ftp_paths.tsv)
- Data file: `ftp://ftp.ebi.ac.uk/pub/databases/spot/eQTL/sumstats/QTS000012/QTD000100/QTD000100.all.tsv.gz`
- Tabix index: `ftp://ftp.ebi.ac.uk/pub/databases/spot/eQTL/sumstats/QTS000012/QTD000100/QTD000100.all.tsv.gz.tbi`
- Data licence: [eQTL Catalogue licence](https://www.ebi.ac.uk/eqtl/License/)

At scoping on 2026-12-05, the metadata listed QTD000100 as GENCORD fibroblasts, 186 samples, `ge`, study PMID 23755361. The public FTP directory listed the summary file at 3,482,845,425 bytes (last modified 2023-04-06) and index at 2,026,938 bytes. The server did not expose a checksum in the directory listing; compute and record SHA-256 after transfer. Raw data and index are excluded from Git.

## Acceptance criteria

- Preserve the file and index outside version control; record actual bytes, retrieval time, source URL, file SHA-256, index SHA-256 and software versions.
- Confirm the compressed file integrity, index association and table schema before querying.
- Extract the two frozen windows; retain commands and row-level results with source checksum and query parameters.
- Interpret returned rows within the limitations of non-EDS neonatal primary fibroblasts and summary-level association statistics. A zero returned row count is not evidence that the region is untested or biologically null.
- Obtain independent critical review before promoting a material scientific conclusion.

## Results

Pending acquisition and local validation.

## Dependencies and next actions

Download the public summary file and index only after confirming the exact official manifest paths and CC BY 4.0 licence (confirmed). Then validate checksums/schema, inspect the table fields, and make the two frozen regional queries. Stop if transfer integrity or index compatibility fails. Keep any result provisional until independent review.
