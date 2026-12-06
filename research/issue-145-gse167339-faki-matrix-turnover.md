# GSE167339: FAK inhibition and matrix-turnover transcripts

**Issue:** [#145](https://github.com/lurifaxel/eds/issues/145)

**Status:** Independently reviewed descriptive result

**Checked:** 2026-12-07; data accessed 2026-12-06

**Track:** T03, with exploratory relevance to T01

## Question and conclusion

Can public processed human fibroblast expression data describe FAK inhibitor-associated changes in matrix-remodeling and collagen V transcripts under mechanical strain?

Yes, for two donor-level paired contrasts. Both donors show lower normalized COL5A1 and COL5A2 RNA after FAK inhibition. COL1A1, COL1A2 and COL3A1 also decrease. EGR1, MFGE8, MMP1, MMP3 and MMP10 increase. These are descriptive RNA-abundance changes in non-cEDS fibroblasts. They do not establish matrix degradation, functional benefit, or cEDS treatment potential.

The prespecified response-coherence gate was met in both donors. EGR1 and MFGE8 normalized counts increased. All three assayed MMPs increased, and all three fibrillar collagen I/III genes decreased. This gate checks the expected RNA-abundance pattern. It is not a therapeutic success criterion.

## Dataset and sample crosswalk

GSE167339 contains single-cell RNA-seq from human dermal fibroblasts in a three-dimensional collagen scaffold study. Seven processed sample matrices were analyzed for donors 1 and 2. GEO labels donor 2 strain samples “v1” and “repeat,” but does not state their preparation relationship. They were pooled by raw UMI counts for a descriptive donor-level estimate and separately compared as sensitivity checks. The pooling does not establish biological or technical replication.

| GSM | Donor | Condition | Cells | Analysis role |
|---|---:|---|---:|---|
| GSM5102531 | 1 | Unstrained control | 4,116 | Secondary contrast |
| GSM5102532 | 1 | Strain + DMSO vehicle | 3,808 | Primary vehicle; secondary strain |
| GSM5102533 | 1 | Strain + FAK inhibitor | 2,392 | Primary treatment |
| GSM5102534 | 2 | Unstrained control | 182 | Secondary contrast; low cell count |
| GSM5102535 | 2 | Strain + DMSO vehicle, “v1” | 327 | Pooled descriptive vehicle; sensitivity |
| GSM5102536 | 2 | Strain + DMSO vehicle, “repeat” | 952 | Pooled descriptive vehicle; sensitivity |
| GSM5102537 | 2 | Strain + FAK inhibitor | 3,311 | Primary treatment |
| GSM5102538 | 3 | Mixed hashtag capture | Excluded | Condition-to-hashtag mapping unresolved |

The paper methods specify 10 μM FAK inhibitor (FAKI, VS-6062) for 48 hours. Strained untreated cultures received the same volume of DMSO. Thus, the primary comparison is against a matched vehicle condition, not against input or an untreated baseline. GEO sample annotations identify donor and condition for donors 1 and 2. Donor 3 combines hashtagged conditions without an inspected, usable condition-to-hashtag crosswalk, so it was excluded.

GEO lists a 212,760,960-byte raw archive and sequencing data. Neither was downloaded. Only individual processed 10x count, feature and barcode files for GSM5102531–GSM5102537 were fetched; their combined compressed size is 177,579,517 bytes. The local ignored source directory is `data/geo/GSE167339/`. Downloaded file sizes and SHA-256 values are pinned in `research/outputs/issue-145/source_manifest.tsv`; feature identifiers are recorded in `input_manifest.json`. GEO does not provide authoritative checksums, so this manifest supports local reproducibility, not independent source-integrity verification. No source matrices or private data are committed.

## Analysis protocol

- Primary contrasts: within donor, Strain + FAKI versus Strain + matched DMSO. Donor 2's GEO-labeled “v1” and “repeat” strain samples have an unresolved preparation relationship. They are pooled by summing raw counts and cell totals for a descriptive estimate.
- Sensitivity: compare donor 2's FAKI sample separately against each strain vehicle sample.
- Secondary contrasts: within donor, Strain + DMSO versus unstrained Control. These are contextual checks, not the primary estimate.
- Fixed panel, chosen before effect inspection: COL5A1, COL5A2, COL1A1, COL1A2, COL3A1, MMP1, MMP3, MMP10, TIMP1, TIMP2, EGR1, MFGE8, ACTA2 and POSTN.
- Summaries: pseudobulk raw UMI counts per 10,000 total UMIs and percentage of cells with at least one target UMI. Also report absolute normalized-count differences and log2 ratios after adding 0.1.
- No cell-level inferential tests or p-values. Biological replication is two donors. Donor 2's two samples are not independent donors; GEO does not specify whether they are technical or biological repeats.

Feature identifiers were checked against each downloaded feature file. All 14 symbols map to one feature per sample. This check caught an incorrect preliminary TIMP2 Ensembl mapping; it was corrected to ENSG00000035862 before final analysis. Matrix dimensions, declared nonzero counts, barcode counts and values against the pinned local SHA-256 manifest were validated. GEO does not publish hashes for these files.

## Primary FAKI versus strain + DMSO results

Entries show log2 ratio of normalized counts per 10,000 UMIs with a 0.1 pseudocount. Detection is the percentage-point change in cells with at least one UMI. Positive values indicate higher values in the FAKI condition.

| Gene | Donor 1 log2 ratio | Donor 1 detection Δ | Donor 2 log2 ratio | Donor 2 detection Δ |
|---|---:|---:|---:|---:|
| COL5A1 | -0.28 | -43.3 | -0.87 | -36.5 |
| COL5A2 | -0.33 | -43.8 | -0.49 | -20.4 |
| COL1A1 | -1.98 | -31.7 | -3.50 | -50.0 |
| COL1A2 | -0.51 | -7.6 | -1.06 | -6.5 |
| COL3A1 | -1.49 | -40.1 | -3.12 | -52.0 |
| MMP1 | +2.39 | +0.7 | +3.61 | +18.0 |
| MMP3 | +3.37 | +4.8 | +3.44 | +30.8 |
| MMP10 | +4.51 | +22.3 | +4.73 | +45.4 |
| TIMP1 | +2.35 | +1.6 | +1.74 | +3.0 |
| TIMP2 | +0.78 | -8.7 | +0.28 | +3.5 |
| EGR1 | +3.51 | +21.3 | +3.90 | +55.5 |
| MFGE8 | +0.81 | -25.8 | +0.76 | -3.2 |
| ACTA2 | -1.57 | -46.7 | -0.55 | -34.7 |
| POSTN | -1.54 | -25.4 | -0.93 | -12.0 |

Both donor 2 sample-specific sensitivity comparisons preserved these directions: COL5A1, COL5A2, all three fibrillar collagen genes, ACTA2 and POSTN remained lower. EGR1 and all three MMPs remained higher. MFGE8 normalized counts remained higher while its detected-cell percentage remained slightly lower. The full values and absolute normalized expression are in `research/outputs/issue-145/gene_summary.csv`.

The secondary Strain + DMSO versus Control contrasts were less coherent across donors. Donor 2's control comprised only 182 cells. These comparisons do not substitute for the matched vehicle control and are reported separately in the machine-readable output.

## Interpretation and limitations

The RNA pattern is consistent with the paper's stated mechanotransduction response. It shows lower normalized collagen I/III RNA abundance and higher MMP RNA abundance in these sampled cells. RNA abundance does not measure secreted collagen, deposited matrix, MMP activity, fibril assembly, contraction or tissue mechanics. The paper reports reduced collagen-gel remodeling/contraction under FAKI, a functional tradeoff that cautions against interpreting the transcriptional pattern as straightforward benefit.

These are not cEDS cells and do not test COL5A1 haploinsufficiency or dominant-negative variants. Two donor-level observations cannot establish reproducibility or estimate population effects. Differences in sequencing depth, cell capture, cell composition and responder fractions can influence normalized abundance and detection summaries. MFGE8 illustrates this distinction: normalized counts increased in both donors, while detected-cell percentages decreased.

The result does not justify a separate binding-site issue, candidate prioritization, or a therapeutic claim. It updates #145 only. A cEDS FAK follow-up would require genotype-defined cells and functional matrix endpoints. It would also need matched vehicle controls and assessment of contraction and adverse remodeling.

## Reproducibility and sources

Run from the repository root after acquiring the individual processed GEO files:

```bash
python3 scripts/analyze_gse167339_faki.py
python3 -m unittest tests/test_analyze_gse167339_faki.py
```

The script uses Python's standard library. Before analysis, it checks all 21 source files against the pinned SHA-256 and size manifest. It writes sample QC, fixed-panel summaries and an input file manifest under `research/outputs/issue-145/`. The private source files remain ignored by Git.

- [GEO GSE167339](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE167339), accessed 2026-12-06. Processed sample files came from the per-sample GEO supplementary paths. NCBI states that submitter rights may apply; no files are redistributed.
- Chen et al. “Disrupting biological sensors of force promotes tissue regeneration in large organisms.” *Nature Communications* 12, 5256 (2021). [DOI](https://doi.org/10.1038/s41467-021-25410-z); [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC8421385/). Article licensed CC BY 4.0. Methods verify 10 μM FAKI for 48 hours and volume-matched DMSO controls in strained untreated fibroblasts.

## Independent critical review

The reviewer independently recalculated the primary and donor 2 sensitivity summaries for all 14 genes. Values and detection differences matched. The reviewer verified the feature mapping, matched DMSO interpretation and response gate. The secondary contrasts were not independently recalculated. The donor 3 workbook was not inspected by the reviewer. GEO provides no authoritative SHA-256 values; the reviewer did not verify hashes against GEO. No material issue remained after corrections.

## Decision and next step

Keep this as non-cEDS mechanistic context for T03. Do not rank FAK inhibition as a cEDS intervention. Resume this dataset only if a verified donor 3 hashtag-to-condition crosswalk appears. That could add a third descriptive paired observation. It would not address cEDS relevance or function. The go/no-go for additional FAK-focused work from this dataset is no-go. Reconsider only if genotype-defined cEDS cells and functional endpoints become available. No new issue is warranted.
