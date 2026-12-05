# Natural cis-regulatory variation at COL5A1 and COL5A2

Issue [#74](https://github.com/lurifaxel/eds/issues/74). Checked 2026-12-03. This is a bounded feasibility assessment, not a systematic review or treatment recommendation.

## Decision

Public human data support total-gene cis-eQTLs for **COL5A2 in GTEx fibroblasts**. GTEx returns hundreds of significant COL5A2 variant-gene rows, but none for COL5A1 in the selected fibroblast or skin tissues. The GENCORD source table reports one COL5A1 exon-unit association at 10% FDR, but no COL5A2 row in its reported exon-unit set. This is not replication of the GTEx gene-level result. Neither result shows that changing either gene improves cEDS.

This evidence is insufficient to nominate a restoration intervention. GTEx participants were not selected for cEDS, and the data do not measure allele-specific rescue, collagen V protein, fibril assembly, matrix function, or clinical outcomes. No natural variant is interpreted here as causal or protective.

## Sources and datasets

| Resource | Directly verified coverage | Use and limits |
| --- | --- | --- |
| [GTEx V8, V10, and V11 API](https://gtexportal.org/api/v2/redoc) | Versioned gene search and significant single-tissue cis-eQTL associations. The current targeted query covered cultured fibroblasts, suprapubic skin, and sun-exposed lower-leg skin. | Public summary-level associations. V10 and V11 share WGS variant data and are not independent biological replication. V8/V10/V11 may differ in cohort and analysis; treat as release comparison. |
| [GTEx datasets](https://gtexportal.org/home/datasets/) and [tissue summary](https://gtexportal.org/home/tissueSummaryPage) | V10 lists 649 cultured fibroblast samples, 649 suprapubic skin samples, and 751 sun-exposed lower-leg skin samples. | Tissue totals are not the eQTL effective sample count for each gene. Raw sequencing and full donor metadata are controlled access. |
| [eQTL Catalogue GENCORD, QTS000012](https://www.ebi.ac.uk/eqtl/Studies/) and [primary source table](https://doi.org/10.7554/eLife.00523.012) | Release 7 metadata identify fibroblast dataset QTD000100 with 186 samples. The paper reports primary umbilical-cord fibroblasts and 183 post-QC samples for eQTL analysis. Its source table includes one COL5A1 exon-unit association at 10% FDR. | Healthy neonatal cells are adjacent evidence, not cEDS cells. The full association file is 3,482,845,425 bytes. A public tabix index is listed, but the regional query failed in this environment. |

The GENCORD sample counts differ because catalogue metadata describe the expression dataset while the paper reports the smaller post-QC eQTL analysis set. They should not be treated as conflicting estimates of the same analysis stage.

## GTEx API results

The acquisition script maps symbols to the GENCODE release used by each dataset. This avoids false zero results from mismatched versioned gene identifiers.

| Release | GENCODE | COL5A2 fibroblast significant variant-gene rows | Minimum-p pair in returned rows | COL5A1 rows in fibroblast, suprapubic skin, lower-leg skin |
| --- | --- | ---: | --- | ---: |
| GTEx V8 | v26 | 542 | rs62182421, NES +0.246, p=3.12e-22 | 0 |
| GTEx V10 | v39 | 576 | rs72912286, NES +0.228, p=1.73e-25 | 0 |
| GTEx V11 | v47 | 565 | rs7564429, NES +0.222, p=2.95e-24 | 0 |

No COL5A2 significant variant-gene rows were returned for either skin tissue in these releases. A returned-row count of zero means no association passed the portal's reported significance criteria; it does not mean the gene is unexpressed or has no regulatory biology.

The three lead variants differ. Their similar positive normalized effect estimates do not establish that they are the same causal variant, independent replication, or an actionable regulatory element. Nearby association rows can be correlated through linkage disequilibrium. Allele harmonization, LD, credible sets, and colocalization were not performed. GTEx's normalized effect size is not a direct protein-output unit.

## GENCORD fibroblast result

The original GENCORD Table 1 source data list **rs11103033** against a COL5A1 exon unit in 183 primary umbilical-cord fibroblast samples. This is not necessarily a total-gene expression association. The row identifies Ensembl gene ENSG00000130635.10 and merged-exon coordinates 137,620,516–137,620,653. It reports hg19 chromosome 9 position 138,357,385, gene transcription start 137,533,620, distance 823,765 bp, correlation `r = -0.352`, and `p = 1.05e-6`. The table contains associations passing 10% FDR. It does not report effect-allele coding, so the sign cannot be harmonized to ALT.

The same source table has no COL5A2 row. That means no COL5A2 exon-unit association appears in its reported 10% FDR set. It does not prove that every COL5A2 exon was tested or that weaker associations are absent. The eQTL Catalogue release 7 SuSiE credible-set file returned no gene-level rows for either target. This pipeline result does not prove that the genes have no eQTLs. A regional query of the 3.48 GB all-association file remains useful to inspect tested associations and harmonize alleles.

## Regional all-association access attempt

The eQTL Catalogue documents GRCh38 variant coordinates. GTEx V10 gene records place the genes at chr9:134,641,803–134,844,843 and chr2:189,031,898–189,225,312. Candidate windows extending 1 Mb on either side of the respective transcription start sites (2 Mb total per interval) were chr9:133,641,803–135,641,803 and chr2:188,225,312–190,225,312.

On 2026-12-03, I installed Pysam 0.23.3 under a temporary directory and tested remote indexed access. Initial exploratory intervals used GRCh37 positions against GRCh38 data and were discarded without interpretation. Requests for the candidate GRCh38 windows then failed with an htslib illegal-seek error. A subsequent connection attempt was refused. The cause is unconfirmed. The Catalogue warns that frequent incomplete tabix requests can trigger firewall blocks, so further requests stopped.

No COL5A1 or COL5A2 null result is inferred from this attempt. Resume with one query per region after access is available. Verify the returned variant and molecular-trait columns, build, and alleles before analysis. The saved GENCORD source-table and GTEx findings do not depend on this failed step.

The GENCORD COL5A1 exon-unit result and GTEx's lack of a significant COL5A1 gene-level signal are not directly contradictory. The cohorts, age, expression units, genotyping, annotation versions, and analysis power differ. The GENCORD result is one healthy neonatal-cell association, far from the transcription start site. It could reflect exon usage, transcript abundance, or another correlated feature. It does not identify a causal enhancer or show allele-specific therapeutic regulation.

## Biological interpretation

Natural cis-eQTLs can help identify regulatory regions and provide evidence that expression varies with inherited haplotypes in a particular tissue. A cis association alone does not identify the causal variant or molecular mechanism. Population-level total expression does not show whether an intervention can selectively increase the functional COL5A1 allele in haploinsufficient cEDS cells.

COL5A1 haploinsufficiency and dominant-negative variants must remain separate. GTEx and GENCORD are non-EDS population datasets. They do not model either disease subtype, and they cannot determine whether allele-specific RNA decay, an abnormal expressed chain, or another mechanism limits functional collagen V. Expression differences also do not establish assembled, secreted, or deposited collagen V.

## Analysis protocol for this bounded screen

1. Use cultured fibroblasts as the primary tissue; analyze the two selected skin tissues separately as context. Do not pool tissues.
2. Query COL5A1 and COL5A2 separately with exact release-specific GENCODE IDs and GRCh38 coordinates. Record retrieval time, URL parameters, release, counts, and file checksums.
3. Use significant single-tissue cis-eQTL rows for initial feasibility only. Treat variant rows as correlated observations, not independent confirmations. Report the top pair and all returned rows without counting them as independent loci.
4. Compare releases descriptively. Do not count GTEx V10 and V11 as independent replication because they share variant data and may share donors.
5. Before causal claims, harmonize genome build, alleles, and effect direction; inspect LD and credible sets; test colocalization only where compatible summary statistics and trait data exist. Prespecify and correct for the gene, tissue, and variant testing family in any de novo analysis.
6. Require genotype-defined cEDS cells and allele-aware RNA plus assembled, secreted/deposited collagen V and a functional matrix endpoint before evaluating restoration. Include separate haploinsufficient and dominant-negative models where available.

The GTEx tissue set was selected for biological relevance, but was not formally preregistered. The checked API records are saved in [`data/gtex-cis-eqtl-2026-12-03.json`](../data/gtex-cis-eqtl-2026-12-03.json). The adjacent manifest records retrieval time and SHA-256. Re-run with `python scripts/fetch_gtex_cis_eqtl.py --out data/gtex-cis-eqtl.json`. The script uses Python's standard library and requests datasets sequentially.

The one GENCORD exon-unit row is in [`data/gencord-fibroblast-col5-eqtls.json`](../data/gencord-fibroblast-col5-eqtls.json). Its manifest records the archive checksum, genome build, annotation, attribution, and CC BY 3.0 license. Reproduce it with `python scripts/fetch_gencord_eqtl.py`. The targeted GENCORD SuSiE output and its source checksum are in [`data/gencord-QTD000100-credible-sets.json`](../data/gencord-QTD000100-credible-sets.json) and its manifest. The compressed source is retained under CC BY 4.0 in [`data/raw/eQTL-Catalogue-QTD000100-credible-sets.tsv.gz`](../data/raw/eQTL-Catalogue-QTD000100-credible-sets.tsv.gz).

## Feasibility and next actions

- **Feasible now:** reproducible targeted GTEx association extraction, release-specific gene mapping, and gene/tissue-level comparison. This was executed.
- **Not completed:** query QTD000100's indexed summary statistics at the COL5A1 and COL5A2 loci. The remote indexed requests failed after initial exploratory access. The full association file is multi-gigabyte; its public index is listed.
- **Not supported by current evidence:** causal variant nomination, allele-selective COL5A1 upregulation, functional collagen V rescue, or a treatment claim.
- **Highest-value follow-up:** retry one bounded regional query per gene if remote access becomes available. Compare effect direction only after verifying allele/build harmonization. Inspect LD before considering a regulatory mechanism.
- **Experimental dependency:** genotype-confirmed fibroblasts and qualified collagen V assembly/deposition assays remain tracked in issue [#36](https://github.com/lurifaxel/eds/issues/36).

Issue #74 is blocked only on the failed regional data access. Genotype-defined functional validation remains tracked in issue #36.

## Uncertainty and falsification

The COL5A2 lead would be weakened if exact-allele harmonization and independent fibroblast data fail to support a consistent cis effect, or fine-mapping shows no credible regulatory signal. The therapeutic interpretation would be falsified if a validated intervention changes transcript abundance without changing assembled/deposited collagen V or the prespecified functional endpoint in relevant genotype-defined cells. A negative result in a single population eQTL dataset would not falsify COL5A1 regulation generally.

## Provenance and review

The acquisition uses the public GTEx API and stores only targeted significant association records, not individual-level data. GTEx portal data-use terms distinguish open-access summary files from protected raw sequence and donor metadata. The eQTL Catalogue records its public FTP summary-statistics path and tabix access guidance. Source records are in `registries/sources.csv`; the summary association claims are in `registries/evidence.csv`.

An independent AI review identified and corrected the GENCORD exon-unit interpretation and source-license version. This is not specialist review. The analysis does not support experimental or clinical action by itself.
