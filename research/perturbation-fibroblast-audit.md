# Perturbation datasets: fibroblast feasibility

Issue [#2](https://github.com/lurifaxel/eds/issues/2). Checked 2026-12-02. This is exploratory dataset assessment, not a drug ranking.

## Decision

LINCS 2020 contains selected fibroblast-labeled compound signatures, but neither COL5A1 nor COL5A2 is directly measured. Cell identity and tissue relevance limit interpretation. An exemplar-only filter would discard all four selected fibroblast sets.

A small dermal fibroblast RNA-seq perturbation dataset directly includes both genes. It is not a cEDS study and cannot validate a treatment.

## LINCS 2020 metadata

The [gene metadata](https://s3.amazonaws.com/macchiato.clue.io/builds/LINCS2020/geneinfo_beta.txt) labels both COL5A1 and COL5A2 `best inferred`. These are predictions from landmark measurements, not direct L1000 measurements.

The [cell metadata](https://s3.amazonaws.com/macchiato.clue.io/builds/LINCS2020/cellinfo_beta.txt) labels `1HAE` a normal fibroblast sample but leaves lineage and donor fields unknown. Its provenance requires verification. `HA1E` is a distinct identifier labeled kidney; do not conflate them. WI38, HFL1, and IMR90 are fetal lung fibroblast lines, not dermal cEDS cultures. See Cellosaurus for [WI38](https://www.cellosaurus.org/CVCL_0579), [HFL1](https://www.cellosaurus.org/CVCL_0298), and [IMR90](https://www.cellosaurus.org/CVCL_0347).

### 1HAE name collision

A [2025 L1000 analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC12266757/) also describes its `1HAE` signatures as normal fibroblasts. A separate [airway-cell experiment](https://pmc.ncbi.nlm.nih.gov/articles/PMC4521469/) abbreviates transformed bronchial epithelial `1HAEo−` as `1HAE`. The shared abbreviation does not establish that these samples are the same cell line. Neither citation independently establishes the source or tissue of the LINCS sample.

Exclude `1HAE` from a skin-fibroblast-specific interpretation until provenance is verified. Request a source identifier or documented lineage from the data provider. If accessible, compare independently authenticated lineage markers with appropriate controls. Gene-expression resemblance alone would not prove identity.

The [signature metadata](https://s3.amazonaws.com/macchiato.clue.io/builds/LINCS2020/siginfo_beta.txt) contains 1,201,944 records. The [full summary](lincs-fibroblast-metadata-2026-12-02.json) records the run. The following counts filter exact `cell_iname` and `pert_type=trt_cp`.

| Cell | Compound signatures | Unique perturbagen IDs | `qc_pass=1` | `is_hiq=1` | `is_exemplar_sig=1` |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1HAE | 348 | 323 | 345 | 201 | 0 |
| WI38 | 347 | 322 | 310 | 182 | 0 |
| HFL1 | 347 | 322 | 334 | 229 | 0 |
| IMR90 | 347 | 322 | 326 | 189 | 0 |

All selected compound signatures have a 24-hour time label. Signature counts are not donor counts or distinct drug names. `nsample` counts contributing profiles, not independent donors. Metadata flags do not establish biological relevance or suitable matched controls. Individual plate-matched controls remain unassessed.

### Dose coverage

Each selected cell has only five compound IDs with six standardized dose labels. The remaining 318 IDs in 1HAE and 317 in each other cell have one dose label. Most signatures use the 10 µM label. See [the recorded run](lincs-fibroblast-dose-2026-12-02.json).

Each cell has one `ctl_vehicle` signature labeled DMSO. It pools 84 to 88 profiles across three detection plates. Every selected compound signature shares at least one detection plate label with that pooled signature. This overlap does not establish suitable per-plate matched controls or independently identify control wells.

The dose and control summaries came from two full streams with the same SHA-256. The control calculation used filtered rows from the second stream. Rerunning the script reproduces both summaries from the full file.

These are signature metadata counts, not evidence that each compound has a valid dose-response curve. The release defines `pert_idose` as a standardized dose label. Biological replication, toxicity, plate-matched controls, and cell identity remain unresolved. The matching metadata hash is recorded below. Independent review is pending.

The [field definitions](https://s3.amazonaws.com/macchiato.clue.io/builds/LINCS2020/LINCS2020%20Release%20Metadata%20Field%20Definitions.xlsx) explain the flags. CLUE announced retirement of its site and tools on 2026-01-31; it states public data remains available through GEO. [CLUE notice](https://clue.io/)

## Directly measured dermal RNA: GSE305928

[GSE305928](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE305928) contains 12 primary human dermal fibroblast RNA-seq samples after latrunculin A or control. GEO lists three genotype labels, each with control, treated, and two recovery labels. Donor independence is not established by those labels.

The [count file](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE305nnn/GSE305928/suppl/GSE305928_readcount.txt.gz) includes nonzero COL5A1 and COL5A2 counts in all 12 samples. The sample labels say two-hour recovery, but the treatment protocol says four or eight hours. Resolve this discrepancy before interpreting recovery.

### Unplanned descriptive check

After inspecting the file, we compared treated and control counts per million within each genotype label. This was post hoc and does not provide inferential statistics. Library totals are sums of non-`__` rows. Such normalization can be biased by composition changes.

| Gene | Label 307 | Label 3157 | Label 3159 |
| --- | ---: | ---: | ---: |
| COL5A1 treated/control CPM | 0.357 | 0.417 | 0.431 |
| COL5A2 treated/control CPM | 0.559 | 0.555 | 0.614 |

These ratios describe this file only. They are not independent biological replication, protein measurements, cEDS results, or evidence of therapeutic benefit. A broader, prespecified analysis needs verified donor identity, controls, library quality, and appropriate normalization. Latrunculin A is a research perturbation, not a proposed therapy.

## Reproduction and terms

- Run `python3 scripts/lincs_fibroblast_metadata.py > lincs-summary.json`. It streams roughly 465 MB of metadata and downloads no expression matrix.
- LINCS signature metadata SHA-256: `1a38d7ea2a804be79804af4a27aff9f2537af8f13d3c8af1fdc1fef780f40201`. The count is specific to this beta file.
- Download the GSE305928 count file above. Its compressed SHA-256 is `15909f4f51cbd71d81f7d58c9a23d4430f87384230c279c5543b9c5744bb94e8`.
- Run `python3 scripts/inspect_gse305928.py /path/to/GSE305928_readcount.txt.gz` to reproduce the ratios. The recorded run used Python 3.14.5 on 2026-12-02.
- Broad's [policy](https://clue.io/connectopedia/category/Policies) describes redistribution of NIH or publicly funded L1000 data. Verify funding and terms for each release before redistribution.

No expression matrices or count files are redistributed in this repository. A separate AI reviewer independently checked GEO metadata, the count-file hash, and all six ratios. Two full LINCS metadata streams agreed on their hash and counts. This targeted review is not specialist or systematic review.
