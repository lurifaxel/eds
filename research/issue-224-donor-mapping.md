# GSE153929 donor and state feasibility

[Issue #224](https://github.com/lurifaxel/eds/issues/224) asks whether human adhesion fibroblast comparisons can be resolved by donor.
The [prespecification](issue-224-prespecification.md) was committed before inspecting target expression.

## Decision

The donor-to-hashtag identities are documented, but published cell calls and independent state assignments were not verified.
The available files support a target-blind reconstruction attempt, not a validated donor-paired comparison.
Stop before COL5A1 or COL5A2 extraction. No target expression or collagen conclusion was calculated.

## Source audit

| Resource | Verified observation | Limit |
| --- | --- | --- |
| [GEO series](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE153929) | Describes four human samples and two pooled mouse samples. Lists three GSM records. | Sample counts do not establish independent donors or libraries. |
| [Human pool](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM4658494) | One pooled human accession documents three donors. One has a technical replicate. | No published per-barcode classification or exclusion table was verified. |
| [Foster et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7426428/) | Figure 8 describes three surgical specimens and four expression clusters. Two hashtags represent one donor. | The plotted clusters do not establish target-independent states or provide barcode assignments. |
| [Supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC7426428.1/41467_2020_17883_MOESM1_ESM.pdf) | Table 3 describes three single-cell adhesion specimens. Table 2 describes six bulk adhesion and three bulk control specimens. | The bulk controls cannot serve as healthy single-cell controls. Donor overlap between cohorts was not verified. |
| [Source workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC7426428.1/41467_2020_17883_MOESM6_ESM.xlsx) | Figure 8 sheets cover panels d, e and f. | No barcode-to-cluster table for panels a or b was found. |

The other supplementary tables describe differential expression, not a verified barcode-level state crosswalk.
The article and supplements are available under the article's CC BY terms.
GEO publicly serves the submitted files. No separate dataset license was verified.
The study is not a molecularly confirmed cEDS cohort.

## Hashtag mapping

Four tags cover three donors including one technical repeat. Individual assignments remain local.

The feature identifiers resolve to one-based rows 33540, 33541, 33542 and 33543.
GEO instead lists 33533 for the last row. Use identifiers rather than that inconsistent index.

The human matrix has 30,874 barcodes and 33,558 features.
Its 20 antibody features include ten human and ten mouse hashtag features.
These are not 30,874 verified fibroblasts or independent donors.
The paper describes RNA quality filtering, negative and doublet removal, and HTODemux.
The [versioned Seurat source](https://github.com/satijalab/seurat/blob/v3.1.1/R/preprocessing.R) clarifies the algorithm.
The exact author object, settings and retained barcodes were not recovered.

## Local sensitivity check

The custom check uses only four documented tags, feature-wise CLR, seeded CLARA and negative-binomial background cutoffs.
It is a Seurat-inspired sensitivity check, not a reproduction of the published classifications.
It uses MASS fitting and different clustering settings.
Eight intermediate optimization warnings occurred. Final parameters and likelihoods were finite.

Among all supplied barcodes, the check returned 16,845 negatives, 9,614 single-tag calls and 4,415 multiple-tag calls.
These calls may include technical effects. They do not establish extra donors or biological doublets.
The check ignores unexpected tags and does not apply the authors' RNA quality filters.
Its provisional calls cannot validate donor coverage or published sample membership.

## Stopping rule and next action

No target-independent barcode-level state definition or within-donor coverage was verified.
The figure's four clusters cannot establish independence from the target genes.
No target extraction, healthy-tissue contrast or cross-study abundance ratio was performed.

A future bounded reconstruction needs documented all-tag demultiplexing, RNA quality filters and explicit handling of the technical replicate.
It also needs a target-excluded state definition, stability checks and within-donor coverage before target inspection.
If those checks fail, retain the stop. Even a passing RNA comparison cannot establish native collagen assembly or cEDS causality.
No change to the laboratory or tissue-access blockers follows.

## Reproduce locally

Run from the repository root with Python 3 and R with the recommended packages `cluster` and `MASS`.
The check used R 4.2.2, cluster 2.1.4 and MASS 7.3.58.1.
The archive download requires HTTP range support. Inputs and outputs remain under ignored `data/`.

```sh
python3 -m scripts.fetch_gse153929_sources data/issue-224-metadata
python3 scripts/fetch_gse153929_metadata.py data/issue-224-metadata
python3 scripts/audit_gse153929_metadata.py data/issue-224-metadata
python3 -m scripts.export_gse153929_hto data/issue-224-metadata
Rscript scripts/check_gse153929_hto.R data/issue-224-metadata
python3 -m unittest discover -s tests -p test_audit_gse153929_metadata.py
```

The export parses hashtag entries only. Expression values are skipped before parsing.
The source downloader verifies pinned hashes. The local matrix hash is `2833ce7af624f7b154e0ff856ca5f06b07eadd73230efce81fe0a4c10f08d21f`.
The barcode hash is `89cd8368827d5163ccb4db1432e28bbf26e0dc3bf4e70ae0d3d47fcc675906e5`.
The feature hash is `ea04f2dd7582983e4bc3a5b2bf2b4d5ce5387e9ba723bda1e346892983af493d`.

Independent AI review verified the identifier correction and challenged the sensitivity interpretation.
The limitations above incorporate that review. Expert review remains necessary before biological interpretation.
Registry entries E402 to E404 link the observations to their sources.

## Validation

The local integration suite ran 637 tests with 14 skips and no failures or errors.
The independent AI reviewer confirmed the stop and identified the sensitivity limitations.
