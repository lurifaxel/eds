# GSE167128 assay-matched decoder protocol

Status: split locked before any decoder fitting; preprocessing and model fitting have not started.

## Question and limits

Can measured treatment-response rankings help a lightweight decoder reconstruct bulk dermal fibroblast expression responses? This is an oracle reconstruction test. It does not test whether CellGemma predicts unknown treatment responses and cannot nominate treatments.

## Locked intervention split

The split is recorded in `gse167128-results/gse167128_decoder_split.csv`. It uses seed `20261204`, groups all qualifying replicate wells by run and condition, and stratifies conditions within each treatment run. Eligible groups require at least two wells passing the pre-existing `totalCounts > 700,000` gate. DMSO controls, other cell types, and singleton conditions are excluded.

The script rejects compound identifiers shared between intervention groups. All wells from a condition remain in one partition. The resulting 55 groups and 156 treatment wells are split into 37 train, 7 validation, and 11 test conditions. Run counts are 18, 16, and 21 conditions; training uses 12, 11, and 14, validation 2, 2, and 3, and test 4, 3, and 4, respectively. Test groups remain in the same runs represented in training, so this split estimates within-run intervention generalization, not transport to a new run, donor, or cell model.

Each row contains the SHA-256 of the source sample manifest. Regenerate with:

```sh
python3 scripts/make_gse167128_decoder_split.py \
  research/gse167128-results/gse167128_sample_manifest.csv \
  research/gse167128-results/gse167128_decoder_split.csv
```

Do not change the seed, membership, or grouping after viewing response outcomes. Any methodological change requires a documented decision and a new untouched test set.

## Analysis constraints before fitting

- Reuse the prespecified #73 sample gate and same-run DMSO controls.
- Build targets from raw integer counts normalized to library size and transformed with natural log1p. Do not substitute DESeq2 log2 fold changes.
- Compute any mean-shift baseline using training conditions only. Keep validation and test outcomes out of scaling, ranking thresholds, feature selection, fitting, and tuning.
- Use only directly observed protein-coding genes with a documented symbol mapping. Verify direct COL5A1 and COL5A2 inclusion before fitting.
- Reconstruct CellGemma decoder and token details from the official inference guide and technical report. Label any assay-specific adaptation as such.
- Compare the training-only mean-shift, rank-to-effect and regularized baselines with a capacity-limited decoder. Evaluate COL5A1/2, preselected ECM/stress genes and transcriptome-wide reconstruction on locked validation/test conditions.
- Save parameters, preprocessing state, predictions, metrics, environment, input hashes, resource use, and model artifact checksums so failures do not require refitting completed stages.

## Gene mapping and feature coverage

The count matrix has 63,677 Ensembl identifiers. `scripts/fetch_ensembl_grch37_mapping.py` retrieves mappings from the official [Ensembl GRCh37 REST lookup](https://grch37.rest.ensembl.org/documentation/info/lookup_post), in documented batches of at most 1,000 identifiers. The pinned Ensembl data release is 116 and REST API release is 15.12. The archived GRCh37 service represents hg19 and remains available through the Ensembl stable archive. Source and output SHA-256 values, release, retrieval time, and licensing note are recorded in `gse167128-results/ensembl-grch37-release116.csv.gz.manifest.json`. Ensembl states project-generated data are available without restriction; third-party constraints can still apply.

All 63,677 IDs resolve. Of these, 22,810 rows are protein-coding and map to 20,539 distinct symbols. Duplicate symbols occur because several Ensembl rows share one label. The mapping resolver keeps a single protein-coding row when its symbol is unique. For duplicate labels, it keeps the sole row on a primary chromosome and excludes alternate-contig rows. It excludes 87 symbols with no unique primary-chromosome row, including groups with multiple primary rows. This annotation-only rule avoids selecting mappings from expression outcomes. The resolver is tested.

The pinned CellGemma snapshot's Tahoe control profile lists 19,720 genes. After symbol mapping and ambiguity exclusion, 17,403 overlap that profile, including directly measured COL5A1 and COL5A2. This is coverage against a dataset control profile, not a claim that Tahoe defines the model's complete vocabulary. The Tahoe controls file is external to this repository; its SHA-256 is `3b8508d709bff931693c7b917a8bee043f42a37cd3e4fe1d0d99ded6516dd935`, from model snapshot `6212145e0131d3744171739ea5232afc6aaa7c76`.

The source study does not report the Ensembl annotation release used to create its count matrix. Release 116 is a reproducible mapping reference, but not verified as the original annotation release. A post hoc mapping QC found 23 ambiguous labels with nonzero counts in more than one Ensembl row among the 284 submitted GM00942 wells. The annotation rule excludes all ambiguous labels regardless of expression; no candidate selection or model fitting used these counts. Report the exclusion and old-annotation uncertainty.

The next step is to implement the symbol-resolved raw-count preprocessing and inspect the resulting coverage and train-only baseline. Do not treat missing genes as measured zero. Report effective sample size as 55 intervention conditions from one non-cEDS donor-derived line, not 156 independent biological replicates.
