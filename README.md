# EDS research initiative

Open, reproducible preclinical research into classical Ehlers-Danlos syndrome, starting with COL5A1 haploinsufficiency. This project does not provide medical advice.

## How the research is organized

The repository combines source and sample audits, reproducible data-acquisition scripts,
prespecified analysis plans, and research reports. Acquisition scripts record provenance and
hashes; downloaded source files stay in ignored data directories. Source datasets are not
included in Git. Analyses are bounded by the available cell types, sample metadata, and study designs.

## Static research atlas

The [EDS Research Atlas](site/dist/index.html) is a standalone, offline-friendly view of the portfolio.
It bundles its styles, scripts, and selected research documents into one HTML file.
Open `site/dist/index.html` directly, or serve it locally with `python3 -m http.server 8000 --directory site/dist`.
Then visit `http://localhost:8000` in a browser. No package installation or network connection is required.
Rebuild it after changing its source documents with `python3 scripts/build_static_atlas.py`.
The source template, styles, and interactions live in `site/src/`; the generated HTML is committed for direct viewing.
External links require a network connection. The GitHub issue queue remains the live source for task state.

Reproduction commands either download inputs locally or require you to place them under ignored
`data/` paths first. Check each workflow below for its required inputs.

## Local-only data

The root `data/` directory is ignored by Git. It holds local inputs and outputs and is not included in repository commits.

- Put GEO downloads in `data/geo/<accession>/` and ArrayExpress or BioStudies files in `data/arrayexpress/<accession>/`.
- Put other issue inputs and local outputs in `data/issue-<number>-<name>/`.
- Put private or unpublished files in `data/private/issue-<number>-<name>/`; keep that directory owner-readable only.
- Copy user-provided files into these directories. Preserve the original and its permissions.
- Keep raw files, workbooks, fitted models, and sample-level values in local storage.
- Keep source links, access dates, checksums, and license notes in the tracked research report or manifest.
- Check a path with `git check-ignore -v data/<path>` before working with it.
- Before committing, review `git diff --cached --name-only`; do not force-add local data.
- Do not upload private or sample-level files to GitHub, CI, cloud jobs, or other services.

For issue #151, store the GSE320602 count matrix and GEO SOFT metadata in
`data/issue-151-tissue-origin/`. Download them from [GEO GSE320602](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE320602).
Then run:

```sh
Rscript scripts/analyze_gse320602_tissue_origin.R \
  data/issue-151-tissue-origin/GSE320602_fb_raw_counts_all_samples.txt.gz \
  data/issue-151-tissue-origin/derived
```

The script writes line-level and library-level outputs only under ignored `data/` paths or outside the checkout.
See the [analysis report](research/issue-151-gse320602-tissue-origin.md) for the frozen checksum and scientific limitations.

For issue #170, obtain the three public GTEx v9 long-read files listed in
[the analysis plan](research/issue-170-analysis-plan.md) and GENCODE v26 annotation.
Store them under ignored `data/issue-170-gtex-transcript-ends/`. Run:

```sh
python3 -m unittest tests/test_gtex_transcript_ends.py -v
python3 scripts/analyze_gtex_transcript_ends.py \
  --data-dir data/issue-170-gtex-transcript-ends \
  --output data/issue-170-gtex-transcript-ends/analysis-aggregate.json
```

The audit verifies count-column order and preserves aggregate outputs locally. Current sample metadata does not establish preparation conditions, so the exploratory counts are not eligible primary evidence. See [the report](research/issue-170-gtex-transcript-ends.md).

Start with [MISSION.md](MISSION.md), [STATUS.md](STATUS.md), [ROADMAP.md](ROADMAP.md), [TRACKS.md](TRACKS.md), and [AGENTS.md](AGENTS.md). Read the [initial assessment](research/initial-assessment.md) before proposing analyses.

## Reproduce the initial acquisition

Requires Python 3.9 or later and network access to NCBI. No third-party packages are needed.

```sh
python3 scripts/fetch_geo.py
python3 -m unittest discover -s tests -v
```

