# Peritoneal tissue: exploratory transcript detection

## Result and decision

The [prespecified comparison](issue-214-peritoneal-prespecification.md) passed its quality rules in all three tissue libraries.
Both COL5A1 and COL5A2 had positive supplied values in both marker proxy groups in every library.
Fibroblast proxy detection was more frequent in the reported summaries.
This nominates both compartments for future measurement.
The evidence does not establish true cell identity, assembled collagen V, repair function or cEDS involvement.

| Proxy group | Gene | Median interval | Full range interval |
| --- | --- | --- | --- |
| Fibroblast | COL5A1 | 30–40% | 10–60% |
| Fibroblast | COL5A2 | 40–50% | 10–60% |
| Mesothelial | COL5A1 | 0–10% | 0–20% |
| Mesothelial | COL5A2 | 0–10% | 0–30% |

Intervals are rounded outward to ten percentage points.
Each library contributes one fraction with equal weight.
This rounding avoids publishing exact library values.
The local output retains exact values for reproducibility.

## Source and controls

[GEO](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE130888) labels GSM3755693 to GSM3755695 as HC rep1 to rep3 from peritoneal tissue.
The [original study](https://pubmed.ncbi.nlm.nih.gov/31167927/) describes three hernia surgery tissue donors.
The other ten libraries are dialysis effluent from short or long term patients.
They were excluded.
The public tissue mapping is shown below.

| GEO label | Library | BioSample | SRA experiment |
| --- | --- | --- | --- |
| HC rep1 | GSM3755693 | SAMN11604935 | SRX5807015 |
| HC rep2 | GSM3755694 | SAMN11604934 | SRX5807016 |
| HC rep3 | GSM3755695 | SAMN11604917 | SRX5807017 |

The tissue library labels agree with the reported donor count.
An independent donor crosswalk and cEDS status were unavailable.
The [published reanalysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC7908046/) identifies fibroblast and mesothelial clusters.
A barcode mapping to those published clusters was not verified.

The script checked feature and barcode dimensions, uniqueness and integer values.
GEO describes normalization and filtering. Integer values alone do not verify raw UMI counts.
The mitochondrial screen uses the fraction of supplied matrix values assigned to mitochondrial genes.
It cannot establish the original mitochondrial UMI fraction or reproduce the authors' quality control.
Positive entries are operational signals in the supplied matrix.
Their relationship to raw transcript counts remains unverified.
All libraries passed the specified cell quality, group size and housekeeping checks.
The marker rules are exploratory and may select particular cell states.
Fibroblast markers include collagen I genes, which can bias selection toward matrix producing cells.
Ambient RNA, doublets, dropout and transitional states remain plausible explanations.
Surgical tissue is a selected reference.
There is no matched skin library or cEDS group in this comparison.
The GTEx skin thresholds cannot be transferred across these assays.

## Reproduction

Use Python 3.13.2 with the versions in `requirements-issue214-peritoneal.txt`.
Run the following from the repository root in an environment with those dependencies.

```sh
python3 scripts/fetch_gse130888_tissue.py
python3 scripts/analyze_gse130888_peritoneum.py --input-dir data/geo/GSE130888 --local-detail data/geo/GSE130888/peritoneal-local-detail.json
python3 -m unittest discover -s tests -p test_issue214_peritoneal.py
```

The [checksum manifest](gse130888-tissue-sha256.txt) pins the nine downloaded files.
The fetch script verifies existing files and downloads missing files from the GEO sample records.
All inputs and exact library outputs remain under ignored `data/`.
The script reports coarse intervals and records no significance test.

## Data terms and review

The [GEO disclaimer](https://www.ncbi.nlm.nih.gov/geo/info/disclaimer.html) states that NCBI places no restrictions on GEO use.
It also warns that submitters may claim rights.
No dataset specific restriction or permission for raw redistribution was identified.
Only coarse nonidentifying summaries and code are included here.
Registry sources S640 to S644 and policy S196 support this report.
Evidence entries E387 and E388 record the source and computation.
Independent AI review reproduced the coarse summaries and checked the source mapping and checksums.
The review identified the unverified matrix scale. The limitations above reflect that finding.
Seven focused tests and six registry tests passed. Qualified scientific review remains useful before further interpretation.
