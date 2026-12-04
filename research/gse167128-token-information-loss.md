# GSE167128 token information-loss assessment

Status: exploratory oracle analysis complete; corrections from independent critical review incorporated; revised review pending.

## Question

How much reconstruction information is lost through per-contrast DEG filtering, signed ranking, and short output lists? Can a short list retain COL5A1 and COL5A2 responses?

This analysis uses measured response residuals to construct oracle lists. It does not test whether CellGemma can predict those lists, and it does not rank treatments.

## Data and methods

The source is public GSE167128, an RNAtag-seq perturbation series. It profiles one non-cEDS GM00942 dermal fibroblast line. The existing intervention split has 37 training, 7 validation, and 11 test conditions across three runs. These conditions are not independent donors.

The analysis reuses saved normalized profiles, the train-only mean shift, the locked split, and DESeq2 contrast caches. It does not refit models or contrasts. Adjusted P values were exported from 55 saved DESeq2 result tables. They were joined to 20,452 unambiguous protein-coding symbols in preprocessing order. The statistics sidecar records every cache checksum.

For each condition, genes with finite within-contrast `padj` below 0.05, 0.10, 0.25, 0.50, or 1.00 were eligible. Genes were ranked by absolute assay residual from the training-only mean-shift baseline. Ties use Ensembl identifier order. Caps of 25, 50, 100, 250, and all eligible genes were applied across both directions. The decoder then ranked genes separately within positive and negative lists.

Official CellGemma documentation describes ranked signed gene outputs. We audited the pinned tokenizer directly. Of 20,452 mapped symbols, 17,426 tokenize as one token and 3,026 require multiple subword tokens. COL5A1 and COL5A2 each tokenize as one symbol token. Signed-list costs depend on token position and symbol; they are not universally two tokens per gene. The three saved 50-token pilot outputs each contained 25 signed entries, with one duplicate. We evaluated gene-entry caps separately from a 50-token budget using summed pinned-tokenizer entry costs. Additivity was verified against those three pilot outputs, not exhaustively across every possible oracle list.

Rank-to-effect and ridge calibrators were fit separately for each threshold and cap. Fitting used training conditions only. Validation and the previously inspected test split are descriptive. The full-information row is the observed response. It is a reconstruction reference, not a prediction method. Outcomes include transcriptome and ECM/stress-panel delta RMSE. They also include mean per-condition Pearson correlation, residual coverage, and collagen-gene inclusion. Per-condition results are retained.

## Results

| Oracle representation | Mean absolute residual coverage, test | Rank-to-effect test delta RMSE | Ridge test delta RMSE | Test conditions listing COL5A1 / COL5A2 |
| --- | ---: | ---: | ---: | ---: |
| `padj < 0.05`, all eligible genes | 6.1% | 0.31334 | 0.31457 | 4 / 5 of 11 |
| `padj < 0.05`, top 25 genes | 0.6% | 0.32503 | 0.32486 | 0 / 0 of 11 |
| `padj < 0.05`, top 50 genes | 1.1% | 0.32330 | 0.32315 | 0 / 0 of 11 |
| `padj < 0.05`, top 100 genes | 1.7% | 0.32119 | 0.32122 | 1 / 1 of 11 |
| `padj < 0.05`, up to 50 summed model-token costs | 0.6% | 0.32528 | 0.32517 | 0 / 0 of 11 |
| `padj < 0.25`, all eligible genes | 13.4% | 0.29526 | 0.29936 | 4 / 6 of 11 |
| `padj < 1.00`, all eligible adjusted P values | 42.2% | 0.25768 | 0.28811 | 9 / 9 of 11 |

For reference, the test mean-shift baseline delta RMSE is 0.32807. The no-change baseline is 0.33338. The full-information reference is zero by construction. These error values are expression-scale descriptors, not statistical significance or biological efficacy.

The uncapped q<0.05 lists cover 6.1% of test residual magnitude on average. A 25-gene cap reduces this to 0.6%. The 50-summed-token-cost budget covers 0.57% on average, uses 37.1 tokens on average, and yields at least one entry in 10 of 11 conditions. One condition is baseline-only because no gene passes q<0.05. Both collagen genes are absent from all 11 budgeted lists. A 100-gene cap lists each gene in one condition. Broader q thresholds increase coverage and oracle reconstruction. They also admit weaker per-contrast estimates. At q<1, some genes remain unavailable because DESeq2 removed rows with total counts at or below one. Other genes have missing adjusted P values after independent filtering. Missing genes are not treated as zero responses.

Across eligible, nonzero test genes, the equal-weight mean of per-condition sign agreement was 99.7% at q<0.05 and 88.4% at q<1. Pooled agreement was 99.55% (4,836/4,858 genes) and 86.56% (67,572/78,066 genes), respectively. The list direction used assay-residual signs, as required by the reconstruction target. The two effect scales remain distinct.