The offline suite also covers optional analysis environments.
Install the relevant pinned requirements in a separate environment for each analysis.
Local integration checks require research inputs and caches.
Set `EDS_RUN_LOCAL_INTEGRATION=1` to include the gated checks.
See [offline validation](research/issue-207-offline-validation.md) for exclusions and prerequisites.
The [#223 validation report](research/issue-223-offline-validation.md) records the tested environment and platform fixes.

The script downloads GEO series and sample records into ignored `data/geo/` and records URLs, retrieval times, sizes, and SHA-256 hashes. Files use content hashes in their names. A failed refresh preserves the previous manifest and referenced files. Sample records can contain expression tables. Downloads may change upstream. Compare their hashes with [the recorded run](research/geo-acquisition-2026-12-02.json).

No cEDS expression-signature analysis or drug ranking has been performed. The TGF-β summary is an adjacent fibroblast perturbation analysis only. See [the protocol](research/analysis-protocol.md) for gates before analysis. No repository-wide license has been selected.

Before public release or redistribution of derived results, review terms for each source dataset.
This includes GEO, BioStudies/ArrayExpress, Ensembl, GTEx, GenCord, Every Cure, and PRIDE sources.
NCBI GEO says it places no restrictions on GEO data use, while submitters may assert rights.
The CC0 notice for the PXD022179 processed workbooks does not establish terms for other PRIDE
records or source materials. Article licenses may not cover associated datasets. Check current
source records and attribution requirements. GTEx requires attribution and a current-data notice
when its data are redistributed. EMBL-EBI terms can vary by resource or record. Confirm whether
committed metadata and derived summaries can be redistributed under each applicable source term.

## Reproduce the PXD022179 processing audit

Run `python3 scripts/summarize_pxd022179.py` to download and extract the CC0 processed workbooks. The script verifies PRIDE checksums and writes [the extraction record](research/pxd022179-processing-audit.json).

This command requires LibreOffice for workbook conversion. It does not download raw mass-spectrometry files or repeat peptide identification.

## Reproduce the GSE152250 TGF-β summary

Run `python3 scripts/analyze_gse152250_tgf_beta.py` to retrieve GEO sample metadata and the processed FPKM matrix. It writes selected values and input hashes to [the extraction record](research/gse152250-tgf-beta-summary.json).

The script maps GEO sample records to matrix barcodes and requires three control and three TGF-β1 samples per cell type and time. It reports medians and descriptive ratios without inferential statistics.

## Reproduce the miR-29 dataset cross-check

Run `python3 scripts/analyze_mir29_datasets.py` to summarize prespecified probes in GSE42613 and GSE18651. The analysis uses processed GEO arrays and platform annotations. It downloads missing files to ignored `data/geo/` and records hashes in [the input manifest](research/mir29-dataset-crosscheck-inputs.json). See [the plan](research/mir29-dataset-crosscheck-plan.md), [results](research/mir29-dataset-crosscheck-results.json), and [limitations](research/mir29-dataset-crosscheck.md). The result is descriptive RNA evidence from non-cEDS cells.

## Reproduce the GSE149917 IL-33 array summary

Run `python3 scripts/analyze_gse149917.py` to summarize prespecified fibroblast probes by cytokine context. It records input hashes and outputs per-sample values and descriptive group summaries. See the [analysis plan](research/gse149917-analysis-plan.md) and [assessment](research/gse149917-assessment.md). Results are preliminary RNA evidence from pooled non-cEDS fibroblasts, not functional collagen rescue.

## Reproduce the GSE251807 secretome-fraction summary

Download the GEO SOFT file and normalized-count table into ignored `data/issue-159-secretome-fractions/`.
Use the official [GSE251807 record](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE251807) for both files.
Run `python3 scripts/analyze_gse251807_secretome.py data/issue-159-secretome-fractions/soft.gz data/issue-159-secretome-fractions/counts.csv.gz data/issue-159-secretome-fractions/summary.json`.
The script validates GEO labels, treatment aliases, batch assignments, and the fixed Ensembl panel. It reports batch-matched descriptive ratios without inferential models.
See the [assessment](research/issue-159-gse251807-secretome-fractions.md) for checksums, sample-unit limitations, and results.

## Reproduce the GSE167128 collagen V perturbation screen

Run `python3 scripts/fetch_gse167128.py` to acquire and validate the GEO count matrix and sample metadata. It records source URLs and SHA-256 hashes in [the acquisition manifest](research/gse167128-acquisition.json), repairs one split physical row in a derived ignored input, and leaves the original bytes intact.

Run `R_LIBS_USER=/path/to/r-library Rscript scripts/analyze_gse167128.R data/geo/GSE167128 research/gse167128-results` with R 4.2.2, Bioconductor 3.16, and DESeq2 1.38.3. See the [prespecified plan](research/gse167128-analysis-plan.md) and [feasibility assessment](research/gse167128-feasibility.md). Comparisons use same-run DMSO controls; pooled controls are a sensitivity analysis because treatment conditions are not repeated across runs. Results are exploratory RNA measurements from one non-cEDS fibroblast line. They do not establish functional collagen V or treatment efficacy.

Run `R_LIBS_USER=/path/to/r-library Rscript scripts/analyze_gse167128_pool_sensitivity.R data/geo/GSE167128 research/gse167128-results` for the post hoc pool-adjusted sensitivity analysis. Committed result tables and the sample manifest are under `research/gse167128-results/`. Fitted models and contrast caches are ignored. The analysis report documents limitations and independent review.

## Reproduce the E-MTAB-15932 NNMT paired analysis

Download the processed count matrix and SDRF from the official [BioStudies record](https://www.ebi.ac.uk/biostudies/arrayexpress/studies/E-MTAB-15932) into `data/arrayexpress/E-MTAB-15932/`. Expected SHA-256 values are recorded in [the analysis report](research/emtab15932-nnmt-paired-response.md). Use R 4.2.2, Bioconductor 3.16, and DESeq2 1.38.3. Run `R_LIBS_USER=/path/to/r-library Rscript scripts/analyze_emtab15932_nnmt_pair.R`. The script verifies source hashes and donor pairing. It fits one donor-blocked contrast and caches the model and contrast. This non-cEDS RNA result does not establish collagen V protein or function.

Run `R_LIBS_USER=/path/to/r-library Rscript scripts/analyze_emtab15932_nnmt_interaction.R` to test the TGF-β-by-siRNA interaction using all four matched conditions per donor. See the [interaction report](research/emtab15932-nnmt-interaction.md). This is one interaction contrast; it does not refit the TGF-only analysis.

## Reproduce the E-MTAB-17206 NNMT inhibitor analysis

Download the processed count matrix and SDRF from the official [BioStudies record](https://www.ebi.ac.uk/biostudies/arrayexpress/studies/E-MTAB-17206) into `data/arrayexpress/E-MTAB-17206/`. Run `R_LIBS_USER=/path/to/r-library Rscript scripts/analyze_emtab17206_nnmt_inhibitor.R` with R 4.2.2, Bioconductor 3.16, and DESeq2 1.38.3. The script verifies source hashes and four healthy source-labeled pairs. It fits one donor-blocked inhibitor-versus-control contrast and caches the model and contrast. See the [analysis report](research/emtab17206-nnmt-inhibitor-response.md). This is non-cEDS RNA evidence, not evidence of functional collagen V or treatment efficacy.

## Audit the GSE317322 II559 dataset

Download the GEO SOFT family file and processed count matrix into `data/geo/GSE317322/`. Run `python3 scripts/audit_gse317322_feasibility.py`. The audit verifies the nine-sample map, direct collagen genes, source hashes, and fractional RSEM values. See the [feasibility report](research/gse317322-ii559-feasibility.md). No inferential contrast was run because transcript-level RSEM estimates and effective lengths are absent.

## Reproduce the ZNF469 collagen selectivity assessment

The [analysis script](scripts/analyze_znf469_selectivity.R) requires five source files under ignored `data/geo/`: processed count tables and GEO SOFT files for GSE290035 and GSE266939, plus the Ensembl release 98 GTF. These inputs are not included in Git. Exact filenames, source URLs, and expected SHA-256 hashes are listed in the script.

Use R 4.2.2, Bioconductor 3.16, and DESeq2 1.38.3. The script computes size factors and descriptive summaries. It fits no differential-expression model because sample independence or controls do not support inference.

```sh
R_LIBS_USER=/path/to/r-library Rscript scripts/analyze_znf469_selectivity.R
python3 -m unittest tests.test_znf469_selectivity -v
```

The report, sample crosswalks, panel mapping, normalized per-sample values, summary table, and source manifest are in [research/issue-144-znf469-selectivity-results/](research/issue-144-znf469-selectivity-results/).

## Copyright and use

Copyright © 2026 Axel Norell. All rights reserved. This repository is shared publicly for viewing and evaluation. No permission is granted to use, copy, modify, distribute, or create derivative works from its contents.
