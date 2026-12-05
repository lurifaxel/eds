# GSE167128 CellGemma longer-output comparison

Status: exploratory M5 50/80-token comparison complete (2026-12-05). A separate BF16 Modal A100 80/8,192-token experiment is also complete; see [Modal results](gse167128-cellgemma-modal-results.md). These are distinct comparisons with different hardware and precision. No confirmatory inference.

## Question and interpretation

Does increasing the maximum CellGemma output from 50 to 80 tokens improve transcriptome prediction accuracy for the three prespecified GSE167128 fibroblast conditions, or only increase signed-gene coverage?

This is an exploratory follow-up in the same non-cEDS GM00942 dermal fibroblast line and the same three previously inspected locked-test conditions used by the #82 pilot. It is not independent confirmation, cEDS evidence, a therapeutic test, or a fresh test-set result.

## Prespecified cap and rationale

Use a single longer cap of 80 generated tokens. This is fixed before generating any new GSE167128 test predictions. The earlier 25-token runtime probe ended mid-gene; the official 50-token smoke produced 25 complete signed genes. An 80-token cap gives a bounded 1.6-fold token increase while preserving the original sampling settings. The #82 50-token three-case run took 444 seconds; linear scaling predicts approximately 710 seconds at 80 tokens, below the 900-second total limit, but actual time may differ.

First run an 80-token preflight on the official Tahoe Panobinostat example, which is not part of the GSE167128 test set. Do not start the three held-out predictions unless the preflight completes under 15 minutes, post-load and post-generation MPS allocations remain below 14 GiB, and no system instability occurs. Record system memory pressure and swap before, during, and after the preflight and pilot. If a limit is exceeded, preserve completed outputs and stop.

**Preflight result:** The 80-token Tahoe run completed in 16.32 seconds total (6.66 s load, 8.64 s generation), with 4,128 prompt tokens, 40 valid signed genes, no invalid signed tokens, and truncation at the requested cap. MPS driver allocation was 9.80 GB after loading and 13.63 GB after generation (14 GiB limit: 15.03 GB). Peak process RSS was 6.91 GB. System-wide free memory was sampled at 51% during loading and 79% after the run; swap use was 1,843.5 MiB after loading and after completion. The exact output is [cellgemma-24gb-smoke-80token-result.json](cellgemma-24gb-smoke-80token-result.json). This supports the bounded runtime/resource gate, not output accuracy.

## Frozen comparison

- Conditions: RNAtagTest4/d13 (lapatinib ditosylate), RNAtagTest5/d37 (regorafenib), and RNAtagTest6/pair_10 (JNJ-7706621 plus SB-202190), as specified in the original [pilot protocol](gse167128-cellgemma-pilot-protocol.md).
- Historical baseline: preserve the original #82 50-token outputs unchanged. Their model/tokenizer revision, prompt and control hashes, decoder and input provenance, seed, and temperature have been verified against current locked inputs. The prior run's hardware is not adequately controlled for a token-cap-only comparison, so it remains historical context.
- Matched-device control: also regenerate the three 50-token outputs on the M5. This keeps hardware constant in the primary cap comparison; the original #82 outputs remain the historical baseline. The M5 50-token and 80-token arms use separate output directories and the same protocol, model, input hashes, decoder, seed and temperature.
- Long arm: 80 tokens, same model revision, tokenizer, prompts, control profiles, decoder artifacts, seed 0, sampling enabled, temperature 0.7, explicit MPS placement, 4-bit weights and BF16 compute. The token cap is the sole intended inference change.
- Use separate output directories for the M5 50-token and 80-token arms. Save all six raw responses, prompt/input hashes, per-case checkpoints, parsed-token diagnostics and decoded arrays before inspecting treated-response metrics.
- Run both M5 arms in generation-only mode. Do not load or inspect treated profiles until all six M5 case outputs and both generation manifests have been saved. Then evaluate each arm from its cached outputs without rerunning inference.
- Do not use treated expression, observed DEGs, response ranks, oracle tokens or test residuals to construct prompts, select tokens, refit decoders, or choose the cap.