At q<0.05, 27,155 cached rows had adjusted P values. Of these, 25,897 mapped into the selected 20,452-symbol preprocessing universe and matched signed instances. The remaining 1,258 rows were feature-universe exclusions, not zero residuals; no mapped q-significant row had a zero residual.

These are oracle upper-bound diagnostics. Their ranks use measured responses from the same condition being scored. They cannot establish that CellGemma can generate the oracle list, or that a model with a longer output would include either collagen gene. The q thresholds and caps were not selected using these metrics. The 11 test conditions were already inspected during #81, so test results are exploratory and provide no fresh confirmation.

## Interpretation and decision

The analysis separates two bottlenecks. The q<0.05 filter excludes much measured residual magnitude before ranking. Short lists further reduce coverage, including direct collagen-gene entries. Increasing depth improves oracle coverage more consistently than decoder error. The uncapped q<1 oracle performs best among reported rank-based configurations. However, it covers less than half the total absolute residual magnitude. It also includes weaker statistical evidence.

Do not extend generation length or start a broad screen based on this result. CellGemma's generated list remains unvalidated here. The decoder is calibrated on measured oracle rankings. The benchmark also uses a different assay context. A useful next benchmark needs a fresh locked test set and a verified assay-compatible prediction pipeline. No treatment advances. No cEDS or functional collagen conclusion follows.

## Reproducibility and provenance

Run the analysis using the committed cached statistics and existing preprocessing:

```sh
.venv-gse167128/bin/python scripts/analyze_gse167128_token_information.py
```

The locked environment uses Python 3.14.5 and pinned dependencies in `requirements-gse167128.txt`. Create it with:

```sh
python3.14 -m venv .venv-gse167128
.venv-gse167128/bin/python -m pip install -r requirements-gse167128.txt
```

The tokenizer-cost exporter additionally requires the pinned local tokenizer snapshot. The dependency lock was installed and validated in a clean virtual environment.

The script reuses checksum-matched model, prediction, and metrics artifacts. Its sidecar hashes preprocessing, statistics, mapping, analysis and imported helper code, tokenizer, runtime, models, predictions, and metrics. Regenerate the all-gene statistics table without refitting contrasts:

```sh
.venv-gse167128/bin/python scripts/analyze_gse167128_token_information.py --export-cached-stats
```

That extraction requires the 55 local cached primary-contrast RDS files. It reads cached result tables only. It writes cache-file and derived-table checksums alongside the output. Cached contrast hashes are checked against the preprocessing manifest. Fitted model parameters and predictions are saved in reusable NPZ artifacts after analysis completes.

The source analysis used Python 3.14.5, NumPy 2.5.5, R 4.2.2, and DESeq2 1.38.3. CellGemma revision `6212145e0131d3744171739ea5232afc6aaa7c76` produced the pilot outputs. Each case file records its tokenizer checksum.

Focused validation:

```sh
.venv-gse167128/bin/python -m unittest tests.test_analyze_gse167128_token_information tests.test_statistical_gse167128_decoder -v
.venv-gse167128/bin/python -m py_compile scripts/analyze_gse167128_token_information.py scripts/export_gse167128_tokenizer_costs.py
```

Files are under `research/gse167128-results/token-information/`. The source dataset is [GSE167128](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE167128). CellGemma's [inference documentation](https://gemma.ai/models/cellgemma/inference/) describes gene-token encoding, signed ranked outputs, and the two-stage decoder. Its [model card](https://gemma.ai/models/cellgemma/model-card/) describes the training context and limitations.

## Limitations

- One non-cEDS donor-derived cell line, three runs, and 55 conditions; no independent donor validation.
- Test conditions were previously inspected and are exploratory.
- DESeq2 removes genes with total counts at or below one and independently filters some adjusted P values.
- DESeq2 and assay-residual directions agree less at q<1 than q<0.05. The two effect scales must remain distinct.
- Lists are oracle constructs from measured residuals. Model-compatible tokenization does not mean the model can produce these lists.
- Expression-scale residual recovery does not establish collagen protein, fibrillogenesis, matrix function, wound healing, or patient benefit.
- The preprocessed gene symbols use Ensembl GRCh37 release 116 mapping. The source count matrix's original annotation release is undocumented.
- GEO provides public access, but no GSE167128-specific reuse license was found. NCBI warns that submitter rights may apply. Derived statistics are retained; raw counts are not redistributed. See source S192 and policy S241.
- No inferential test was run. Estimates are descriptive, with no uncertainty intervals.

Independent critical review corrected the sign-averaging description, clarified feature-universe exclusions, and requested exact tokenizer accounting. These corrections are incorporated; a second review is pending. Qualified human specialist review remains outstanding.
