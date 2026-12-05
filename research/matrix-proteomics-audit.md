# Public matrix proteomics and collagen V evidence

Bounded audit for [issue #97](https://github.com/lurifaxel/eds/issues/97), original sources accessed 2026-12-04 and processed-archive follow-up on 2026-12-05. It checks direct COL5A1 and COL5A2 protein evidence for assay planning in [issue #36](https://github.com/lurifaxel/eds/issues/36). It does not repeat the prior PXD010747 cell-lysate analysis.

## PXD015057: human dermis, scar, and keloid

- **Material:** Five normal-skin/scar pairs and seven keloid specimens. Sequential NaCl and GuHCl extracts were analyzed. The SDS cellular fraction was excluded.
- **Provenance:** Supplementary Table S1 identifies paired sample IDs and clinical metadata. PRIDE lists a community SDRF, but its transfer failed with connection refusal.
- **Direct evidence:** Supplementary Tables S2 and S3 report both chains' protein accessions, unique peptides, peptides, PSMs, and sequence coverage. Both chains have reported unique peptides in every group and fraction.
- **Example:** In GuHCl extracts, COL5A1 has 18–24 unique peptides. COL5A2 has 34–38 across groups.
- **Value:** This is the strongest human dermal reference here for chain detectability and extraction-dependent recovery. It also documents paired normal-skin/scar samples.
- **Limits:** Inspected tables provide neither sample-level chain abundance nor peptide sequences. Scar and keloid are not cEDS.
- **Negative result:** COL5A1 and COL5A2 do not appear in the article's Table 1 list of differential-abundance proteins. That table reports selected differences only, so their omission does not show no difference.

## PXD026645: fibroblast-derived 3D matrices

- **Material:** Decellularized matrices came from human dermal fibroblasts, melanoma-associated skin fibroblasts, and two lymph-node fibroblast reticular-cell cultures.
- **Provenance:** The supplement reports three independent experiments per cell source. It does not establish independent donors or provide inspected per-experiment values.
- **Direct evidence:** Appendix Figure S1 reports protein-level Mascot/iBAQ results and mean molar percentages for both chains.
- **Values:** COL5A1 means range from 2.27% to 2.61%. COL5A2 means range from 0.98% to 3.88%.
- **Value:** This supports detectability in fibroblast-derived matrix and provides a matrix-specific reference across cell sources.
- **Limits:** The study is not cEDS or dermis. Peptide sequences were not checked. Relative abundance is not absolute quantity.
- **Access at the original 2026-12-04 audit:** PRIDE listed a 2.22 GB search-output archive. That original assessment did not download it; the bounded 2026-12-05 follow-up is documented below.

## Interpretation for assay qualification

Both projects report protein-level COL5A1 and COL5A2 observations. PXD015057 is the more relevant human dermal reference. PXD026645 adds fibroblast-deposited matrix evidence.

Neither source establishes type V trimer assembly, absolute abundance per tissue area, fibril incorporation, or functional rescue. Peptide-identification counts and relative iBAQ percentages cannot set cEDS thresholds. Neither dataset supports a treatment claim.

For issue #36, use these datasets to inform detectability and extraction planning only. They provide no physical standards or validated assay controls. Quantitative qualification still needs sample-level recovery and precision. It also needs chain-specific validation and an orthogonal assembly or matrix-function endpoint. Keep donor as the biological unit. Do not infer cEDS effects from scar or melanoma-associated matrix.

## Provenance and access

- [PXD015057 project and files](https://www.ebi.ac.uk/pride/archive/projects/PXD015057)
- [PXD015057 primary article](https://doi.org/10.1016/j.mbplus.2019.100016)
- [PXD015057 full text and supplements](https://pmc.ncbi.nlm.nih.gov/articles/PMC7852214/)
- [PXD026645 project record](https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD026645-2)
- [Official PRIDE API project record](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD026645) (license: CC0)
- [Official PRIDE API file inventory](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD026645/files) (the processed `txt.zip` SEARCH file is 2,223,391,428 bytes; its published and observed SHA-1 is `df2bc2ec2392b1912c520543ffe73061c95b155b`)
- [PXD026645 primary article](https://doi.org/10.15252/emmm.201911814)
- [PXD026645 full text and supplements](https://pmc.ncbi.nlm.nih.gov/articles/PMC8819497/)
- Supplementary files were inspected through the official NCBI PMC BioC service. The PXD026645 project record declares CC0. The bounded follow-up downloaded only the SEARCH archive; no raw spectra or restricted materials were downloaded or redistributed.
- The PXD015057 dataset's file-level reuse terms remain unresolved; the current follow-up concerns only PXD026645.

## Limitations and next action

The targeted SEARCH archive contains two COL5A1/COL5A2 protein-group records and 131 peptide records. In `peptides.txt`, MaxQuant marks 59 COL5A1-only and 65 COL5A2-only peptide entries as unique to both protein groups and proteins; seven additional target-containing peptide entries also carry other gene names. This is database-search software output, not independent peptide re-identification. PRIDE project metadata specify the searched human SwissProt subset (release dated 2018-09-19, 20,394 entries) plus contaminants, but that FASTA is not in the inspected `txt.zip`, so sequence uniqueness was not independently recomputed.

**Reproducibility:** The official archive size and SHA-1 were verified before selective extraction; `ZipFile.testzip()` reported no CRC failures. Command: `python3 scripts/extract_pxd026645_proteomics.py --archive data/raw/PXD026645-search-output-txt.zip --file-inventory data/pxd026645-pride-file-inventory.json --output data/pxd026645-col5-target-rows.json`. The archive is git-ignored and not committed. The file-inventory and project-metadata snapshots have SHA-256 `827c6edb0e1de54132707303e9f6e8d9e23e14a8adea81972e9b7401f58013fd` and `7f4b11d0f955505bd31454d5cd2f9dffc3b0f56cd639285d74804472ead55390`. The extracted target artifact SHA-256 is `92ff283d4f8f3f8336efdb1ec8d92cecefd3e568d8ba5629f2325b0f6b9485a2`; script SHA-256 is `cd44d95f37e1ef81c81819faa7dc4e5fd3eee30650ddaaabe7482b13d9e75090`.

The processed tables expose per-run Intensity, LFQ, and iBAQ columns. The official raw-file inventory lists 36 `.raw` files from four described sample labels (Garlau, HSF2, HLF2, HLF5); `summary.txt` contains 54 raw-file labels across six groups. Thirty-six labels match the official inventory. The other 18 belong to GueCla and HLF4, which are present in the search-output tables but absent from the project description and raw-file inventory. Their provenance cannot be resolved from these files. The metadata describes four matrix sources but its processing text mentions triplicate preparations and thrice-injected samples, then separately says duplicate injection. Three preparation labels each carry three run suffixes in the tables. These labels support a run-level map, but do not establish donor identities or independent donors.

These observations improve detectability and extraction planning, but unresolved extra groups and injection/preparation details prevent clean biological-unit attribution. The archive does not provide donor-level inference. The selected records and provenance are persisted in [`data/pxd026645-col5-target-rows.json`](../data/pxd026645-col5-target-rows.json), extracted by [`scripts/extract_pxd026645_proteomics.py`](../scripts/extract_pxd026645_proteomics.py). The source archive itself remains uncommitted.

The public summaries answer the bounded detectability question. They cannot qualify a quantitative assay.

**Next action:** Retain both projects as non-cEDS technical references in issue #36. Use the PXD026645 run-level values only for exploratory analytical planning; do not aggregate runs as donors or compare its six table groups as if their provenance were verified. Request the missing sample crosswalk or original search FASTA only if a future assay decision depends on those details. No outreach, raw-file download, experiment, or candidate prioritization occurred.

## Independent review

**Earlier supplement-only review:** An independent AI critical review found no material error in the reported peptide counts or iBAQ values. It recommended grade C for both indirect cEDS datasets, flagged the Table 1 omission, and cautioned that independent experiments do not establish independent donors. It also clarified that public summaries are not physical assay standards. That review did not inspect spectra or peptide sequences.

**Processed-archive follow-up review:** An independent AI critical review verified the checksum interpretation, selected counts and MaxQuant flags, and the 36/54 file-label reconciliation. It found no material scientific or provenance error after clarifying two stale report statements. Review scope did not include re-running MaxQuant, independently searching peptide sequences, or resolving the GueCla/HLF4 provenance. Qualified specialist review remains pending.
