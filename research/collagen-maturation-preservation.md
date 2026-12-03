# Collagen V maturation and preservation

Issue [#44](https://github.com/lurifaxel/eds/issues/44). Assessed 2026-12-02. This bounded review is exploratory and not a treatment recommendation.

## Decision

Retain collagen V processing as an assay question. Do not advance ADAMTS14, BMP1, furin, or protease inhibition as cEDS interventions.

Primary studies establish several collagen V cleavage routes. They do not show abnormal processing in COL5A1-haploinsufficient fibroblasts.

In IPF lung fibroblasts, ADAMTS14 loss increased matrix collagen V signal while disrupting cleavage and matrix function. Increased protein alone therefore cannot establish functional restoration.

The relationship is not monotonic. Physiologic processing supports matrix function, while ADAMTS14-associated signaling can promote pulmonary fibrosis in its disease context.

## Verified evidence

| Route | Direct observation | Context and limitation |
| --- | --- | --- |
| N-terminal processing | ADAMTS2 and ADAMTS14 contributed to multiple COL5A1 cleavage sites in mouse skin. COL5A2 N-terminal peptides also showed processing. | Twelve adult mice covered four genotypes in three iTRAQ experiments. This was not a cEDS model. ADAMTS2 deficiency causes the distinct dermatosparaxis EDS subtype. The multiple sites can generate differently sized N-terminal domains. [S100](https://pmc.ncbi.nlm.nih.gov/articles/PMC8017238/) |
| C-terminal processing | BMP1-like enzymes and furin-like convertases processed type V procollagen in recombinant and fibroblast systems. Processing depended on chain and trimer context. | Results differ for α1(V), α2(V), and α3(V) chains. Homotrimer findings cannot be assumed to represent all heterotrimers. [S102](https://pubmed.ncbi.nlm.nih.gov/11358968/) [S103](https://pmc.ncbi.nlm.nih.gov/articles/PMC1904530/) [S104](https://doi.org/10.1074/jbc.M402252200) |
| ADAMTS14 loss | In IPF primary lung fibroblasts, knockout increased deposited COL5A1 and COL5A2 signals despite reduced collagen V transcript. Peptide patterns supported reduced cleavage at two sites. | Cell-derived matrix proteomics used three samples per genotype. Knockout also reduced collagen I and altered collagen I-to-V stoichiometry. Matrix contraction, stiffness, organization, and fibroblast-matrix signaling were impaired. This is not cEDS. [S31](https://pmc.ncbi.nlm.nih.gov/articles/PMC13586800/) |
| ADAMTS14 direction | ADAMTS14-positive fibroblast states were associated with active fibrotic remodeling in IPF. Knockdown reduced profibrotic activation in tested lung fibroblast systems. | Expression associations and perturbation effects do not establish cEDS relevance. Increased processing could carry broad fibrotic effects. Raw study data are available from the authors upon request. [S31](https://pmc.ncbi.nlm.nih.gov/articles/PMC13586800/) |
| Extracellular turnover | A protease isolated from activated rabbit alveolar macrophages degraded native human type V collagen in vitro. | This inflammatory model does not identify a cEDS turnover defect or a selective therapeutic inhibitor. [S105](https://pubmed.ncbi.nlm.nih.gov/6098407/) |

## Reproducible dataset audit

The public [PXD022179](https://www.ebi.ac.uk/pride/archive/projects/PXD022179) project contains mouse skin N-terminomics data. Its PRIDE metadata lists four iTRAQ labels: wild type, Adamts2 knockout, Adamts14 knockout, and double knockout.

The project is marked CC0. The analysis script downloads the three `L1-L4` processed workbooks, checks PRIDE SHA-1 values, records SHA-256 values, and converts them with LibreOffice.

It extracts COL5A1 and COL5A2 rows from the `Full-list` sheet. The script confirms that this sheet matches `Feuil1` before extracting records.

The COL5A1 site `PGMP(435).(436)ANQDTIFEGIGGPR` had reported L1-to-L4 N-terminus ratios of 8.699, 11.142, and 8.016 across the three files. This is the wild-type versus double-knockout comparison. It cannot assign cleavage to either enzyme alone.

The authors' broader comparisons support contributions from both enzymes at multiple sites. The degradome identifies candidate direct and indirect protease or pathway effects. These processed ratios are not mature-collagen percentages or intervention effects.

The extraction does not rerun peptide identification, mass-spectrometry quantification, or CLIPPER. It does not estimate disease effects or combine P values.

Run `python3 scripts/summarize_pxd022179.py` to refresh [the extraction record](pxd022179-processing-audit.json). The record includes source URLs, label mapping, license, checksums, retrieval time, and conversion software.

## Interpretation and contradictions

- Type V collagen processing is multi-site and chain-dependent. A single cleavage marker cannot define functional collagen V.
- ADAMTS14 loss produced more matrix collagen V signal but poorer matrix function in IPF fibroblasts. Protein quantity can diverge from processing quality and function.
- Increasing ADAMTS14 is not a justified rescue direction. The same study links ADAMTS14 activity with profibrotic fibroblast activation in IPF.
- The mouse skin dataset tests protease knockout, not cEDS haploinsufficiency or treatment. The IPF dataset tests lung fibroblasts, not cEDS skin.
- Existing COL5A1-haploinsufficiency studies do not establish a processing defect. Dosage, genotype, transcript, assembly, and function remain distinct measurements.
- The available evidence does not establish that inhibiting collagen V degradation would improve cEDS. Broad turnover inhibition could also disrupt matrix remodeling.

## Hypothesis and falsification

**Exploratory hypothesis H11:** A subset of COL5A1-haploinsufficient cells may produce collagen V with an abnormal processing distribution that limits matrix function.

**Competing explanation:** The primary limitation is reduced chain dosage, while processing remains normal. Protease-associated changes could also reflect secondary cell-state or tissue effects.

**Falsification:** The hypothesis is weakened if genotype-confirmed haploinsufficient cells show normal processing distributions, or if verified processing correction fails to improve assembled collagen, deposition, fibrils, or function.

## Next experiment gate

After #36 qualifies cells and assays, compare processing forms in independent COL5A1-haploinsufficient donors and matched controls. Keep dominant-negative genotypes separate.

Measure α1(V) and α2(V) chain composition, N- and C-propeptide forms, assembly, secretion, deposition, fibril organization, and one prespecified matrix-function endpoint.

Track viability, collagen I-to-V composition, TGFβ signaling, myofibroblast markers, and excess matrix accumulation. Treat donors as biological replicates.

Advance a processing intervention only after a cEDS-relevant processing defect is shown and correction improves functional matrix without adverse remodeling.

Park this route if no qualified assay or genotype-confirmed cells become available. Discontinue a specific direction after adequate target engagement without functional benefit, or unacceptable matrix remodeling.

## Provenance and review

Primary studies and the PRIDE project record were checked directly on 2026-12-02. No raw files were committed. PXD022179 permits CC0 reuse.

The extraction uses Python's standard library and LibreOffice. The executed environment reported Python 3.14.5 and LibreOfficeDev 26.8.0.0.alpha0.

No expression signature analysis, drug ranking, laboratory work, or patient-facing work was performed. Independent critical review is pending. Qualified specialist review remains necessary before experimental protocols or efficacy claims.
