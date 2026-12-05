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

The official [QTL mapping workflow](https://github.com/eQTL-Catalogue/qtlmap/blob/1f28925ead1da5b8967c31c48530112d43b0a87c/modules/map_qtls.nf) runs the permutation pass with QTLtools cis and the nominal pass with FastQTL. These are separate analysis passes. Do not expect their nominal p-values or beta estimates for the same variant to match exactly, and do not substitute the permutation summary's lead-variant beta for the all-file variant association estimate.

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

The public transfer completed on 2026-12-05. The compressed all-association file matches the official directory size (3,482,845,425 bytes); `gzip -t` passed. The index is 2,026,938 bytes. The permutation summary is 670,929 bytes. SHA-256 values:

- All-association file: `55bc16f1a6b9aa1a6fd5a2cbdbbff95027c190469efc4793b62ac9eb17e2b9e0`
- Tabix index: `cebaabf5f28c047f0b86696415cc453cad0928e98e9d1cc00110c67c89c7fdd3`
- Permutation summary: `2f744d0bdf68d2b7791ac51b23f50562fcd4facfde54e1691f31e97b5425b3a2`

The local extraction script is [`scripts/query_gencord_local.py`](../scripts/query_gencord_local.py); the output is [`data/gencord-QTD000100-regions.json`](../data/gencord-QTD000100-regions.json). It uses the official tabix index, verifies expected sizes and schemas, converts the frozen one-based inclusive intervals to zero-based half-open query coordinates, filters to the exact release-7 gene IDs, records checksums, and retains row-level target associations. Raw source files remain excluded from Git.

Reproduce the acquisition and extraction with:

```sh
curl --fail --location --retry 3 --continue-at - --output data/raw/eQTL-Catalogue-QTD000100-all.tsv.gz 'ftp://ftp.ebi.ac.uk/pub/databases/spot/eQTL/sumstats/QTS000012/QTD000100/QTD000100.all.tsv.gz'
curl --fail --location --retry 3 --output data/raw/eQTL-Catalogue-QTD000100-all.tsv.gz.tbi 'ftp://ftp.ebi.ac.uk/pub/databases/spot/eQTL/sumstats/QTS000012/QTD000100/QTD000100.all.tsv.gz.tbi'
curl --fail --location --retry 3 --output data/raw/eQTL-Catalogue-QTD000100-permuted.tsv.gz 'ftp://ftp.ebi.ac.uk/pub/databases/spot/eQTL/sumstats/QTS000012/QTD000100/QTD000100.permuted.tsv.gz'
gzip -t data/raw/eQTL-Catalogue-QTD000100-all.tsv.gz
uv run --with-requirements requirements-gencord-query.txt python scripts/query_gencord_local.py
```

The saved regional JSON has SHA-256 `a759253e4d4702a8a0b68f5a2971d6c0f204895addc9d33d94310b062760e41e` for the recorded run.

For both genes, the number of unique variant IDs returned by the frozen windows exactly matches the corresponding `n_variants` count in the QTLtools permutation summary (10,405 for COL5A1; 6,099 for COL5A2). This supports that the local extraction covered the full set of variants tested for each target in this dataset.

| Target | FastQTL all-file rows | Unique variants | Nominal p<0.05 rows | Minimum nominal p-value in all file | Beta / effect allele | QTLtools p_perm | QTLtools p_beta | BH q across 18,333 gene objects | Holm p over the two targets |
| --- | ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: |
| COL5A1 | 11,145 | 10,405 | 737 | 1.86525e-4 at rs9695256 | -0.370085 per ALT T | 0.642358 | 0.644784 | 0.849930 | 0.644784 |
| COL5A2 | 6,660 | 6,099 | 1,020 | 8.37054e-5 at rs698604 | +0.571871 per ALT C | 0.0569431 | 0.0594624 | 0.264529 | 0.118925 |

### Exact-allele comparison with GTEx fibroblast leads

The three existing GTEx release-specific top COL5A2 fibroblast variants were exact GRCh38 REF/ALT matches in the GENCORD regional file. Both resources define effects for ALT versus REF. All three top variants had positive GTEx NES and positive GENCORD nominal FastQTL beta:

| GTEx release | Lead variant (rsID) | GTEx NES; p-value | GENCORD beta; nominal p-value |
| --- | --- | --- | --- |
| V8 | chr2_189145696_T_C (rs62182421) | +0.246176; 3.12e-22 | +0.221442; 0.00654 |
| V10 | chr2_189299811_A_C (rs72912286) | +0.228138; 1.73e-25 | +0.227352; 0.00562 |
| V11 | chr2_189301345_A_T (rs7564429) | +0.222279; 2.95e-24 | +0.227796; 0.00553 |

The reproducible exact-variant comparison is in [`scripts/compare_gencord_gtex_leads.py`](../scripts/compare_gencord_gtex_leads.py) and [`data/gencord-gtex-col5a2-leads.json`](../data/gencord-gtex-col5a2-leads.json) (SHA-256 `93748f60f4f308f7b9be09abf243728eb94aefdbdac886fb22118ff1334e3b12`). These direction matches are a useful cross-resource check, but not independent statistical replication: GTEx V10/V11 share underlying WGS variants, release rows are correlated, and the compared variants may tag one LD signal. GENCORD's nominal p-values do not pass its gene-level permutation threshold, and the normalized effect magnitudes are not directly comparable. No LD or colocalization analysis was performed.

The permutation summary reports 10,405 variants tested for COL5A1 and 6,099 for COL5A2. The target-level p_beta values do not pass 0.05; COL5A2 is near that threshold before correction. Neither target passes the exploratory BH adjustment across the full QTD000100 gene-level permutation family or the two-target Holm correction. This is an absence of evidence at the tested level and thresholds, not evidence that either gene has no regulatory biology. The targeted family correction is exploratory because target p_beta values were inspected before the multiplicity rule was added; the family choice and sequence are disclosed in the issue and output JSON.

The `.all.tsv.gz` file's nominal FastQTL p-values and beta values differ from the `.permuted.tsv.gz` row for the same lead-variant IDs. The official workflow uses FastQTL for the nominal pass and QTLtools for the permutation pass, so these are distinct estimates. We use the all-file beta only for its nominal variant association rows and the permutation file's p_beta only for gene-level empirical significance; the two beta estimates are not pooled or harmonized. The Catalogue's gene-expression methods apply conditional quantile normalization followed by inverse-normal transformation, so these beta estimates are normalized association units, not absolute transcript or protein-output changes.

Each queried catalogue row reports `an=372`, equivalent to 186 diploid genotype observations if all samples are diploid. The original GENCORD paper reports 183 post-QC fibroblast samples. Whether the catalogue denominator reflects a distinct 186-person analysis set or differs because of metadata, QC, or processing remains unresolved; exact comparability with the paper's sample set is not established. Nominal row totals include duplicated rsID annotations; unique variant counts use variant IDs. No row count is interpreted as independent evidence.

## Independent critical review

A separate AI reviewer checked query coordinates, variant-count reconciliation, multiple-testing calculations, exact REF/ALT matching, pipeline-pass distinction, and interpretation. It found no extraction or calculation error. It identified an unsupported explanation for the 183-versus-186 sample difference in the prior report; that statement is corrected above. The reviewer has no verified clinical or laboratory credentials; qualified specialist review remains outstanding.

This analysis does not identify a causal variant, regulatory element, allele-specific effect, cEDS mechanism, functional collagen V change, or therapeutic effect.

## Dependencies and next actions

The bounded extraction and independent critical reviews are complete. The GTEx V10 fine-mapping follow-up found one broad 44-variant COL5A2 set, with no causal variant singled out. No further GENCORD or GTEx mining is justified without compatible independent LD/colocalization inputs or genotype-defined cEDS functional data. Qualified specialist review and cEDS-specific functional validation remain separate dependencies.
