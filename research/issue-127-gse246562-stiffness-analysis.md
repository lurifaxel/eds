# Issue #127: GSE246562 stiffness analysis

## Decision

GSE246562 supports a bounded, donor-paired RNA analysis. It does not support a cEDS treatment inference.

In normal dermal fibroblasts, both collagen V RNA estimates were modestly lower on 214 kPa than 8 kPa substrates. Their approximate intervals included zero, and genome-wide adjusted P values were 0.9997. No collagen V-specific stiffness response is established.

The secondary keloid estimates were also negative. All three donors showed lower normalized COL5A1 and COL5A2 counts on stiff substrates. Neither target passed genome-wide adjustment. These observations are scar-biology context, not cEDS evidence.

## Dataset and provenance

GEO GSE246562 contains 12 human dermal fibroblast RNA-seq libraries. Three normal donors and three keloid donors each had 24-hour exposure to 8 or 214 kPa collagen-I-coated hydrogels [S337]. GEO labels the supplementary table as raw feature counts and identifies hg19 alignment. The downloaded values are nonnegative integers. The archive and metadata checksums are recorded in `gse246562-acquisition.json`.

The 12 GEO records identify each donor, cell type, and stiffness condition. Each donor has one library at each stiffness. Normal and keloid groups are not paired to each other. The paper uses N1–N3 and K1–K3 labels for RNA-seq; some morphology experiments included a fourth keloid donor. Assay-specific cohort sizes therefore differ [S338].

The count file contains 31,017 rows and 30,954 distinct Ensembl IDs. Fifty-eight IDs appear more than once, spanning 121 rows. The analysis excludes every row for those ambiguous IDs rather than summing potentially overlapping features. The two COL5 genes have one direct, unique Ensembl row each and pass the fixed count filter. Their mapping is not inferred.

The GEO record provides public access but no separate reuse license for its supplementary count file was identified. The count archive is not committed. The article is open access and reports CC BY 4.0 [S338]. No raw sequencing reads were downloaded.

## Prespecified analysis

The primary contrast is normal donor stiff versus soft. Keloid donors are a separate secondary analysis. Separate DESeq2 models use `~ donor + stiffness` and estimate 214 versus 8 kPa. No cross-population pairing or stiffness-by-cell-type interaction is assumed.

The 29-gene panel includes COL5A1/COL5A2, fibrillar collagen and ECM comparators, actomyosin and adhesion markers, mechanotransduction markers, and lysosomal/autophagy markers. The primary contrast and collagen V targets came from issue #127. During detectability QC, raw counts for candidate panel genes were inspected before the full comparator panel was frozen. This protocol deviation makes comparator results exploratory and prevents confirmatory interpretation. The panel is not a validated pathway score. Transcript abundance cannot measure lysosomal flux or exocytosis.

Rows with duplicated Ensembl IDs were excluded. Within each population, features passed when at least two of six libraries had ten or more counts. This retained 12,724 normal and 12,766 keloid genes. DESeq2 1.38.3 used its default Wald test, independent filtering, and Benjamini–Hochberg correction across each population's tested genes. Approximate 95% intervals are estimate ± 1.96 standard errors. With only three donors, these intervals and adjusted P values are imprecise.

The primary paper reports donor heterogeneity, DESeq2 filtering, PC analysis, and a PC5 signature [S338]. This reanalysis instead estimates a prespecified within-donor stiffness contrast. It does not reproduce the paper's PC-selected result and does not use PC5-selected genes to define the panel.

## Results

| Population and target | Log2 fold change, stiff vs soft | Approximate 95% interval | Raw P | Adjusted P | Donor directions |
|---|---:|---:|---:|---:|---|
| Normal COL5A1 | −0.200 | −0.421 to 0.021 | 0.0766 | 0.9997 | 2 lower, 1 higher |
| Normal COL5A2 | −0.196 | −0.436 to 0.044 | 0.1093 | 0.9997 | 3 lower |
| Keloid COL5A1 | −0.277 | −0.487 to −0.066 | 0.0100 | 0.4499 | 3 lower |
| Keloid COL5A2 | −0.296 | −0.509 to −0.082 | 0.0066 | 0.3657 | 3 lower |

The keloid intervals exclude zero under the model's approximate Wald calculation, but both adjusted P values remain above 0.05. These small-sample estimates are exploratory. The primary targets were selected in advance, but raw target values were visible during QC. Interpret all target estimates descriptively. Do not compare significance across the separate populations or infer a differential response.

The direction does not show that softer matrices restore functional collagen V. The experiment measures RNA after an acute substrate change. It does not measure collagen V protein, heterotrimer assembly, fibril incorporation, matrix mechanics, wound healing, or patient outcomes.

## Interpretation and limitations

This is a non-cEDS scar-mechanobiology dataset. It contains no COL5A1 disease variants and cannot distinguish haploinsufficiency from dominant-negative mechanisms. Keloid stiffness and biology do not model cEDS by default.

Each group has only three biological donors. The design has limited power and cannot reliably characterize donor heterogeneity. The analysis used processed counts and hg19-derived identifiers; annotation version details are absent. Excluding duplicated Ensembl IDs avoids arbitrary aggregation but removes some source features. The panel is exploratory and does not support lysosomal function claims.

The paper's RNA-seq cohort has three normal and three keloid donors. Other functional assays use separate endpoints and, in some cases, an additional keloid donor. Donor labels overlap, but outcome replicates and cohorts should not be treated as interchangeable [S338].

## Reproduction

Run from the repository root:

```sh
python scripts/fetch_gse246562.py
R_LIBS_USER=/path/to/R/library Rscript scripts/analyze_gse246562.R
python -m unittest tests.test_fetch_gse246562 tests.test_gse246562_analysis_outputs -v
```

The analysis requires R 4.2.2, Bioconductor 3.16, and DESeq2 1.38.3. It saves one fitted model and one contrast per population under an input- and script-hash-keyed cache. Raw input files remain local and ignored by Git.

## Disposition

Issue #127 is complete as a bounded dataset analysis. No treatment candidate, hypothesis advancement, or track-priority change follows. No new issue is warranted; experimental validation remains covered by blocked issues #36 and #38.

Independent critical review confirmed the sample mapping, model, reported estimates, and caveats. It found the report fit to integrate after the panel-selection disclosure. The publisher DOI is cited for the article’s license and methods. No laboratory work, patient access, external outreach, cloud execution, purchase, or clinical recommendation occurred.

## Output files

- `research/gse246562-acquisition.json`: input URLs, sizes, hashes, sample mapping, and reuse note.
- `research/gse246562-gene-panel.csv`: fixed panel and roles.
- `research/gse246562-results/`: compact result tables, QC, sample map, and run metadata.
- `scripts/fetch_gse246562.py` and `scripts/analyze_gse246562.R`: acquisition validation and analysis.
- `tests/test_fetch_gse246562.py` and `tests/test_gse246562_analysis_outputs.py`: automated checks.

## Sources

- [S337] GEO GSE246562: <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE246562>
- [S338] Ross et al., *Biomechanical Activation of Keloid Fibroblasts Promotes Lysosomal Remodeling and Exocytosis*: <https://doi.org/10.1016/j.jid.2024.04.015>
