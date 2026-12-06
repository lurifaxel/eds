# Issue #138: Oxygen and collagen V expression in fibroblast arrays

**Status:** Bounded, descriptive audit. No therapeutic inference.
**Retrieved:** 2026-12-06.
**Code:** [`scripts/audit_oxygen_collagen.py`](../scripts/audit_oxygen_collagen.py).
**Outputs:** [`sample-map.csv`](issue-138-results/sample-map.csv), [`probe-contrasts.csv`](issue-138-results/probe-contrasts.csv), and [`manifest.json`](issue-138-results/manifest.json).

## Question and prespecified panel

This audit asks whether oxygen-associated processed array data show a consistent COL5A1/COL5A2 RNA response in human dermal fibroblasts. It does not test cEDS or treatment efficacy.

Before interpreting target effects, the analysis panel was set to COL5A1, COL5A2, COL1A1, COL1A2, COL3A1, HIF1A, VEGFA, SLC2A1, and LDHA. Collagens I and III are comparator fibrillar collagens. The final four genes provide contextual hypoxia-response checks, not definitive oxygen sensors.

All available probes for each prespecified symbol were retained. Platform annotations map targets directly. Values are GEO-processed data, not raw-array reprocessing. No inferential tests were run because independent units are absent or unclear.

## Dataset and sample audit

### GSE194296

GEO describes six Agilent GPL21185 profiles from fibroblasts, with three control and three hypoxia samples. The series states 1% oxygen for hypoxia. GEO records give hypoxia durations of 24, 25, and 26 hours. Processed `VALUE` is described as quantile-normalized signal intensity; GEO does not label it log2.

GEO selected probes detected in 100% of values under at least one condition. The estimates therefore reflect this deposited detection filter.

Control and treated samples share sex and age one-to-one: C1/T1 male age 46, C2/T2 female age 41, and C3/T3 female age 57. This supports a possible donor crosswalk, but GEO does not provide donor identifiers or explicitly state pairing. Exposure duration also differs across the three treated specimens. Therefore the output reports sample-level values and unpaired descriptive mean differences only. It does not count these as verified independent donors or fit a paired model.

The associated 2022 systemic sclerosis paper identifies GSE194296 as its fibroblast hypoxia dataset. The paper also reports collagen I, collagen III, TGF-beta, and HIF1-alpha validation, but it does not establish type V collagen function. Its validation captions describe four separate control fibroblast preparations, which do not directly resolve the GEO six-array sample structure.

### GSE60580

GEO describes adult human dermal fibroblasts, ATCC CRL-2352, exposed for one week to 2% or 19% oxygen, with or without 4 ng/mL FGF2. The series explicitly identifies one biological replicate and three technical replicates per condition. We averaged the three arrays within each condition. Each oxygen contrast therefore has one biological observation per condition, not three independent replicates.

The GEO `VALUE` field is log2 normalized intensity. The sample processing includes background correction, median normalization, filtering, and log2 transformation. We use 2% minus 19% within each FGF2 condition. The 2% versus 19% difference is oxygen-context evidence, not a population estimate.

GEO excluded probes with maximum intensity below 100, replaced intensities below 5, log2 transformed values, and retained probes with above-median standard deviation. These results are conditional on that filter. GPL13693 maps two COL1A2 probes, but only one appears in the processed sample tables. All mapped COL5A1 and COL5A2 probes appear in the processed tables.

GEO links PMID 26851891, a PRMT8 study. Kashpur et al. 2013 instead reports GSE48967, a fibroblast FGF2 and culture-surface dataset. Neither publication supports treating GSE60580's technical arrays as independent biological replication. Both are context for interpreting the GEO records, not evidence of cEDS rescue.

## Results

