# GSE167128 CellGemma feasibility pilot

Status: frozen before generation; execution records are stored under `research/gse167128-results/cellgemma-pilot/`.

## Question and interpretation

Do CellGemma-generated signed tokens contain useful assay-matched transcriptional response information beyond no-change and the training-only mean-shift baseline in three selected GSE167128 conditions?

This is a software and prediction feasibility exercise in one non-cEDS, donor-derived GM00942 dermal fibroblast line. It is not a cEDS analysis, a therapeutic test, or a fresh confirmatory test. The 11 split test conditions have already informed the #81 oracle analysis. All pilot comparisons will be labeled exploratory.

## Frozen selection and inputs

Select one condition per experiment from the locked `test` partition by the lexicographically first condition name, without reading treated expression values:

| Run | Condition | Perturbation from sample manifest | Concentration | Duration |
| --- | --- | --- | --- | --- |
| RNAtagTest4 | d13 | Lapatinib ditosylate | 1.0 µM | 96 h |
| RNAtagTest5 | d37 | Regorafenib | 1.0 µM | 96 h |
| RNAtagTest6 | pair_10 | JNJ-7706621 + SB-202190 | 0.9 + 7.5 µM | 96 h |

The pair uses the two separate drug blocks prescribed in the pinned model card. The sample manifest supplies names, concentrations and duration. PubChem PUG REST records supply canonical SMILES: lapatinib ditosylate CID 11557040, regorafenib CID 11167602, JNJ-7706621 CID 5330790, and SB-202190 CID 5169. CID 11557040 is a ditosylate monohydrate record; the exact experimental hydrate is unresolved. Retain the sample-manifest product name and expose this identity limitation.

Use the matched same-run DMSO control profile from the saved preprocessing matrix. The source profile is the log1p library-size-normalized mean of qualified controls. The `Mean Global prediction` profile is `max(0, control + mean_delta_global)` from the locked training split. Rank the top 1,000 positive genes for each prompt block. The assay and pinned Tahoe profile share 17,403 directly measured genes. Build `Source` and `Mean Global prediction` sentences from that shared set.

GSE167128 is well-level bulk RNAtag-seq, not single-cell RNA-seq. Adapt the prompt instruction to say “baseline expression profile.” This replaces “single-cell sample.” The instruction change and averaged profile are unvalidated adaptations. Both increase domain-shift uncertainty.

No treated expression, DEGs, treatment ranks, or test residuals enter prompts, normalization, decoder fitting, case selection, or token inference. The 96-hour duration is recorded but omitted from the prompt because the pinned small-molecule format documents drug name, SMILES, and concentration, not duration.

## Model and decoding

- Model: `google/cellgemma-e4b`, pinned revision `6212145e0131d3744171739ea5232afc6aaa7c76`, local cached snapshot only.
- Prompt: the official inference instruction adapted for a bulk expression profile, perturbation blocks, control `Source`, training-derived `Mean Global prediction`, and `Target` marker.
- Generation: seed 0 per case, sampling enabled, temperature 0.7, maximum 50 generated tokens. Stop after three cases, 15 minutes wall time, or MPS allocation above 14 GiB. Never download weights or invoke cloud compute.
- Primary decoder: frozen train-only ridge artifact. Validation mean per-condition delta RMSE was 0.273409 versus 0.273928 for rank-to-effect, 0.276597 for the neural decoder, and 0.276692 for mean shift. The differences are small and provisional. Rank-to-effect is a frozen comparator; no method selection uses test results.
- Parse signs, filter to genes in the assay decoder, preserve output order and duplicates, and require explicit truncation state. Reconstruct predicted profiles with the training-only adapter. A 50-token cap that reaches its limit is incomplete; missing target tokens are unknown, not zero.

## Outcomes and stopping rules

Primary descriptive endpoint: per-condition transcriptome-wide RMSE against the measured treatment profile. Compare no-change, mean-shift, ridge-decoded CellGemma, and rank-decoded CellGemma. Use the saved normalized log1p scale. Average RMSE across the three conditions. Report each condition. Do not make statistical or generalization claims from three conditions.

Secondary diagnostics include per-condition transcriptome Pearson and RMSE, plus prespecified ECM/stress panel RMSE. Report COL5A1 and COL5A2 deltas and token status. Measure signed-token direction agreement against observed nonzero gene deltas. Record valid, unknown and duplicate tokens, generated token count, truncation, runtime and memory.

Stop if the model or tokenizer revision differs, cached files are incomplete, or a prompt cannot be reproduced. Stop if GPU memory exceeds 14 GiB or elapsed time reaches 15 minutes. Do not interpret predictions after a stop. A valid run without a collagen token is not a biological negative. Do not change seeds, prompts, temperatures, cases, decoders, or token limits after viewing outcomes. Changes require a new protocol and independent data.

## Provenance and remaining limits

Record exact prompts and their SHA-256 hashes. Save raw responses, model and tokenizer revision, package versions, seed and generation settings. Record control profile, decoder and preprocessing hashes, predictions, metrics and resource measurements. Store outputs separately from predictions. Inspect metrics only after all three generations finish.

This dataset has one non-cEDS cell line and a within-run intervention split. Chemical exposure overlap with CellGemma fine-tuning is unknown. The lapatinib solid form is unresolved. The model's cell context and 96-hour exposure are not explicitly encoded. CellGemma tokens are predictions, while evaluation uses RNA; neither establishes functional collagen V, matrix repair, therapeutic efficacy, or patient benefit. Independent donor data remain necessary.

## Sources

- Dataset, sample metadata and count matrix: [GSE167128](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE167128), registry S192.
- Assay design: Mellis et al., registry S193.
- Model recipe, perturbation formatting, decoder limits and Apache 2.0 license: official inference guide S222, model card S223 and pinned repository revision S236.
- PubChem compound records and exact canonical SMILES: S237–S240. The acquisition JSON records returned properties and retrieval time.
