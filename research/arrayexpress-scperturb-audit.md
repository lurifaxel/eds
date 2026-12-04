# ArrayExpress and scPerturb fibroblast perturbation screen

Bounded audit for [issue #98](https://github.com/lurifaxel/eds/issues/98), accessed 2026-12-04. This is a metadata and processed-data screen, not a systematic review. No decoder or differential-expression model was refit.

## Search and deduplication

The official [BioStudies ArrayExpress API](https://www.ebi.ac.uk/biostudies/RH3R/help) was queried with `"dermal fibroblast"` (129 hits), `"primary dermal fibroblast"` (26), `"skin fibroblast"` (131), and `fibroblast AND perturbation` (17). Search counts and indexing are date-sensitive. These counts are screening aids, not estimates of database coverage.

Candidates were deduplicated against the existing [fibroblast dataset inventory](independent-fibroblast-perturbation-datasets.md) and each other by paper, accessions, and linked run records. E-MTAB-15932, E-MTAB-17206, and E-MTAB-17207 belong to one 2026 study. E-MTAB-9471 and E-MTAB-9472 are a separate hypertrophic-scar study family.

## Ranked candidate studies

| Study and data | Measured design | Benchmark assessment |
|---|---|---|
| [Tosevska et al. 2026](https://doi.org/10.1016/j.ard.2026.10.3163): E-MTAB-15932, E-MTAB-17206, and E-MTAB-17207 | Primary human abdominal dermal fibroblasts. E-MTAB-15932 contains TGF-β and siRNA perturbations. E-MTAB-17206 includes NNMT-inhibitor samples and siRNA conditions. Both COL5A1 and COL5A2 are direct count features in inspected RNA matrices. | Strongest new biological evaluation lead. It uses distinct RNA assays and SSc/healthy contexts, not cEDS. It is not a compatible replacement test set for #87 or #95. Treat model-compound overlap as unknown. |
| [Hypertrophic-scar fibroblast study](https://www.ebi.ac.uk/biostudies/arrayexpress/studies/E-MTAB-9471): E-MTAB-9471 and E-MTAB-9472 | E-MTAB-9471 has three control and three FKBP10-siRNA samples. It directly reports COL5A1 and COL5A2 FPKM values. Sample metadata identify primary fibroblast cultures from hypertrophic scar, but no donor field. | Not suitable for donor-held-out validation. Donor identity, independent biological units, and pairing are unresolved. FPKM values also differ from the raw-count inputs used by the existing decoder analyses. |

## Top candidate: 2026 NNMT study

The paper reports human primary dermal fibroblast experiments and identifies 12 individual labels across its accessions. It also states that experimental `n` refers to independent donors. The data are from systemic sclerosis and healthy controls, not cEDS.

### E-MTAB-15932

BioStudies lists 62 unique source names across 78 assay rows. The SDRF identifies 12 individual labels and abdominal dermal fibroblasts. The processed `siNNMT_TGF_rawCounts.tsv` table contains 62,795 gene rows and four donor-matched TGF-β siControl/siNNMT pairs.

The four TGF-β donor labels are `rep4` through `rep7`. The table also includes the corresponding no-TGF-β conditions. COL5A1 and COL5A2 are directly measured in all 16 sample columns. Their stable Ensembl identifiers are ENSG00000130635 and ENSG00000204262.

### E-MTAB-17206

The SDRF and raw-count matrix contain 32 samples and 63,232 gene rows. Seven NNMT-inhibitor samples map to seven corresponding control samples by source-line identifier. Four pairs are healthy-control fibroblasts; three pairs are SSc fibroblasts.

The protocol identifies inhibitor NCGC00685960 at 5,000 nM for 72 hours. The dataset uses QuantSeq 3′ RNA-seq and reports raw gene counts. COL5A1 and COL5A2 are measured in all 32 columns. This is one compound in one study, not a broad drug-response panel.

The archive SDRF maps seven source IDs to inhibitor/control samples: four labeled healthy and three SSc. The paper reports six donors: four healthy and two SSc. One SSc source ID is unexplained by the published count. Donor status and any exclusion remain unresolved. Do not treat all seven archive pairs as independent donors without reconciliation.

E-MTAB-17206 also includes nine siNNMT and nine siControl libraries. These use another sample set and should not be pooled with the seven inhibitor pairs. E-MTAB-17207 is CUT&RUN data, not an RNA perturbation benchmark.

### Interpretation

The NNMT study is a potentially useful, independently collected human dermal-fibroblast evaluation resource. Its bulk RNA-seq and QuantSeq perturbations differ from GSE167128 RNAtag-seq and LINCS signatures.

Classify it as a separate assay requiring its own calibration. It could support a target-level evaluation after donor mapping and scoring compatibility are resolved. It cannot validate cEDS response or functional collagen V. No new expression model was fit in this screen.

The paper reports that NNMT knockdown attenuated TGFβ-induced COL5A1 expression in healthy dermal fibroblasts (four donors). It lists COL5A1 among suppressed genes but reports no COL5A2 result in the inspected text. This RNA result does not establish collagen V assembly, matrix function, or cEDS relevance. It is a countervailing signal for collagen-restoration rationale, though NNMT may influence fibrosis through other matrix pathways.

## Second candidate: hypertrophic-scar fibroblasts

E-MTAB-9471 reports gene-level FPKM in six sample files: three scrambled-siRNA controls and three FKBP10-siRNA samples. One inspected control file contains COL5A1 at 55.012 FPKM and COL5A2 at 84.9212 FPKM.

The SDRF contains paired-end rows, so 12 rows represent six distinct sample names and six ENA runs. It labels the source as a primary hypertrophic-scar fibroblast cell line. It does not include donor identities or establish whether sample suffixes are paired biological units.

The dataset can support descriptive exploratory checks. It cannot support donor-held-out validation without a sample-to-donor crosswalk. E-MTAB-9472 is a related PCOLCE-siRNA dataset, but its processed values were not inspected.

## scPerturb result

The official scPerturb metadata index lists 44 datasets. Its single-cell studies include no human dermal-fibroblast dataset. The only index row containing “fibroblast” describes lung and breast cancer cell lines, not dermal fibroblasts.

The linked [Zenodo record](https://zenodo.org/records/13350497) is version 1.4, updated 2024-08-26, under CC BY 4.0. Its dataset scope and cell types do not match this screen. No scPerturb expression files were downloaded.

## Other screened lead and access terms

E-MTAB-7360 describes resveratrol and SIRT1-siRNA experiments in two normal human fibroblast cell cultures. Its indexed description does not establish dermal origin or traceable donor units. It was not shortlisted for processed-data inspection.

BioStudies records inspected here did not state project-specific reuse licenses. BioStudies guidance assigns its Terms of Use when a study omits a license. It states no use or redistribution restrictions under those terms. No project data files were committed.

## Decision and next steps

**Go/no-go:** No suitable new assay-matched benchmark was found for the existing decoder tests in #87 or #95. The NNMT study is a high-value separate-assay resource for future target-level evaluation. The hypertrophic-scar data fail donor-provenance criteria. scPerturb adds no relevant dermal dataset.

No track score or candidate priority changed. No decoder was trained or evaluated. No drug ranking, clinical claim, or laboratory experiment was made.

**Actionable follow-up:** Assess donor-paired COL5A1/COL5A2 responses to NNMT inhibition and siRNA. Keep assays and healthy/SSc contexts separate. Resolve the inhibitor donor discrepancy first. Prespecify contrasts, uncertainty, and null interpretation. Treat reduced COL5A1 as potentially adverse for collagen restoration. Do not infer functional collagen V from RNA.

## Data provenance

- E-MTAB-15932 SDRF SHA-256: `c2af6455ba348cb1983cf7ea25e931a5d614781bc5f89b787a5bddbec61c78db`.
- E-MTAB-15932 `siNNMT_TGF_rawCounts.tsv` SHA-256: `34e271f0d9a5bb7ce8d698f2d4183a0f1677da7d8ef4c520e5f6d8733fc81c2e`.
- E-MTAB-17206 SDRF SHA-256: `7e039945e3a79421d426f3f8c31e74e0a0473b1d04d820c54cc05525067db93e`.
- E-MTAB-17206 raw-count matrix SHA-256: `af765a5ae9141171d7760d72e9541e242bab5af5d431011eb7cc94b4f8c85d84`.
- E-MTAB-9471 SDRF SHA-256: `8cf6e736483dfc364c8351f41c09deb41707f7294a9a68eb9a2f6175eac2fffc`.
- E-MTAB-9471 inspected control file SHA-256: `b0b92272ca0f023a7ba1a8891bd6c543234bd60ca192d5c488aa9d776a2c5612`.
- scPerturb metadata CSV SHA-256: `6fdc049b2a57734671f5fb73aefd6208c74bda42ab775eb01ebb248477a7249d`.
- Files were acquired from official BioStudies or scPerturb sources. Hashes identify the inspected versions. Downloaded data remain outside the repository.

## Independent review

An independent critical reviewer checked study deduplication, donor units, target coverage, and benchmark classification. The review identified the paper-reported COL5A1 response, a six-versus-seven donor discrepancy, and one incorrect assay description. Those corrections are incorporated above. Follow-up review found no remaining material issue. The inhibitor source discrepancy remains unresolved in the public records inspected.