| Dataset and contrast | COL5A1 probe effects | COL5A2 probe effect | Interpretation |
|---|---:|---:|---|
| GSE194296, hypoxia minus control | GPL21185 probes A_33_P3383351: −0.025; A_23_P83818: +0.579; A_33_P3629678: +0.415 normalized-signal units | A_23_P33196: −0.104 normalized-signal units | COL5A1 probes disagree. COL5A2 is slightly lower. Descriptive only. |
| GSE60580, 2% minus 19%, no FGF2 | PH_hs_0025290: +0.369; PH_hs_0049316: +0.513 log2 units | PH_hs_0023462: +1.851 log2 units | Positive array summaries, with one biological replicate per condition. |
| GSE60580, 2% minus 19%, plus FGF2 | PH_hs_0025290: +0.839; PH_hs_0049316: +1.087 log2 units | PH_hs_0023462: +1.099 log2 units | Positive array summaries, with one biological replicate per condition. |

GSE194296 provides no coherent selective COL5A1/COL5A2 response. Its hypoxia context markers are mixed: VEGFA, SLC2A1, and LDHA increase, while HIF1A probes decrease. HIF1A mRNA alone is not treated as a definitive hypoxia control.

GSE60580 shows positive processed-array differences for all reported type V probes in both FGF2 strata. This is a single biological experiment, with technical triplicates averaged. Several array values approach 16, including COL5A1 probes, suggesting possible high-end compression. The source does not document a specific upper-bound clipping step, so this remains a caution, not a correction.

GSE60580 comparator collagen I and III probes also increase in the same descriptive contrasts. The type V pattern is therefore not selective against other fibrillar collagens. GSE194296 likewise shows mixed collagen I/III results and discordant COL5A1 probes.

An independent AI reviewer checked platform mappings, sample and technical-replicate handling, scales, calculations, and interpretation. It reproduced the main conclusions and identified the filtering and missing COL1A2 probe details above. No material calculation error remained. Qualified human specialist review remains pending.

## Conclusion and decision

These datasets support feasibility of direct COL5A1/COL5A2 probe-level retrieval in dermal fibroblast expression data. They do not support a reliable, selective, replicated oxygen effect on collagen V RNA. GSE60580's positive direction is descriptive and has one biological replicate. GSE194296 is small, donor mapping is unresolved, treatment duration varies, and collagen V probe directions disagree.

No expression result establishes collagen V protein abundance, secretion, chain stoichiometry, fibril assembly, matrix mechanics, wound healing, or benefit in cEDS. Hypoxia is a culture-context variable, not a therapeutic candidate from this audit.

**Single highest-value missing evidence:** independent, donor-identified oxygen experiments in dermal fibroblasts, with matched conditions and collagen V protein or matrix endpoints.
This would resolve donor-level reproducibility and RNA-to-function translation.

**Decision:** close the bounded public-data audit as descriptive and no-advance for a selective COL5 mechanism. Do not rank oxygen or FGF2 as a treatment. Reopen only if independent biological replication or a functional collagen V endpoint becomes available.

## Reproducibility and provenance

Run from the repository root:

```bash
python scripts/audit_oxygen_collagen.py
python -m unittest tests/test_audit_oxygen_collagen.py
```

The script fetches GEO sample records and platform annotations, verifies accession identifiers, maps the fixed gene panel, and writes selected processed values and contrasts. SHA-256 values and retrieval times are recorded in the manifest. Source tables are held in memory; no raw archives are downloaded or retained. The committed result files contain only sample metadata and a prespecified target panel.

GEO records were public at access. No separate dataset license was identified on the accession pages. The script does not redistribute raw files or platform tables. Please follow GEO and publication citation guidance when reusing the dataset.

## Sources

- GEO [GSE194296](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE194296) and [GPL21185](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL21185).
- GEO [GSE60580](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE60580) and [GPL13693](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL13693).
- Luo et al., 2022, [hypoxia and systemic sclerosis transcriptome integration](https://pmc.ncbi.nlm.nih.gov/articles/PMC9660309/).
- Hernandez and Dominko, 2016, [PMID 26851891](https://pubmed.ncbi.nlm.nih.gov/26851891/), linked from GSE60580 by GEO.
- Kashpur et al., 2013, [GSE48967](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE48967) and [primary article](https://pmc.ncbi.nlm.nih.gov/articles/PMC3849719/).
- Satyam et al., 2016, [PMID 27506127](https://pubmed.ncbi.nlm.nih.gov/27506127/). This study combined oxygen, serum, and macromolecular crowding and is not an isolated oxygen experiment.