**Baseline compatibility check:** Before the new inference run, recomputed all three prompt hashes from current locked controls, the training-only mean shift, sample manifest, compound records, pinned Tahoe decoder inputs and frozen prompt builder. All three matched the existing 50-token outputs. Model and tokenizer revisions, control profiles, decoder, preprocessing inputs, seed, sampling flag and temperature also matched. Only the protocol hash and runner-source hash differ, as expected for the new protocol and CLI/output-directory plumbing. The historical outputs remain valid context; a new M5 50-token control arm is added to isolate the cap from device differences.

## Analysis and decision

After all three outputs are checkpointed, compare each cap with the same no-change and training-only mean-shift baselines, using the existing saved normalized log1p profiles and decoder artifacts. Report per-condition and mean transcriptome delta RMSE, transcriptome correlation, the prespecified ECM/stress panel RMSE, COL5A1/COL5A2 coverage and delta values, direction agreement, valid/unknown/malformed/duplicate tokens, actual generated tokens, truncation, runtime, process RSS, MPS allocation, system memory pressure and swap.

The combined wall time for both M5 generation arms is limited to 900 seconds, with a 450-second limit per arm. Stop if either per-arm or combined budget is reached, if post-load or post-case MPS driver allocation exceeds 14 GiB, or if memory pressure or system stability deteriorates. The runner's generation-only mode saves outputs and decoded arrays without reading the treatment-profile array; metric evaluation is invoked only after both arms have complete checkpoints.

**First cumulative-process attempt (2026-12-05; superseded):** The initial M5 50-token generation-only attempt saved all three per-case response and array checkpoints, but MPS allocation accumulated across cases and reached 17.02 GB on the third case, above the 14 GiB limit (first and second cases reached 13.68 GB and 14.80 GB). It stopped at that limit; its manifest records `prediction_metrics_evaluated: false`. At that point the 80-token arm had not started and no held-out metrics were inspected. Those outputs remain preserved in `research/gse167128-results/cellgemma-pilot-50token-m5/` and are excluded from the comparison. The subsequent fresh-process retry and completed 50/80 comparison are recorded below.

**Operational amendment before rerun (2026-12-05):** The rising post-case allocation suggested cross-case allocator retention. The first attempt remains preserved unchanged and was not scored. The retry ran one predeclared condition per fresh Python process so each case started with a clean MPS allocator. The protocol, prompt, model, decoder, seed, temperature and token caps stayed fixed. All three 50-token cases passed the 14 GiB cap before the 80-token arm proceeded. Each individual process had a 150-second limit, each arm a 450-second budget and both arms a 900-second combined budget. Held-out treatment metrics remained unopened until both arms had complete checkpoints.

**Isolated-run outcome (2026-12-05):** All three 50-token cases passed in fresh processes (peak post-generation MPS 13.69 GB); the three 80-token cases also passed (peak 13.70 GB). Both generation-only arms completed before metric evaluation, in 48.65 seconds and 51.95 seconds of summed process wall time. The comparison found 71 versus 109 unique valid signed genes (72 versus 110 token occurrences, including one duplicate in each arm) and no improvement in ridge prediction metrics at 80 tokens. Every output remained truncated, so COL5A1/COL5A2 status is unknown. Detailed data and the exploratory verdict are in [gse167128-cellgemma-longer-output-results.md](gse167128-cellgemma-longer-output-results.md). System-wide memory sampling during the isolated processes was not continuous; after completion free memory was 81%, swap use 1.71 GiB.

Absent COL5A1/COL5A2 tokens are unobserved, not evidence of no response. A truncated 80-token output is incomplete under the decoder's existing convention. Compare prediction error and coverage separately. No statistical or generalization claims are justified from three conditions. Choose among: accuracy improved, coverage improved without better accuracy, no improvement, or inconclusive.

## Limits

The 80-token cap is a bounded pilot setting, not a full ranked response. CellGemma's full-generation path uses a much larger token budget. The case set has one donor-derived non-cEDS line and was inspected in #81; chemical pretraining overlap is unknown. An RNA prediction does not establish functional collagen V, matrix repair, therapeutic efficacy or patient benefit.
