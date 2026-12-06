# Issue #140: GSE266914 MMP14 and fibroblast survival audit

**Status:** Stopped before contrasts because sample-to-count mapping is unresolved.
**Retrieved:** 2026-12-06.
**Code:** [`scripts/audit_gse266914_metadata.py`](../scripts/audit_gse266914_metadata.py).
**Outputs:** [`audit.json`](issue-140-results/audit.json) and [`sample-map.csv`](issue-140-results/sample-map.csv).

## Decision

The public records establish four GEO samples, two WT and two Mmp14-null labels. However, the processed count columns use four unrelated aliases. No authoritative crosswalk connects those columns to GSM labels. Therefore genotype contrasts and per-sample target values were not calculated.

The duration is also inconsistent. GSM records specify 24 hours, the GEO series states 40 hours, and Figure 5 in the primary paper describes RNA sequencing after 48 hours. The records do not explain this difference.

**Gate result:** blocked pending an explicit count-column-to-GSM crosswalk and a corrected or reconciled harvest time. With two samples per group, any future analysis remains descriptive unless biological independence is established.

## Verified dataset details

GSE266914 profiles primary mouse dermal fibroblasts using Illumina RNA sequencing. The processed file contains 55,426 annotated gene rows and four sample columns. GEO describes the values as RSEM expected gene counts, aligned to GRCm38/mm10.

| GSM | GEO title | GEO genotype | GSM treatment duration |
|---|---|---|---|
| GSM8256429 | WT1 | Control, wild type | 24 hours |
| GSM8256430 | WT2 | Control, wild type | 24 hours |
| GSM8256431 | KO1 | MMP14−/− | 24 hours |
| GSM8256432 | KO2 | MMP14−/− | 24 hours |

The series-level design says “two control and two wild-type samples.” Sample records instead identify two controls and two knockouts. The sample records resolve the intended genotype groups, but not the count-column mapping.

Count columns are `Sample_3856-XJ-1`, `Sample_3856-XJ-5`, `Sample_3856-XJ-3`, and `Sample_3856-XJ-7`. They do not contain GEO sample accessions. SRA run metadata link each GEO sample to an SRA experiment, but do not bridge these four count aliases.

### Additional SRA run-metadata check

On 2026-12-06, I queried the official SRA RunInfo endpoint for each GEO-linked experiment. The records expose the SRA run and repeat the GSM accession in `LibraryName` and `SampleName`. None contains a `Sample_3856-XJ-*` count-column alias. This confirms that the public run metadata do not resolve the count-column crosswalk. No FASTQ or SRA read archive was downloaded.

| GSM | SRA experiment | SRA run | RunInfo library/sample name | Count-table alias present? | RunInfo SHA-256 |
|---|---|---|---|---|---|
| GSM8256429 | SRX24483806 | SRR28927783 | GSM8256429 | No | `8b53f5a6b107a48554ca97e1f27b7a784036617449be22a254b61b63e598521f` |
| GSM8256430 | SRX24483805 | SRR28927784 | GSM8256430 | No | `69140b9a208dd1779409f3ffab4290e4b4c1cf75f9ec0511c025687a2a8d8aea` |
| GSM8256431 | SRX24483804 | SRR28927785 | GSM8256431 | No | `821b1c0fe859dc85408b2c1c5db2397e79261a5e24613573a674d4b342bf5634` |
| GSM8256432 | SRX24483803 | SRR28927786 | GSM8256432 | No | `d8a20da305433ce97970cd5553e7ad5ae4a1110bb09e8b1f31a9f1f38ac82270` |

Reproduce each metadata response at `https://trace.ncbi.nlm.nih.gov/Traces/sra-db-be/runinfo?acc=SRX...`, substituting the experiment accession from the table. The result strengthens the stop decision but does not establish biological independence or resolve exposure duration.

Each GSM has a distinct BioSample and SRA experiment identifier. These identifiers do not establish that the samples came from distinct animals or independent culture preparations. Biological independence remains unverified.

The count table directly annotates all prespecified genes: `Itgb1`, `Mmp14`, `Col5a1`, `Col5a2`, `Col1a1`, `Col1a2`, `Tgfb1`, `Jun`, `Mapk8`, `Mapk9`, `Casp3`, `Bax`, `Bbc3`, and `Ddit3`. Coverage does not resolve which genotype produced each count column.

## Primary-study context

Sabeh et al. studied neonatal mouse dermal fibroblasts and global Mmp14 knockout. The model tests matrix remodeling in cross-linked type I collagen. It is not cEDS, COL5A1 haploinsufficiency, or a dominant-negative COL5A1 variant model.

The paper reports RNA sequencing after 48 hours in 3D collagen, when apoptosis was minimal. It reports nearly 600 differentially expressed transcripts and enrichment involving focal adhesion, PI3K/AKT, cell adhesion, and migration. Those are published study results, not results recalculated here.

The same paper reports reduced β1-integrin activation and FAK/Rho signaling in knockout cells. Constitutively active β1 integrin rescued apoptosis despite continued Mmp14 loss. It also reports increased TGF-β1 and phospho-JNK responses. These are experimental functional results, separate from the unresolved GEO count-column mapping.

## Relation to EDS integrin evidence

The repository’s human EDS fibroblast assessment reports anoikis after αvβ3 blockade in matrix-defective cells. A separate Col5a1 conditional-knockout mouse study reported better wound closure after cilengitide, without measuring fibroblast survival. These models and outcomes do not establish a direct contradiction.

Sabeh et al. tested β1-integrin activation in Mmp14-null mouse fibroblasts. This differs from αvβ3 blockade, cEDS fibroblasts, and Col5a1 haploinsufficiency. It supports measuring cell survival alongside matrix and wound outcomes in any future cEDS-relevant work.

## Reproducibility and provenance

Run from the repository root:

```bash
python scripts/audit_gse266914_metadata.py
python -m unittest tests/test_audit_gse266914_metadata.py
```

The script fetches GEO series/sample records and the processed expected-count table. It records URLs, retrieval time, sizes, and SHA-256 checksums. The count table is inspected in memory. It does not save count values, download sequencing archives, or calculate contrasts when the column crosswalk is missing.

The test suite verifies parsing, direct gene annotation, and the stop condition for unmatched count columns. Three focused tests pass. No laboratory work, cloud execution, or restricted data were used.

An independent AI reviewer confirmed the genotype mapping, duration conflict, count-column mismatch, target coverage, and decision to stop. It found no material error. Qualified biological specialist review was not sought because no treatment or efficacy conclusion was made.

## Sources

- GEO [GSE266914](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE266914), [sample GSM8256432](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM8256432), and [GPL24247](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL24247).
- Sabeh et al., 2024, [primary article](https://pmc.ncbi.nlm.nih.gov/articles/PMC11244150/) and [PubMed record](https://pubmed.ncbi.nlm.nih.gov/38990714/).
- Repository context: [integrin blockade and cell-survival assessment](integrin-blockade-survival-assessment.md).
