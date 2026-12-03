# GSE167128 perturbation screen for collagen V RNA

Status: first-pass exploratory RNA analysis complete; independent AI review complete. This dataset is not a cEDS model.

## Verified design and data

[GSE167128](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE167128) is a human RNAtag-seq perturbation panel linked to [Mellis et al. 2021](https://pubmed.ncbi.nlm.nih.gov/34352221/), although GEO's citation field still says no citation is linked. The paper's public analysis release is [P3_public_analysis v1.0](https://zenodo.org/records/5068731).

The GEO series contains 18 submitted samples. Its processed matrix and metadata describe 576 demultiplexed wells. There are 75 compound conditions, each tested in triplicate in GM00942 dermal fibroblasts and genetically matched induced cardiac myocytes. The series also includes 59 DMSO controls per cell type and four HeLa controls. The 75 conditions comprise 50 single compounds and 25 combinations. This assessment uses 284 GM00942 wells: 225 treatment wells and 59 vehicle wells. The fibroblasts are one donor-derived line, not cEDS cells or independent donors.

The public processed matrix contains integer HTSeq gene counts. GEO metadata say reads were aligned to hg19 with STAR 2.5.2a and counted with HTSeq 0.6.1, union mode, unstranded. [COL5A1 and COL5A2 Ensembl identifiers](https://grch37.rest.ensembl.org/lookup/id/ENSG00000130635?content-type=application/json) [and](https://grch37.rest.ensembl.org/lookup/id/ENSG00000204262?content-type=application/json) were checked against Ensembl GRCh37. Both genes are directly measured in these counts, not inferred from landmark genes.

Treatment is for 96 hours at one compound-specific dose, generally 100 times a median IC50; compounds in pairs were given at 10 times their reported median IC50. The vehicle fraction is reported as 0.28% DMSO. No dose-response or cEDS-specific response is available. The publication reports image-based morphology and apparent-death observations, not a standardized viability assay.

## Provenance and data checks

The acquisition script records source URLs, UTC retrieval times, SHA-256 hashes, and sample/gene validation in `data/geo/GSE167128/manifest.json`. The original compressed inputs remain ignored by Git. The public count matrix contains one physical line break splitting a single zero-count gene row. The script repairs that row in a derived analysis matrix and records the transformation and hash; original bytes remain unchanged.

The sample metadata confirm 3 submitted wells per condition. However, each compound or combination occurs in only one treatment run; DMSO controls are distributed across three runs. This prevents a model from separating treatment effects from between-run effects across repeated compound runs. The primary analysis therefore compares each treatment with DMSO wells from the same run. A pooled-control result is sensitivity analysis only.

The published analysis pipeline applies a `totalCounts > 700,000` sample gate and uses DESeq2. The current analysis applies this same gate and reports every lost sample. Reported `manualInclude` image ratings are retained as context. Missing ratings are not treated as failures; image ratings are not validated viability measures.

Applying that threshold to GEO's metadata retains 163 of 225 treatment wells and all 59 fibroblast vehicle controls. Forty-six of 75 conditions retain all three treatment replicates; nine retain two, seven retain one, and thirteen retain none. Conditions with fewer than two passing treatment wells cannot support the prespecified replicated comparison. Zero passing wells are classified as unevaluable, not negative.

The analysis plan was written before inspecting COL5A1 or COL5A2 expression results. It prespecifies the model, primary collagen outcomes, 150-test multiplicity correction, effect-size screen threshold, contextual gene panel, and stop rules in [the plan](gse167128-analysis-plan.md). The results must be interpreted as RNA changes only. They do not establish protein abundance, chain stoichiometry, assembly, secretion, deposition, matrix function, or therapeutic effect.

## First-pass analysis results

The primary analysis used raw integer counts and the original `totalCounts > 700,000` gate. It applied the planned `rowSums(counts) > 1` gene filter. Run-specific DESeq2 models used `~ condition`. Each treatment was compared with same-run DMSO. Benjamini-Hochberg adjustment covered all 150 COL5A1/COL5A2 condition tests. Provisional flags used the prespecified 1.5-fold threshold and three-of-three replicate direction rule.

The gate retained 163 of 225 treatment wells and all 59 vehicle wells. Of 75 conditions, 46 retained three treatment wells, nine retained two, seven retained one, and 13 retained none. One-replicate conditions were excluded from fitted contrasts and are reported as unevaluable. Replicate-value extraction intersects treatment identifiers with the normalized model columns, preventing singleton groups from indexing samples absent from the model.

The primary screen returned 17 provisional gene-condition RNA flags across 11 conditions. A post hoc run-specific `~ poolID + condition` sensitivity model retained 16 flags. It used the same 1.5-fold threshold, 150-test BH adjustment, and three-replicate direction rule. It introduced no additional flags. The only non-retained primary flag was `pair_24`/COL5A2. Its pool-adjusted estimate remained negative (`log2 fold change = -0.5846`; adjusted `p = 6.14e-10`). It narrowly missed the prespecified threshold (`log2(1.5) = 0.5850`). This is not a direction reversal or evidence of no effect.

The pool models were full rank in all three runs (21/21, 19/19, and 24/24). Same-pool DMSO controls were present in each modeled pool. Same-pool replicate deltas were checked against model direction. This adjustment is post hoc and only addresses measured pool effects. It does not create independent run or donor replication, remove unmeasured confounding, or establish that treated wells remained viable. The sequencing-depth gate may preferentially exclude toxic or strongly perturbing conditions.

These are gene-condition flags, not independent drug confirmations or a treatment shortlist. The conditions combine 50 single agents and 25 combinations; a combination cannot be attributed to either component. The panel uses one non-cEDS donor-derived line at a single study-selected dose and 96-hour exposure. No protein, chain stoichiometry, assembly, secretion, deposition, matrix mechanics, wound function, or clinical outcome was measured. Increased RNA must not be described as functional collagen V restoration.

An independent AI reviewer joined the primary and sensitivity tables. It recalculated the 150-test adjustments and all 110 analyzed same-pool delta sets. It checked model ranks, singleton handling, and recorded input hashes. It found no material calculation error. It did not independently refit DESeq2 because that package was unavailable in its default R library. Qualified human specialist review remains pending before any efficacy claim or experiment.

## Reproducibility and outputs

The committed outputs in `gse167128-results/` include primary and pool-sensitivity tables, run summaries, normalized replicate values, and an exclusion manifest. They also include session information and a primary-results provenance sidecar. RDS fit and contrast caches are ignored by Git. Cache keys include input and script hashes plus the DESeq2 version. Models, contrasts, and per-run progress are persisted. Failed runs can resume without repeating completed fits or contrasts. The pool script checks the primary sidecar and fitted-model cache before using primary results.

```sh
R_LIBS_USER=/path/to/r-library Rscript scripts/analyze_gse167128.R data/geo/GSE167128 research/gse167128-results
R_LIBS_USER=/path/to/r-library Rscript scripts/analyze_gse167128_pool_sensitivity.R data/geo/GSE167128 research/gse167128-results
```

Both runs used R 4.2.2, Bioconductor 3.16, and DESeq2 1.38.3. See the output session-information files and [the analysis plan](gse167128-analysis-plan.md). The Python repository suite ran 33 tests. Thirty-one passed. Two existing registry assertions failed on text casing and duplicate source URLs. Neither failure concerns these analysis scripts.

## Initial feasibility conclusion

GSE167128 is feasible for a bounded, single-line fibroblast RNA perturbation screen. It directly measures both collagen V genes and includes same-run DMSO controls. It cannot independently validate donor-level effects, determine cEDS relevance, or show functional collagen V restoration. Several perturbations may fail the study's original sequencing-depth gate; those conditions must be reported as unevaluable rather than negative.

## Reproducibility

Run `python3 scripts/fetch_gse167128.py` to acquire and validate the files. The R package is required for analysis. Acquisition and structural checks use only the Python standard library. Source counts remain ignored. Derived results and provenance are committed. No candidate advances on RNA evidence alone.
