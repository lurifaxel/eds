# Donor and cell-state feasibility for GSE153929

[Issue #224](https://github.com/lurifaxel/eds/issues/224) follows D148.
The question is whether independent human donor and fibroblast-state assignments are publicly recoverable.

## Gates before target inspection

1. Verify the series, sample records, article methods and supplementary files.
2. Require a public cell barcode to donor mapping with documented demultiplexing and exclusions.
3. Require independently defined state labels or a reproducible state definition without the target genes.
4. Verify the same donors contribute to each compared state and report missingness.
5. Establish reuse terms and distinguish bulk controls from single-cell controls.
6. Stop before target extraction if donor or state mapping cannot be verified.

A pooled library, cell barcodes and figure-level patient colors cannot alone establish independent donors.
If gates pass, prespecify donor-paired comparisons and coverage requirements before examining COL5A1 or COL5A2.
No comparison with #214 across studies is justified by this audit.
