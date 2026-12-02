# GSE320602: baseline fibroblast transcript measurement

Checked 2026-12-02. This dataset is a baseline coverage resource, not a cEDS or treatment-response study.

## Verified content

[GEO GSE320602](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE320602) contains RNA-seq from three dermal, three oral, and three lung fibroblast cell lines. Each line has two within-line replicate columns, for 18 total libraries. The reviewed records do not establish whether these represent separate culture preparations, separate libraries, or repeat sequencing. GEO sample characteristics identify line and tissue, but do not provide donor-level genotype, age, or sex in those fields. Samples were cultured in serum-free DMEM.

The deposited file [GSE320602_fb_raw_counts_all_samples.txt.gz](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE320nnn/GSE320602/suppl/GSE320602_fb_raw_counts_all_samples.txt.gz) directly measures COL5A1 and COL5A2. Parsed gene rows are ENSG00000130635_COL5A1 and ENSG00000204262_COL5A2. Both have nonzero integer counts in all 18 libraries. Across libraries, COL5A1 counts range from 5,360 to 43,560; COL5A2 ranges from 8,237 to 44,521. These are raw counts and should not be compared as normalized expression or interpreted across genes.

The publication uses three independent fibroblast cell lines per tissue. The two within-line replicates do not count as additional biological lines; preparation independence remains unresolved. GEO matrix columns place tissue and line unevenly across the file, so any future contrast must be built from sample metadata and paired by cell line before aggregation. This study's main question is tissue-specific fibroblast lipid biology in squamous cell carcinoma, not collagen V or EDS.

## Research value and limitations

This dataset confirms that the two collagen genes are directly quantified in a recent human fibroblast RNA-seq dataset and provides useful normal dermal baseline coverage. It can help check assay detectability and tissue-origin effects. It cannot establish donor-to-donor precision from two within-line replicates, cEDS haploinsufficiency, intervention response, functional collagen V assembly, or treatment efficacy.

A small exploratory comparison across the three tissue groups could test whether baseline COL5A1/COL5A2 counts vary by fibroblast origin. It has only three biological lines per group and a study design selected for cancer lipid research. The result would not validate disease or treatment inference. Do not use within-line replicate columns as independent samples. Any such analysis should first preserve the verified sample mapping and original publication's line identity and replicate semantics. Current data are sufficient for exploratory assay-coverage QC, but a tissue comparison remains low-powered and secondary to the cEDS mission.

## Provenance

GEO series and supplementary count matrix accessed 2026-12-02. GEO lists PMID 42045479, Budden et al., *Nature Metabolism* 2026, [doi:10.1038/s42255-026-01514-y](https://doi.org/10.1038/s42255-026-01514-y). NCBI GEO permits bulk access; redistribution rights for source data and annotations should be checked before copying files. No raw data were committed. The initial local inspection used the GEO supplementary integer matrix and SOFT family metadata; no normalization or inferential analysis was performed.

## Decision

Treat GSE320602 as an optional baseline and assay-coverage resource, not a prioritized cEDS perturbation dataset. No issue is warranted for a tissue comparison alone. Revisit only if a defined question needs a normal fibroblast tissue-origin benchmark or the study's processed data support a well-controlled comparison relevant to an already specified experiment.

## Verified replicate pairing

The GEO SOFT sample titles and `cell line` characteristics resolve every count column into an explicit cell-line pair, despite the matrix's tissue-mixed column order. I matched libraries by the GEO line label and replicate number, not adjacent column position.

As a descriptive QC check, I converted each count column to counts per million (CPM), applied log2(CPM + 0.5), and calculated Pearson correlation across all 62,754 gene rows within each paired cell line. The nine correlations ranged from 0.9977 to 0.9990. These high whole-transcript correlations do not prove biological replication or validate a treatment assay.

For the directly measured collagen genes, within-pair log2 differences in normalized CPM ranged from -0.381 to +0.241 for COL5A1 and -0.251 to +0.139 for COL5A2. Oral fibroblast line 2 had the largest pair differences for both genes. With only three lines per tissue, this is a QC observation, not an estimate of donor variation or evidence of tissue-specific biology. The six libraries per tissue must not be treated as six independent biological samples.

The calculation used the GEO supplementary matrix and SOFT metadata downloaded on 2026-12-02. Its compressed matrix SHA-256 is `68506284088fa89fc23bb9bfd78dddfedd918455689f41514d409d2d95fa903b`. Pairing uses line labels and replicate suffixes.

Each count was divided by its library total and multiplied by one million. I applied log2(CPM + 0.5). Pair differences are replicate 2 minus replicate 1. Run `python3 scripts/summarize_gse320602.py /path/to/GSE320602_fb_raw_counts_all_samples.txt.gz` to reproduce them.

No hypothesis test, tissue-level differential analysis, or biological inference was performed. Whole-transcript correlations are descriptive only. They are not sequencing-quality metrics.
