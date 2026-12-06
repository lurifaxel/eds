# Issue 145: GSE167339 FAK inhibition preflight

## Question and scope

Does the public human fibroblast dataset support a descriptive, donor-level assessment of FAK inhibition under strain, including selected matrix-turnover and collagen V transcripts? This is a feasibility and direction assessment, not a cEDS treatment test.

## Prespecified analysis

- Primary paired contrast: Strain + 10 μM FAK inhibitor versus Strain with matched DMSO vehicle.
- Secondary contrast: Strain versus unstrained Control.
- Aggregate raw UMIs across cells within donor and condition before calculating normalized expression. The two donor 2 strain libraries are pooled for the primary estimate and shown separately as a sensitivity check.
- Report counts per 10,000 total UMIs and percentage of cells with at least one detected UMI for the fixed 14-gene panel in `data/geo/GSE167339/provenance.json`.
- Do not perform cell-level inferential testing. The maximum paired donor count is two after excluding donor 3's unresolved hash labels.
- Before examining effects, define the strain-response coherence gate: within each donor, EGR1 and MFGE8 increase, at least two of MMP1/MMP3/MMP10 increase, and at least two of COL1A1/COL1A2/COL3A1 decrease. Report COL5A1, COL5A2, TIMP1, TIMP2, ACTA2 and POSTN without an assumed direction.

## Sample map and exclusions

| GSM | Donor | Condition | Use |
|---|---|---|---|
| GSM5102531 | 1 | Control, no strain | Secondary contrast |
| GSM5102532 | 1 | Strain, DMSO vehicle | Primary and secondary contrasts |
| GSM5102533 | 1 | Strain + FAK inhibitor | Primary contrast |
| GSM5102534 | 2 | Control, no strain | Secondary contrast |
| GSM5102535 | 2 | Strain, DMSO vehicle, library 1 | Primary and secondary contrasts; pool with GSM5102536 |
| GSM5102536 | 2 | Strain, DMSO vehicle, library 2 | Primary and secondary contrasts; pool with GSM5102535 |
| GSM5102537 | 2 | Strain + FAK inhibitor | Primary contrast |
| GSM5102538 | 3 | Mixed hashtag capture, unresolved condition labels | Excluded; not acquired |

The article methods specify 10 μM FAKI for 48 hours and the same volume of DMSO in strained untreated fibroblasts. GEO's donor 3 record describes mixed hashtag antibodies but does not map hashtags to conditions. A supplementary mapping is not available in the processed sample metadata inspected for this analysis.

## Acquisition and provenance

Only individual processed 10x count matrices, feature tables and barcode tables for GSM5102531–GSM5102537 were acquired from GEO. Their combined compressed size is 177,579,517 bytes. The 212,760,960-byte raw archive and sequencing reads were not downloaded. SHA-256 checksums, source URLs, sizes, dimensions and license notes are in the local ignored file `data/geo/GSE167339/provenance.json`; source count files are excluded from Git.

The article is Chen et al., Nature Communications 12, 5256 (2021), DOI [10.1038/s41467-021-25410-z](https://doi.org/10.1038/s41467-021-25410-z), licensed CC BY 4.0. GEO accession: [GSE167339](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE167339). This report does not redistribute data.

## Interpretation limits

Donors 1 and 2 provide only two paired observations. Donor 2's libraries are technical/sample splits, not additional donors. Gene expression and detection do not establish protein abundance, matrix deposition, fibril assembly, tissue mechanics, wound healing benefit, or cEDS rescue. The model uses non-cEDS fibroblasts. Donor 3's omission limits generalizability and prevents a third paired observation.

## Decision gate

Proceed with the fixed descriptive summaries if the downloaded matrices pass checksum, feature, barcode and dimension validation. Do not select candidates or infer treatment benefit from this dataset. A coherent gate result only supports the expected directional transcriptional response in these two donors.

