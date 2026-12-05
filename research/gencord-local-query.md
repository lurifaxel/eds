# GENCORD local regional query

Issue [#74](https://github.com/lurifaxel/eds/issues/74). Started 2026-12-05. Bounded follow-up to the failed remote indexed queries described in [cis-regulatory variation](cis-regulatory-variation.md); no biological null is inferred from access failure.

## Question and rationale

Can a local copy of the public eQTL Catalogue GENCORD fibroblast gene-expression summary-statistics file enable reproducible regional inspection at the preregistered COL5A1 and COL5A2 loci?

## Prespecified scope

- Dataset: eQTL Catalogue release 7, QTS000012/QTD000100, GENCORD primary fibroblasts, gene-level expression (`ge`), 186 catalogue samples.
- Query only the existing GRCh38 one-megabase TSS-centered windows: chr9:133,641,803–135,641,803 (COL5A1) and chr2:188,225,312–190,225,312 (COL5A2).
- Preserve distinct variants and molecular traits; deduplicate rows only if the catalogue format documents duplicated rsIDs for the same variant. ALT is the effect allele per the catalogue documentation.
- The frozen windows are written as one-based, closed intervals. Convert to `pysam.TabixFile.fetch` coordinates as zero-based, half-open (`start - 1`, `end`) and confirm the exact contig names exposed by the downloaded index before extraction.
- Report rows returned by the all-association table, significance fields and effect estimates without treating row counts as independent signals. Verify coordinates, variant ID, reference/alternate alleles and molecular-trait identity before comparing direction.
- No broadened loci, causal-variant claim, colocalization, cEDS inference, or intervention recommendation.

## Inputs, provenance, and licensing

The official eQTL Catalogue data-access page links the release 7 metadata and tabix file manifest and states that summary files are available by FTP. It recommends full-file downloads when many indexed requests would otherwise be made. It warns that frequent incomplete tabix requests can trigger firewall blocking. The official licence page states that catalogue data are CC BY 4.0.

The official [summary-statistics format documentation](https://github.com/eQTL-Catalogue/eQTL-Catalogue-resources/blob/master/tabix/Columns.md) describes the nominal file fields (`variant`, `gene_id`, `molecular_trait_id`, `pvalue`, `beta`, `se`, `an`, `ac`, `chromosome`, `position`, `ref`, `alt`, `type`, `rsid`, among others); ALT is the effect allele. It warns that one variant can appear on multiple rows when multiple rsIDs map to it. The permutation summary includes nominal `pvalue`, `beta`, empirical `p_perm`, and beta-approximated empirical `p_beta`, which its documentation recommends for filtering. Nominal rows alone do not establish significance or independent loci.

- Metadata: [release 7 dataset metadata](https://raw.githubusercontent.com/eQTL-Catalogue/eQTL-Catalogue-resources/master/data_tables/dataset_metadata_r7.tsv)
- Official tabix FTP manifest: [tabix_ftp_paths.tsv](https://raw.githubusercontent.com/eQTL-Catalogue/eQTL-Catalogue-resources/master/tabix/tabix_ftp_paths.tsv)
- Data file: `ftp://ftp.ebi.ac.uk/pub/databases/spot/eQTL/sumstats/QTS000012/QTD000100/QTD000100.all.tsv.gz`
- Tabix index: `ftp://ftp.ebi.ac.uk/pub/databases/spot/eQTL/sumstats/QTS000012/QTD000100/QTD000100.all.tsv.gz.tbi`
- Gene-level permutation summary: `ftp://ftp.ebi.ac.uk/pub/databases/spot/eQTL/sumstats/QTS000012/QTD000100/QTD000100.permuted.tsv.gz`
- Data licence: [eQTL Catalogue licence](https://www.ebi.ac.uk/eqtl/License/)

At scoping on 2026-12-05, the metadata listed QTD000100 as GENCORD fibroblasts, 186 samples, `ge`, study PMID 23755361. The public FTP directory listed the all-association file at 3,482,845,425 bytes, its index at 2,026,938 bytes, and the per-gene permutation summary at 670,929 bytes (last modified 2023-04-06). The server did not expose a checksum in the directory listing; compute and record SHA-256 after transfer. Raw data and index are excluded from Git.

## Acceptance criteria

- Preserve the file and index outside version control; record actual bytes, retrieval time, source URL, file SHA-256, index SHA-256 and software versions.
- Confirm the compressed file integrity, index association and table schemas before querying. Use the per-gene `p_perm` and `p_beta` fields to assess empirical significance; nominal rows from the all-association file alone do not establish significance.
- Extract the two frozen windows; retain commands and row-level results with source checksum and query parameters.
- Interpret returned rows within the limitations of non-EDS neonatal primary fibroblasts and summary-level association statistics. A zero returned row count is not evidence that the region is untested or biologically null.
- Obtain independent critical review before promoting a material scientific conclusion.

## Results

Pending acquisition and local validation.

The index downloaded successfully on 2026-12-05; its SHA-256 is `cebaabf5f28c047f0b86696415cc453cad0928e98e9d1cc00110c67c89c7fdd3`. The permutation summary downloaded and matches the advertised 670,929-byte size; SHA-256 is `2f744d0bdf68d2b7791ac51b23f50562fcd4facfde54e1691f31e97b5425b3a2`. The large all-association file is transferring and supports resuming with `curl --continue-at -`. No summary-file checksum or regional result is available yet.

## Dependencies and next actions

Download the public summary file and index only after confirming the exact official manifest paths and CC BY 4.0 licence (confirmed). Then validate checksums/schema, inspect the table fields, and make the two frozen regional queries. Stop if transfer integrity or index compatibility fails. Keep any result provisional until independent review.
