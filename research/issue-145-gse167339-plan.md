# Issue 145: GSE167339 FAK inhibition preflight

## Question and scope

Does the public human fibroblast dataset support a descriptive, donor-level assessment of FAK inhibition under strain, including selected matrix-turnover and collagen V transcripts? This is a feasibility and direction assessment, not a cEDS treatment test.

## Prespecified analysis

- Primary paired contrast: Strain + 10 μM FAK inhibitor versus Strain with matched DMSO vehicle.
- Secondary contrast: Strain versus unstrained Control.
- Aggregate raw UMIs across cells within donor and condition before calculating normalized expression. GEO labels donor 2 strain samples “v1” and “repeat” but does not state their preparation relationship. Pool them by raw counts for a descriptive estimate and compare separately as sensitivity checks.
- Report counts per 10,000 total UMIs and percent of cells with at least one detected UMI. The fixed panel has 14 genes declared in the analysis script and results manifest.
- Do not perform cell-level inferential testing. The maximum paired donor count is two after excluding donor 3's unresolved hash labels.
- Before effect inspection, define the response gate for each donor. EGR1 and MFGE8 must increase. At least two of MMP1/MMP3/MMP10 must increase. At least two of COL1A1/COL1A2/COL3A1 must decrease. Report COL5A1, COL5A2, TIMP1, TIMP2, ACTA2 and POSTN without an assumed direction.

## Sample map and exclusions

| GSM | Donor | Condition | Use |
|---|---|---|---|
| GSM5102531 | 1 | Control, no strain | Secondary contrast |
| GSM5102532 | 1 | Strain, DMSO vehicle | Primary and secondary contrasts |
| GSM5102533 | 1 | Strain + FAK inhibitor | Primary contrast |
| GSM5102534 | 2 | Control, no strain | Secondary contrast |
| GSM5102535 | 2 | Strain, DMSO vehicle, “v1” | Descriptive pooled vehicle; sample-specific sensitivity |
| GSM5102536 | 2 | Strain, DMSO vehicle, “repeat” | Descriptive pooled vehicle; sample-specific sensitivity |
| GSM5102537 | 2 | Strain + FAK inhibitor | Primary contrast |
| GSM5102538 | 3 | Mixed hashtag capture, unresolved condition labels | Excluded; not acquired |

The article methods specify 10 μM FAKI for 48 hours. Strained untreated fibroblasts received the same DMSO volume. GEO labels donor 2 strain samples “v1” and “repeat.” Their preparation relationship is unresolved. GEO lists a donor 3 hashtag-deconvolution workbook, but inspection did not establish a condition-to-hashtag key.

## Acquisition and provenance

Only individual processed 10x count matrices, feature tables and barcode tables for GSM5102531–GSM5102537 were acquired from GEO. Their combined compressed size is 177,579,517 bytes. The 212,760,960-byte raw archive was not downloaded. Sequencing reads were also not acquired. Source URLs, sizes and SHA-256 values are pinned in `research/outputs/issue-145/source_manifest.tsv`. The analysis script checks this manifest before use. GEO provides no authoritative checksums. The script records dimensions and feature mappings. Git ignores the source count files.

The article is Chen et al., Nature Communications 12, 5256 (2021), DOI [10.1038/s41467-021-25410-z](https://doi.org/10.1038/s41467-021-25410-z), licensed CC BY 4.0. GEO accession: [GSE167339](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE167339). This report does not redistribute data.

## Interpretation limits

Donors 1 and 2 provide two paired observations. GEO labels donor 2's strain samples “v1” and “repeat” without stating their preparation relationship. They are not additional donors. Gene expression and detection do not establish protein abundance or matrix deposition. They also do not establish fibril assembly, mechanics, wound benefit or cEDS rescue. The model uses non-cEDS fibroblasts. Donor 3's omission limits generalizability and prevents a third paired observation.

## Decision gate

Proceed with descriptive summaries only after source-manifest, feature, barcode and dimension checks pass. Do not select candidates or infer treatment benefit from this dataset. A coherent gate result only supports the expected directional RNA-abundance response in these two donors.

