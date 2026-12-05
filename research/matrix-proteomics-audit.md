# Public matrix proteomics and collagen V evidence

Bounded audit for [issue #97](https://github.com/lurifaxel/eds/issues/97), accessed 2026-12-04. It checks direct COL5A1 and COL5A2 protein evidence for assay planning in [issue #36](https://github.com/lurifaxel/eds/issues/36). It does not repeat the prior PXD010747 cell-lysate analysis.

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
- **Access:** PRIDE lists a 2.22 GB search-output archive. It was not downloaded.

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
- [Official PRIDE API file inventory](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD026645/files) (the processed `txt.zip` SEARCH file is 2,223,391,428 bytes; SHA-1 recorded in #97)
- [PXD026645 primary article](https://doi.org/10.15252/emmm.201911814)
- [PXD026645 full text and supplements](https://pmc.ncbi.nlm.nih.gov/articles/PMC8819497/)
- Supplementary files were inspected through the official NCBI PMC BioC service. The PXD026645 project record declares CC0; the targeted SEARCH archive is being downloaded for inspection. No raw mass-spectrometry spectra or restricted materials are being downloaded or redistributed.
- The PXD015057 dataset's file-level reuse terms remain unresolved; the current follow-up concerns only PXD026645.

## Limitations and next action

The audit did not inspect peptide sequences, spectrum-level identifications, or per-sample protein abundance. These omissions prevent peptide uniqueness review and donor-level variance estimation.

The public summaries answer the bounded detectability question. They cannot qualify a quantitative assay.

**Next action:** Retain both projects as non-cEDS technical references in issue #36. Request peptide-level tables only if a future assay decision depends on sequence uniqueness or sample-level variance. No outreach, raw-file download, experiment, or candidate prioritization occurred.

## Independent review

An independent AI critical review found no material error in the reported peptide counts or iBAQ values. It recommended grade C for both indirect cEDS datasets, flagged the Table 1 omission, and cautioned that independent experiments do not establish independent donors. It also clarified that public summaries are not physical assay standards. The review did not inspect spectra or peptide sequences. Qualified specialist review remains pending.
