# Collagen V chain evidence in human peritoneum

## Decision

[Issue #221](https://github.com/lurifaxel/eds/issues/221) follows [the availability assessment](issue-220-protein-availability.md).
The locally copied atlas file supports provisional detection of both chains at protein-group level.
Sequence mapping supports gene-specific assignments within the tested reference.
Neither result establishes native assembly, tissue localization or functional collagen V.
Do not calculate a ratio against the adhesion studies.

## Prespecified checks

[The prespecification](issue-221-prespecification.md) was pushed before target inspection.
The group filter excludes reverse, contaminant and site-only calls.
Each target requires one protein identifier and one matching majority identifier.
The reference comparison treats isoleucine and leucine as indistinguishable.
It checks exact sequence occurrence and annotated gene names.
This comparison does not validate spectra or the original search database.

## Processed results

| Target | Group assignment | Reported unique / razor plus unique | Reported group Q | Reference mapping |
| --- | --- | --- | --- | --- |
| COL5A1 | P20908, one protein, filters clear | 2 / 2 | 0 | Both sequences map to P20908 and only COL5A1 annotations in this reference. Each matches three accessions. |
| COL5A2 | P05997, one protein, filters clear | 2 / 2 | 0 | Both sequences map to P05997 and only COL5A2 annotations in this reference. They match six and eight accessions respectively. |

The file contains sequence strings, peptide IDs, evidence IDs and MS/MS identifiers.
The reported group scores are 4.4224 for COL5A1 and 3.8692 for COL5A2.
These scores are not abundance measures.
A reported zero Q value does not imply zero identification error.
The group counts and reference matches do not establish independently reviewed peptide-spectrum matches.

The UniProt reference proteome query returned release 2026_04.
It contains 263,886 distinct accessions, including unreviewed records.
The matching accessions have the same annotated gene for each target.
This supports gene-level specificity against this reference only.
The original search FASTA, its version, modifications and spectrum-level evidence remain unverified.
The reference may differ from the original search space.
Neither peptide provides evidence of chain association within a native molecule.

## Source and preparation audit

[PRIDE](https://www.ebi.ac.uk/pride/archive/projects/PXD071403) lists a partial CC0 submission.
The [file listing](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD071403/files) contains 48 raw files and one search output.
No separate peptide or evidence table appears in that listing.
The group file includes identifiers but not a complete inspectable spectrum record.
The [atlas](https://pmc.ncbi.nlm.nih.gov/articles/PMC12923890/) describes 43 fixed specimens and five frozen aliquots.
The paper describes separate extraction and digestion.
A verified run-to-preparation and donor crosswalk was not established.
Do not infer preparation from file names or treat frozen aliquots as independent donors.
The aggregate group assignment cannot be attributed separately to fixed or frozen material.

## Measurement comparison

| Approach | What it could support | What it cannot establish alone |
| --- | --- | --- |
| Chain-targeted mass spectrometry | Chain-derived peptides in the recovered fraction if specificity and recovery are validated | Extracellular deposition, intact trimer composition or activity |
| Validated tissue staining | Spatial localization of an accessible chain epitope | Native assembly or absolute abundance |
| Extraction and fractionation | Recovery of matrix-associated material and chain composition in recovered fractions | Complete insoluble recovery or native assembly from denaturing bands |
| Orthogonal native association measurement | Potential evidence for chains within the same intact molecule, if specificity and stoichiometry are demonstrated | Clinical benefit or a validated human assay without qualification |

The [mouse skin study](https://pmc.ncbi.nlm.nih.gov/articles/PMC480903/) used pepsin extraction, salt fractionation and electrophoresis.
It compared wild-type and mutant skin and dermal fibroblasts.
It also assessed chain bands and cross-linked dimers.
Its findings support a compositional interpretation in that model.
Denaturing chain ratios alone cannot prove native heterotrimers in human peritoneum.
Collagen I co-extraction and alternative collagen V or XI assemblies can confound interpretation.

## Requirements for a matched tissue comparison

The [human adhesion study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7426428/) used histology and RNA analysis.
Its collagen staining addressed types I and III.
The [mature adhesion study](https://pubmed.ncbi.nlm.nih.gov/17605037/) reports total collagen and type I/III ratios.
Only its abstract was verified.
Neither provides a matched native collagen V measurement.

A comparison needs documented anatomical layers, injury history, preservation and donor matching.
It needs comparable recovery from insoluble matrix and a record of unrecovered material.
A native claim needs appropriate assembled references, specificity against other collagen assemblies and evidence of within-molecule association.
Controls must address co-extraction, dissociation, blanks, dilution and reproducibility.
A native co-capture signal alone could reflect neighboring molecules in fibrils.
A deposition claim needs an independently validated spatial or matrix-specific measurement.
A qualified assay would distinguish the common two-alpha-1 and one-alpha-2 assembly from alternative assemblies.
It would require evidence of intact molecules and appropriate reference material.
A chain-specific signal or co-capture alone cannot establish that stoichiometry.
No qualified human peritoneal assay meeting these requirements was verified.

## Reproduction and limits

Keep source files under ignored `data/issue-221-protein/`.
The processed file was copied from the preceding local audit.
Its size matches the PRIDE listing.
A repeat direct FTP-host HTTPS download failed.
The local hash does not independently verify the file against PRIDE.
The source listing does not supply a checksum.

Update on 2026-12-29. A fresh HTTPS download from the PRIDE link below matched the recorded SHA-256 and 2,861,440 bytes.
The check used curl and shasum -a 256 on the unmodified download. This verifies file identity only. Spectra remain unchecked.

Download the [processed file](https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/12/PXD071403/proteinGroups.txt) when accessible.
The [UniProt stream](https://rest.uniprot.org/uniprotkb/stream?format=fasta&compressed=true&query=%28proteome%3AUP000005640%29) supplies the reference.
Record the release header before decompressing the reference.
The stream can change across releases.
The audited file hashes are:

- Protein groups: `a8f4090000cbfc5c17919fe312f48a90632403178e16e50ca0d06a52616961f6`
- Reference FASTA: `6f649d9224beabad4285cbed762455367f5d0387c0862bacd7314449c517f417`
- Compressed reference: `934202d376e4f996aed2f7da6f6cf21df628217f7d71ee398cbb5bc31aac7059`

```sh
python3 scripts/audit_pxd071403.py \
  data/issue-221-protein/proteinGroups.txt \
  data/issue-221-protein/human-reference.fasta
python3 -m unittest discover -s tests -p test_audit_pxd071403.py
```

The script reports aggregate assignments without printing peptide sequences or sample values.
Reference sequence matching is not a spectrum reanalysis.
No raw spectra were reprocessed.
No cEDS samples or causal effects were established.

## Next decision

Obtain the original search FASTA and peptide-spectrum evidence for independent identification review.
A separate qualified native assay and matched anatomical specimens are necessary for the assembly comparison.
Until then, retain group-level detection and reference-limited gene specificity.

## Independent review

An independent AI reviewer reproduced the mapping and focused tests.
The reviewer confirmed the mouse precedent and emphasized the local file provenance limitation.
The report and evidence registry retain that limitation.
A qualified proteomics specialist must assess any proposed native assay before use.

## Validation

The three focused audit tests and six registry tests pass.
The full suite ran 573 tests with three failures, 48 errors and 27 skips.
The unchanged main baseline ran 570 tests with the same failing test names.
The local environment lacks dependencies including NumPy and pysam.
The baseline also has existing numerical and backup-test failures.
No new failing test names appeared.
