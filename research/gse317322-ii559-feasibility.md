# GSE317322 II559 analysis feasibility

Bounded feasibility assessment for [issue #103](https://github.com/lurifaxel/eds/issues/103). No differential-expression contrast was run.

## Verified dataset and samples

The official [GEO series](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE317322) describes human dermal fibroblasts, line KS25, with three groups. The groups are control, TGF-β1, and TGF-β1 plus II559. Each group has three libraries. The series reports one batch.

The planned comparison contains three TGF-β1 samples and three TGF-β1-plus-II559 samples. It does not estimate an effect without TGF-β1. The series and [primary paper](https://doi.org/10.1016/j.jid.2026.07.037) describe 30 µM II559, a 12-hour pretreatment, and 72 hours of TGF-β1 exposure.

COL5A1 and COL5A2 are direct gene rows with Ensembl IDs ENSG00000130635 and ENSG00000204262. The archived SOFT file maps all nine GEO samples to count-matrix columns. Sample-level target values are preserved in [the feasibility record](gse317322-feasibility.json).

## Why no DESeq2 contrast was run

GEO labels the matrix as gene quantification from RSEM STAR [sample record](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9469263). The matrix contains 78,932 genes and nine samples. Of 710,388 gene-count estimates, 39,671 are fractional.

The processed deposit contains one merged gene-level matrix. It does not include sample-specific transcript estimates or effective lengths. [Bioconductor guidance](https://bioconductor.org/packages/release/bioc/vignettes/tximport/inst/doc/tximport.html) recommends importing RSEM estimates through tximport. This uses estimated counts and effective lengths to account for sample-specific transcript usage. The inspected deposit lacks those required inputs.

Rounding the values and fitting ordinary DESeq2 would change the analysis method. Treating the matrix as raw integer counts would misstate its provenance. Reconstructing missing effective lengths would require unsupported assumptions. Therefore, no p-values, adjusted p-values, or inferential treatment effects are reported.

GEO lists raw sequencing data in SRA, but the linked [BioProject](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1406736) totals about 55 GB. Reprocessing those files would require a verified pipeline and reference. Three libraries per condition from one cell line offer limited decision value. This task does not justify that additional analysis now.

## Interpretation and limitations

The dataset has suitable cell type, direct target coverage, and a relevant TGF-β-plus-inhibitor contrast. It cannot support the prespecified DESeq2 model from the deposited processed matrix. This is a feasibility no-go, not evidence that II559 has no RNA effect.

The samples come from one fibroblast line, not independent donors or cEDS cells. No collagen V protein, assembly, matrix function, or disease outcome was measured here. No candidate ranking or track score changed.

Independent critical review confirmed the sample mapping, hashes, RSEM limitations, and no-go conclusion. It found no material error. No human-access request was made. Reconsider requesting transcript-level RSEM outputs only if this dataset becomes decision-critical.

## Reproducibility and provenance

Run the standard-library audit from the repository root:

```sh
python3 scripts/audit_gse317322_feasibility.py
```

The script verifies the GEO SOFT and matrix hashes, sample mapping, group sizes, direct target IDs, and fractional-value count. It writes the summary to `research/gse317322-feasibility.json`. Source data remain outside Git.

The [source registry](../registries/sources.csv) records the GEO series, count matrix, primary article, and Bioconductor documentation. The GEO listing does not specify a project-level reuse license. No source matrix or raw reads were committed.
