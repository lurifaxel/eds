# Issue #131: stiffness-modulated pulmonary fibroblast secretome

## Decision

GSE282384 and its linked proteomics support a bounded, adjacent-model assessment of collagen V responses to substrate stiffness. Both COL5A1 and COL5A2 are directly measured as RNA and protein. The datasets do not test cEDS or functional collagen V rescue. No treatment candidate or priority change follows.

## Dataset inventory and provenance

GEO GSE282384 contains 12 bulk RNA-seq libraries from IMR-90 human pulmonary fibroblasts. GEO titles identify plastic or 2 kPa hydrogel, 100 or 250 nM doxorubicin, and three libraries per factorial cell. All deposited libraries received doxorubicin. No untreated sample is included in this RNA-seq series. GEO supplies a 19,015,680-byte `GSE282384_RAW.tar` archive containing 12 compressed Salmon gene-result tables, not raw sequencing reads. Each table includes Ensembl gene ID, expected count, TPM, and FPKM. [S339]

The article describes a broader experiment with 2, 50 kPa, and plastic substrates. It reports 250 nM doxorubicin for 24 hours, followed by six days for senescence phenotypes. The soluble secretome was collected after a later 24-hour serum-free period. Four independent mass-spectrometry experiments used different instruments, processing versions, and 3–6 biological replicates per condition. The paper integrated results using Fisher-combined P values and mean fold changes. The bulk RNA-seq deposit covers only the 2 kPa and plastic conditions, not the 50 kPa proteomics conditions. [S340]

The linked MassIVE record is MSV000095880 / ProteomeXchange PXD055921. Its official summary identifies DIA quantitative secretome proteomics and a CC0 1.0 dataset license. The summary currently labels the deposit “Partial Public”; file counts and quantification result counts are blank, and its browser file inventory returned no rows. The primary article links 11 supplementary files. The linked publisher supplementary file 8 is a 1,199-row combined MetaVolcano table. Files were inspected transiently for this audit and are not redistributed. The article page states exclusive publishing rights; no separate supplementary-file reuse license was identified. [S340–S342]

The official Ensembl symbol lookup maps COL5A1 to ENSG00000130635 and COL5A2 to ENSG00000204262. Both identifiers occur directly in the GEO gene-result tables. [S336]

## Direct RNA measurements

The script validates all 12 files and directly selects the two verified gene identifiers. It stratifies samples by substrate and doxorubicin dose. It writes the archive checksum and descriptive summaries. Means below summarize Salmon TPM across three GEO libraries per condition. They do not replace a count-based statistical model.

| Dose | Substrate | COL5A1 mean TPM (range) | COL5A2 mean TPM (range) |
|---|---|---:|---:|
| 100 nM | 2 kPa | 6.57 (4.66–8.28) | 11.98 (9.85–15.04) |
| 100 nM | Plastic | 11.59 (9.22–14.54) | 31.35 (25.32–41.58) |
| 250 nM | 2 kPa | 8.49 (4.92–11.71) | 6.16 (5.51–6.81) |
| 250 nM | Plastic | 14.77 (12.30–17.95) | 19.52 (13.14–30.45) |

These observed values show direct transcript detection under all four deposited conditions. With three libraries per condition and no verified donor pairing, no inferential model was fitted for this audit. Doxorubicin dose must be matched in any substrate comparison. The differences cannot be attributed to cEDS or interpreted as restoration.

## Direct protein measurements

The linked article’s supplementary file 8 directly identifies COL5A1 and COL5A2 in the combined secretome proteomics table. For senescent IMR-90 cells on plastic versus 2 kPa, the table reports mean MetaFC values of 2.0175 for COL5A1 and 2.8933 for COL5A2. Adjusted P values are 3.08×10⁻²⁵ and 1.65×10⁻¹¹. The positive direction is plastic relative to 2 kPa. MetaFC averages per-experiment log2 fold changes, while Fisher’s method combines P values without encoding effect direction. [S340; S343; S345]

Run-level results conflict for COL5A1. Experiment 1 reports a positive average log2 ratio of 2.6561, but q=0.0779. Experiment 2 reports +5.4600, while experiment 4 reports +0.9069. Experiment 3 reports the opposite direction, −0.9552, with q=0.00472. Thus, the combined significant result does not mean every MS experiment agreed. COL5A2 is positive in experiments 2–4; its experiment 3 q-value is 0.1677. Experiment 1 does not list COL5A2 in its reported table, which is not evidence of a zero measurement. [S340; S343; S344]

The article describes label-free DIA mass spectrometry on soluble conditioned-medium proteins. The protein result therefore supports direct detection and relative abundance in the measured secretome. It does not show intact collagen V trimers, cell-associated or insoluble matrix collagen, fibril incorporation, mechanics, wound healing, or clinical benefit. It also does not establish that increased secreted alpha-chain abundance yields correctly assembled functional collagen V. [S340]

## Interpretation and limitations

- **Established dataset facts:** the RNA tables directly quantify both genes; the supplementary proteomics table directly reports both proteins.
- **Experimental observations:** both RNA means and integrated secretome protein MetaVolcano effects are higher on plastic than on 2 kPa in this doxorubicin-induced senescence context.
- **Not established:** whether stiffness caused these changes independently of culture adaptation. It is also unknown whether they occur in skin or tendon fibroblasts. Benefit in cEDS is untested.
- **Genotype:** IMR-90 is not a genotype-defined cEDS model. COL5A1 haploinsufficiency and dominant-negative variants are not distinguished.
- **Metadata:** GEO sample labels show three libraries per cell, but independent donors and replicate structure were not established from the records reviewed.
- **Confounding:** dose differs between 100 and 250 nM groups, and all RNA libraries received doxorubicin. Only dose-matched substrate contrasts are meaningful.
- **Proteomics:** four MS experiments differed in instrument, software version, replicate structure, statistical testing, and normalization. Experiment 3 used an unpaired test, while the other cited analyses used paired tests. COL5A1 changed direction in experiment 3. The meta-analysis provides no heterogeneity estimate or harmonized donor-level effect.
- **Availability:** the published supplement provides a usable combined table although the MassIVE file browser currently exposes no dataset files. Raw spectra and per-sample protein quantifications were not acquired or reanalyzed.
- **Reuse:** the MassIVE dataset page explicitly identifies CC0. The GEO record did not show a separate file-level license during this audit. The publisher page identifies exclusive article rights. No source files are redistributed here.

## Reproducibility and review

Run the descriptive RNA audit and its offline tests:

```sh
python scripts/audit_gse282384_collagen_v.py
python -m unittest tests.test_audit_gse282384_collagen_v -v
```

The generated JSON records the retrieval timestamp, archive size, SHA-256, direct target identifiers, per-condition observed values, and limitations. The count archive is not committed. The source supplementary file was inspected transiently and is not committed; its URL, byte length, checksum, and reported target rows are recorded. Independent review confirmed the RNA extraction, target rows, MetaVolcano directions, and statistical interpretation. It also found the opposite COL5A1 result in experiment 3, which is included above.

## Disposition and next tasks

Close #131 as a bounded dataset feasibility audit after the independent protein-table review. Retain the study as adjacent T01/T03 mechanobiology evidence. Do not create a new candidate or experiment issue. Existing blocked cell and assay issues cover validation dependencies. A useful next study needs genotype-defined COL5A1-haploinsufficient and dominant-negative cEDS fibroblasts. It also needs dose-matched vehicle controls and direct secreted and matrix-associated collagen V measurements. Assembly or fibril-function outcomes are required. Existing experimental issues remain blocked until their prerequisites are independently satisfied.
