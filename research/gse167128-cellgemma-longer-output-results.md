# GSE167128 CellGemma output-cap pilot results

**Status:** exploratory comparison complete; no confirmatory inference. The test conditions were already inspected in #81, and all three are from one donor-derived non-cEDS cell line.

## Design and execution

The primary comparison uses matched M5 50-token and 80-token generation arms. Both use the same pinned `google/cellgemma-e4b` revision (`6212145e0131d3744171739ea5232afc6aaa7c76`), tokenizer, held-out prompts, controls, decoder, seed 0, sampling enabled, temperature 0.7, explicit MPS, 4-bit weights and BF16 compute. Each condition ran in a fresh process after the original three-case process accumulated MPS allocation and exceeded the 14 GiB stop limit on its third case. The first attempt is preserved separately and was not scored. The isolated retry kept the scientific settings fixed and remained below the same per-case cap.

All six isolated generations completed in generation-only mode before any held-out metrics were evaluated. Each response reached its requested token cap and was marked truncated. The sum of full process runtimes was 48.65 seconds for the 50-token arm and 51.95 seconds for the 80-token arm (100.61 seconds combined). Peak MPS allocations were 13.69 GB and 13.70 GB, respectively; peak process RSS was 8.74 GB and 7.84 GB. After the runs, system memory free was 81% and swap use was 1.71 GiB; continuous system-wide pressure/swap samples were not captured during the isolated generations.

## Results

### Aggregate prediction metrics

Lower RMSE is better; higher Pearson correlation is better. These are averages over the three preselected conditions.

| Decoder / baseline | Mean delta RMSE | Mean Pearson | ECM/stress delta RMSE |
|---|---:|---:|---:|
| No change | 0.272397 | — | 0.309264 |
| Training-only mean shift | 0.274065 | 0.157739 | 0.294986 |
| CellGemma ridge, 50 tokens | 0.274963 | 0.153091 | 0.304427 |
| CellGemma ridge, 80 tokens | 0.275382 | 0.151267 | 0.304486 |
| CellGemma rank-to-effect, 50 tokens | 0.278293 | 0.138834 | 0.393710 |
| CellGemma rank-to-effect, 80 tokens | 0.279781 | 0.134084 | 0.393710 |

The 80-token ridge arm had 0.000419 higher mean delta RMSE than the 50-token arm and 0.001823 lower mean Pearson correlation. ECM/stress RMSE was 0.000058 higher. Both CellGemma ridge arms were slightly worse than the training-only mean-shift baseline on mean delta RMSE, and both were worse than no change. The 80-token arm did not improve the prespecified accuracy metrics.

Per-condition ridge delta RMSE (50 → 80 tokens) was 0.306049 → 0.306576 for RNAtagTest4/d13, 0.272298 → 0.272742 for RNAtagTest5/d37, and 0.246541 → 0.246827 for RNAtagTest6/pair_10. Each difference slightly favored the 50-token arm. Pearson correlation changed from 0.199016 → 0.195202, 0.248865 → 0.245559, and 0.011391 → 0.013042, respectively.

### Token coverage and completeness

| Condition | Unique valid signed genes, 50 → 80 | Unknown signed tokens, 50 → 80 | Direction agreement, 50 → 80 |
|---|---:|---:|---:|
| RNAtagTest4/d13 | 25 → 40 | 0 → 0 | 56.0% → 50.0% |
| RNAtagTest5/d37 | 23 → 36 | 1 → 3 | 56.5% → 58.3% |
| RNAtagTest6/pair_10 | 23 → 33 | 2 → 7 | 65.2% → 66.7% |
| **Total** | **71 → 109** | **3 → 10** | **59.2% → 57.8% weighted** |

Both caps produced zero malformed signed tokens and one duplicate token overall. The longer cap returned 38 more unique valid signed genes (53.5% increase), alongside seven more unknown signed tokens. The raw valid-token occurrence counts were 72 and 110; each arm included one duplicate token, which is counted once in unique-gene coverage. Direction agreement over genes with nonzero observed deltas was similar and slightly lower when weighted across generated genes. Every output was truncated at its cap; therefore COL5A1 and COL5A2 remain `unknown_due_to_truncation` in every condition for both caps. Their decoder fallback values are not interpreted as observed zero change.

## Verdict

**Coverage improved without better accuracy.** The 80-token cap increased the number of unique valid signed genes by about 53.5%, but prediction error and correlation did not improve. This is a descriptive result from three reused test conditions, without statistical inference. All generations were truncated, collagen V response remains unknown, chemical pretraining overlap is unknown, and an RNA prediction is not evidence of functional collagen V, matrix repair, therapeutic efficacy or patient benefit.

## Artifacts

- 50-token M5 generation manifest: `research/gse167128-results/cellgemma-pilot-50token-m5-isolated/generation_manifest.json`
- 50-token M5 metrics: `research/gse167128-results/cellgemma-pilot-50token-m5-isolated/gse167128_cellgemma_pilot_metrics.json`
- 80-token M5 generation manifest: `research/gse167128-results/cellgemma-pilot-80token-m5-isolated/generation_manifest.json`
- 80-token M5 metrics: `research/gse167128-results/cellgemma-pilot-80token-m5-isolated/gse167128_cellgemma_pilot_metrics.json`
- Failed cumulative-allocation attempt retained at `research/gse167128-results/cellgemma-pilot-50token-m5/`; it was not included in the comparison.
