# GSE167128 perturbation screen for collagen V RNA

Status: exploratory analysis in progress. This dataset is not a cEDS model.

## Verified design and data

[GSE167128](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE167128) is a human RNAtag-seq perturbation panel linked to [Mellis et al. 2021](https://pubmed.ncbi.nlm.nih.gov/34352221/), although GEO's citation field still says no citation is linked. The paper's public analysis release is [P3_public_analysis v1.0](https://zenodo.org/records/5068731).

The GEO design has 576 samples: 75 compound conditions in triplicate in both GM00942 primary dermal fibroblasts and genetically matched induced cardiac myocytes, plus 59 DMSO controls per cell type and four HeLa controls. The 75 conditions comprise 50 single compounds and 25 combinations. This assessment uses only 284 GM00942 samples: 225 treatment wells and 59 vehicle wells. The fibroblasts are one donor-derived line, not cEDS cells or independent donors.

The public processed matrix contains integer HTSeq gene counts. GEO metadata say reads were aligned to hg19 with STAR 2.5.2a and counted with HTSeq 0.6.1, union mode, unstranded. [COL5A1 and COL5A2 Ensembl identifiers](https://grch37.rest.ensembl.org/lookup/id/ENSG00000130635?content-type=application/json) [and](https://grch37.rest.ensembl.org/lookup/id/ENSG00000204262?content-type=application/json) were checked against Ensembl GRCh37. Both genes are directly measured in these counts, not inferred from landmark genes.

Treatment is for 96 hours at one compound-specific dose, generally 100 times a median IC50; compounds in pairs were given at 10 times their reported median IC50. The vehicle fraction is reported as 0.28% DMSO. No dose-response or cEDS-specific response is available. The publication reports image-based morphology and apparent-death observations, not a standardized viability assay.

## Provenance and data checks

The acquisition script records source URLs, UTC retrieval times, SHA-256 hashes, and sample/gene validation in `data/geo/GSE167128/manifest.json`. The original compressed inputs remain ignored by Git. The public count matrix contains one physical line break splitting a single zero-count gene row. The script repairs that row in a derived analysis matrix and records the transformation and hash; original bytes remain unchanged.

The sample metadata confirm 3 submitted wells per condition. However, each compound or combination occurs in only one treatment run; DMSO controls are distributed across three runs. This prevents a model from separating treatment effects from between-run effects across repeated compound runs. The primary analysis therefore compares each treatment with DMSO wells from the same run. A pooled-control result is sensitivity analysis only.

The published analysis pipeline applies a `totalCounts > 700,000` sample gate and uses DESeq2. The current analysis applies this same gate and reports every lost sample. Reported `manualInclude` image ratings are retained as context. Missing ratings are not treated as failures; image ratings are not validated viability measures.

Applying that threshold to GEO's metadata retains 163 of 225 treatment wells and all 59 fibroblast vehicle controls. Forty-six of 75 conditions retain all three treatment replicates; nine retain two, seven retain one, and thirteen retain none. Conditions with fewer than two passing treatment wells cannot support the prespecified replicated comparison. Zero passing wells are classified as unevaluable, not negative.

The analysis plan was written before inspecting COL5A1 or COL5A2 expression results. It prespecifies the model, primary collagen outcomes, 150-test multiplicity correction, effect-size screen threshold, contextual gene panel, and stop rules in [the plan](gse167128-analysis-plan.md). The results must be interpreted as RNA changes only. They do not establish protein abundance, chain stoichiometry, assembly, secretion, deposition, matrix function, or therapeutic effect.

## Initial feasibility conclusion

GSE167128 is feasible for a bounded, single-line fibroblast RNA perturbation screen. It directly measures both collagen V genes and includes same-run DMSO controls. It cannot independently validate donor-level effects, determine cEDS relevance, or show functional collagen V restoration. Several perturbations may fail the study's original sequencing-depth gate; those conditions must be reported as unevaluable rather than negative.

## Reproducibility

Run `python3 scripts/fetch_gse167128.py` to acquire and validate the files. Run the DESeq2 analysis with R 4.2.2, Bioconductor 3.16, and DESeq2 1.38.3:

```sh
R_LIBS_USER=/path/to/r-library Rscript scripts/analyze_gse167128.R data/geo/GSE167128 research/gse167128-results
```

The R package is required for analysis; the acquisition and structural checks use only the Python standard library. The source counts and generated result files are not committed. The report will be updated after analysis and independent review.
