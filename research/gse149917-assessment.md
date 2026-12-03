# GSE149917 IL-33 siRNA array assessment

Issue [#59](https://github.com/lurifaxel/eds/issues/59). Analysis plan was committed before inspecting target values. Independent critical review reproduced all 11 probe differences and found no material errors. It noted that replicate pairing is unclear. This is a descriptive reanalysis, not an independent replication.

## Verified design and sources

GSE149917 is the human dermal fibroblast series associated with Gatti et al. (2021). The GEO series matrix contains 12 HumanHT-12 v4 arrays on GPL10904: three IL33 siRNA and three scrambled-control samples under IFN-γ, and the same counts under IFN-γ plus TGF-β. The series matrix confirms the sample labels and processed expression values. The paper states that normal dermal fibroblasts from at least two donors were pooled. The arrays therefore do not provide independent donor-level replication. Although replicate labels `rep1`–`rep3` align across treatments, GEO does not establish whether those labels indicate matched or blocked samples. The descriptive analysis does not assume pairing.

The primary paper has an unresolved cytokine-exposure timing discrepancy. Its Results describe 24 hours of cytokine activation, while its Gene silencing Methods specify 12 hours of siRNA transfection followed by 12 hours of cytokine exposure before harvest. GEO sample metadata do not resolve which duration applies to these arrays. Do not treat either duration as settled for replication. GEO processing metadata state BeadStudio v2 and quantile normalization. They do not state a log transform. The analysis retains the submitted processed intensity scale and makes no inferential claims.

GPL10904's official SOFT table maps probe IDs to gene symbols. Its CXCL8 feature is labeled `IL8`. NCBI Gene 3576 verifies `IL8` as a synonym for human CXCL8. Both directly measured collagen V genes, COL5A1 and COL5A2, are present. All 11 prespecified panel genes mapped to one platform feature. The result JSON records platform symbols and each sample's values.

Inputs are archived locally under ignored `data/geo/`. The reproducible input manifest records official URLs, byte sizes, and SHA-256 values. Retrieval timestamps are null because those files predated manifest creation and their original retrieval times cannot be recovered.

## Descriptive results

Differences below are siRNA minus scrambled-control arithmetic means, in GEO processed intensity units. Each group has three arrays. They are descriptive and context-specific.

| Feature | IFN-γ | IFN-γ + TGF-β |
| --- | ---: | ---: |
| COL5A1 | +8.13 | +431.48 |
| COL5A2 | -1.92 | +274.25 |
| IL33 | +0.78 | -52.27 |
| COL1A1 | +288.02 | +856.12 |
| COL3A1 | -43.54 | +362.08 |
| TAGLN | +33.24 | +110.25 |
| ACTA2 | -55.98 | +22.33 |
| IL6 | +36.15 | +11.71 |
| CXCL8 (platform symbol `IL8`) | -2.21 | +0.87 |
| CCL7 | +26.97 | -79.80 |
| CCL8 | +59.72 | -130.37 |

COL5A1 and COL5A2 descriptive differences are near zero under IFN-γ alone and positive under the combined cytokine context. Their within-group sample variation is large. IL33 is nearly unchanged under IFN-γ alone and lower in the siRNA group under IFN-γ plus TGF-β, but no significance test or target-engagement threshold was prespecified. Several context markers move in different directions across conditions. These results do not establish a consistent transcriptomic shift across contexts.

The primary paper separately reports qPCR and intracellular protein findings. This array reanalysis does not independently confirm those assays. Raw-scale intensities and three arrays per group make formal effect interpretation inappropriate here. The paper's own differential-expression analysis is not recreated by this targeted descriptive script.

## Interpretation and limits

- This is one experiment using pooled normal fibroblasts, without cEDS genotype or donor-level replication.
- It does not measure allele-specific transcription, correctly assembled collagen V, secretion, deposition, fibril structure, matrix mechanics, wound function, or clinical outcomes.
- Increased COL5A1 signal cannot establish increased functional collagen V.
- Intracellular siRNA depletion cannot be treated as equivalent to extracellular IL-33 neutralization or a drug.
- The cytokine contexts must remain separate; observed directions are mixed and variability is high.
- No compound shortlist or therapeutic ranking follows from these data.

## Reproduction

Run `python3 scripts/analyze_gse149917.py` from the repository root. The script reuses local inputs or downloads missing official GEO files, records hashes, validates sample counts and platform, and writes `gse149917-inputs.json` and `gse149917-results.json`.

## Next steps

1. Preserve this result as preliminary RNA evidence only; do not change candidate or portfolio priorities.
2. Revisit IL-33 only if genotype-confirmed fibroblast experiments include donor-level replication, target engagement, assembled and secreted collagen V, matrix deposition and function, plus fibrosis-related tradeoff endpoints.

No laboratory experiment or patient-facing work was performed. Independent AI critical review is complete; its replicate-pairing caveat is recorded above. Specialist review remains required before experimental prioritization or efficacy claims.
