# Issue #168: fibroblast collagen V RNA across healthy wound stages

**Status:** Provisional pending independent critical review.  
**Scope:** Public processed single-cell counts, three healthy donors, descriptive RNA only.

## Finding

Donor-paired pseudobulk CPM ratios for COL5A1 and COL5A2 were lower at day 1 and higher at days 7 and 30. Values are geometric means across three donors, using a 0.5-count pseudocount. Donor-level ratios remain local under `data/issue-168-wound-timing/results/`.

| Stage versus intact skin | COL5A1 geometric mean ratio | Donors higher / lower | COL5A2 geometric mean ratio | Donors higher / lower |
| --- | ---: | ---: | ---: | ---: |
| Day 1, inflammatory | 0.33 | 0 / 3 | 0.58 | 0 / 3 |
| Day 7, proliferative | 2.14 | 3 / 0 | 2.98 | 3 / 0 |
| Day 30, remodeling | 5.40 | 3 / 0 | 7.16 | 3 / 0 |

The prespecified context panel also changed broadly. At day 7, COL1A1, COL3A1, FN1, POSTN, and LUM increased in all donors; DCN and PDGFRA decreased in all donors. Day 30 showed similarly broad matrix changes. This does not support selective collagen V regulation.

Fibroblast fractions among annotated singlet cells fell in all three donors at day 1, differed by donor at day 7, and rose in all three donors at day 30. These are captured-cell fractions, not unbiased tissue composition. Within-fibroblast pseudobulk counts separate the broad fibroblast signal from whole-sample cell proportions, but do not separate fibroblast subtypes or establish per-cell regulation.

The data support keeping both day 7 and day 30 as normal references in later wound studies. Day 7 samples the proliferative phase; day 30 samples remodeling. A cEDS study should measure protein assembly, matrix deposition, architecture, and function at the chosen stages. RNA alone does not establish functional collagen V or repair.

## Sample and data audit

GEO lists twelve samples across three complete donor trajectories. GSM titles and supplementary-file URLs map Donor5 to PWH26, Donor4 to PWH27, and Donor3 to PWH28. The same three `Patient` and `orig.ident` labels in GEO cell metadata independently match those libraries. Each donor has intact skin and wound days 1, 7, and 30. The primary comparison was donor-paired; no cells were treated as independent replicates.

The study enrolled five healthy volunteers, but the public single-cell atlas contains three donors. Wounds were created on the upper buttock; the methods describe three wounds and stage-specific wound-edge biopsies. They do not document serial sampling of one lesion, so pairing is verified at donor level only. The paper identifies day 1, day 7, and day 30 with inflammation, proliferation, and remodeling, respectively. It also notes limited timepoints and anatomical variation as limitations. [Liu et al.](https://doi.org/10.1016/j.stem.2024.11.013)

GEO describes the per-sample ZIP files as gene counts, barcodes, and gene IDs. The matrix header specifies integer coordinate counts; sample records identify Cell Ranger 5.0.1 and GRCh38 with GENCODE 38. Both COL5A1 and COL5A2, plus every frozen context-panel gene, had one feature row in all twelve matrices. [GSE241132](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE241132), [GEO sample record](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM7717088)

All 58,823 annotation rows join to their matching matrix barcode and library. Across the twelve GEO matrices, 65,521 barcodes are listed, 59 more than the paper's 65,462 pre-filter count. The paper reports 58,823 retained cells; the annotation file also contains exactly 58,823 cells. The 6,698 matrix barcodes without published analysis annotations were excluded. The small pre-filter total discrepancy does not affect the fully joined analysis set, but warrants source-version caution.

Raw reads are controlled through EGA accession EGAS50000000571 and were not accessed. Only GEO's public processed matrices and annotations were used. NCBI states that public GEO data have no restrictions on use or distribution, while warning that submitters may assert rights. No file-specific license was shown on the GEO series or sample records. Source data remain local; this report contains aggregate summaries only. [GEO FAQ](https://www.ncbi.nlm.nih.gov/geo/info/faq.html#who_can_use), [GEO disclaimer](https://www.ncbi.nlm.nih.gov/geo/info/disclaimer.html)

## Reproducibility

The fixed panel was frozen before inspecting target results: COL5A1 and COL5A2, plus COL1A1, COL3A1, FN1, POSTN, DCN, LUM, and PDGFRA. Context genes are descriptive checks, not housekeeping normalization genes.

The script retains GEO's `newMainCellTypes == Fibroblast` labels, and `Doublet == Singlet`. For each donor-stage library, it sums raw counts across selected fibroblast cells and divides by all gene counts in those cells. It separately reports fibroblast fractions among annotated singlets. Ratios compare the pseudobulk CPM plus a count-scale pseudocount of 0.5. No p-values, confidence intervals, pooled significance, or additional gene searches were produced.

Run from the repository root with Python 3.9 or later and standard-library modules only:

```sh
python3 scripts/fetch_issue168_wound_data.py
python3 scripts/analyze_issue168_wound_timing.py \
  --metadata data/issue-168-wound-timing/GSE241132_cell_metadata.txt.gz \
  --counts data/issue-168-wound-timing/counts \
  --output data/issue-168-wound-timing/results
python3 -m unittest tests.test_issue168_wound_timing -v
```

The acquisition script downloads twelve per-GSM public count ZIPs, the official GEO filelist, the family SOFT record, and cell metadata. It does not download the full archive or controlled raw reads. It checks GEO file sizes, ZIP CRCs, gzip integrity, and local SHA-256 values. All inputs and sample-level outputs remain under ignored `data/`.

Input file names, byte counts, source URLs, and SHA-256 checksums are recorded in the [acquisition manifest](issue-168-acquisition.json). GEO's filelist reports each count ZIP size; the family SOFT file and annotation hashes identify the retrieved versions. The matching local manifest remains ignored. Access date: 2026-12-11.

## Interpretation and next steps

- **Conclusion:** Descriptive, donor-consistent timing in healthy broad fibroblast labels. The pattern is shared by other matrix genes and does not establish type V selectivity.
- **Research design:** Retain day 7 and day 30 for later genotype-defined studies when feasible. Day 1 is an early inflammatory comparator, not a collagen V restoration endpoint.
- **Therapeutic impact:** No candidate or treatment priority advances. There is no cEDS sample, intervention, protein measurement, assembled collagen V, or tissue function outcome.
- **Limitations:** Three donors; changing cell-state composition; potential biopsy-location differences; donor-level sampling is small; broad fibroblast labels; one normalization approach; no uncertainty estimate; a 59-barcode mismatch between matrix and paper pre-filter totals.
- **Resumption:** Revisit when genotype-defined cEDS wound data or qualified fibroblast and matrix assays become available. Keep #36 and #38 blocked under their existing prerequisites.

Evidence grade: C for an indirect human wound-timing observation. Independent AI critical review reread all twelve matrices and recalculated the 27 fixed-panel ratios and directions. It found no material error; the 59-barcode discrepancy remains unresolved. Qualified wound-healing and laboratory review remains appropriate before experimental stage selection.
