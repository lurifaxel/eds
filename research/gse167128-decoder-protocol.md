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
- Confirm the exact model gene vocabulary and a versioned GRCh37 Ensembl-to-symbol mapping. Verify direct COL5A1 and COL5A2 inclusion before fitting.
- Reconstruct CellGemma decoder and token details from the official inference guide and technical report. Label any assay-specific adaptation as such.
- Compare the training-only mean-shift, rank-to-effect and regularized baselines with a capacity-limited decoder. Evaluate COL5A1/2, preselected ECM/stress genes and transcriptome-wide reconstruction on locked validation/test conditions.
- Save parameters, preprocessing state, predictions, metrics, environment, input hashes, resource use, and model artifact checksums so failures do not require refitting completed stages.

## Blocking requirements

The downloaded GSE count matrix has Ensembl gene identifiers, while the decoder operates on model gene symbols. No mapped assay-wide vocabulary has yet been verified for this analysis. Do not infer missing genes as zero or fit until an authoritative, licensed, versioned mapping and overlap report are available. Also report effective sample size as 55 intervention conditions from one non-cEDS donor-derived line, not as 156 independent biological replicates.
