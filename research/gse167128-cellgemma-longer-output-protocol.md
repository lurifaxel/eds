# GSE167128 CellGemma longer-output comparison

Status: cap selected before generation; Tahoe preflight passed and baseline comparability verified (2026-12-05); held-out 80-token predictions not generated.

## Question and interpretation

Does increasing the maximum CellGemma output from 50 to 80 tokens improve transcriptome prediction accuracy for the three prespecified GSE167128 fibroblast conditions, or only increase signed-gene coverage?

This is an exploratory follow-up in the same non-cEDS GM00942 dermal fibroblast line and the same three previously inspected locked-test conditions used by the #82 pilot. It is not independent confirmation, cEDS evidence, a therapeutic test, or a fresh test-set result.

## Prespecified cap and rationale

Use a single longer cap of 80 generated tokens. This is fixed before generating any new GSE167128 test predictions. The earlier 25-token runtime probe ended mid-gene; the official 50-token smoke produced 25 complete signed genes. An 80-token cap gives a bounded 1.6-fold token increase while preserving the original sampling settings. The #82 50-token three-case run took 444 seconds; linear scaling predicts approximately 710 seconds at 80 tokens, below the 900-second total limit, but actual time may differ.

First run an 80-token preflight on the official Tahoe Panobinostat example, which is not part of the GSE167128 test set. Do not start the three held-out predictions unless the preflight completes under 15 minutes, post-load and post-generation MPS allocations remain below 14 GiB, and no system instability occurs. Record system memory pressure and swap before, during, and after the preflight and pilot. If a limit is exceeded, preserve completed outputs and stop.

**Preflight result:** The 80-token Tahoe run completed in 16.32 seconds total (6.66 s load, 8.64 s generation), with 4,128 prompt tokens, 40 valid signed genes, no invalid signed tokens, and truncation at the requested cap. MPS driver allocation was 9.80 GB after loading and 13.63 GB after generation (14 GiB limit: 15.03 GB). Peak process RSS was 6.91 GB. System-wide free memory was sampled at 51% during loading and 79% after the run; swap use was 1,843.5 MiB after loading and after completion. The exact output is [cellgemma-24gb-smoke-80token-result.json](cellgemma-24gb-smoke-80token-result.json). This supports the bounded runtime/resource gate, not output accuracy.

## Frozen comparison

- Conditions: RNAtagTest4/d13 (lapatinib ditosylate), RNAtagTest5/d37 (regorafenib), and RNAtagTest6/pair_10 (JNJ-7706621 plus SB-202190), as specified in the original [pilot protocol](gse167128-cellgemma-pilot-protocol.md).
- Baseline: the original #82 50-token outputs, only after confirming the pinned model and tokenizer revision, prompt and control hashes, decoder and input provenance, and seed/temperature settings match. Preserve the baseline files unchanged. If any comparison input differs, reproduce the 50-token arm in its own output directory with the same frozen inputs before comparing.
- Long arm: 80 tokens, same model revision, tokenizer, prompts, control profiles, decoder artifacts, seed 0, sampling enabled, temperature 0.7, explicit MPS placement, 4-bit weights and BF16 compute. The token cap is the sole intended inference change.
- Use a separate output directory for the 80-token arm. Save all three raw responses, prompt/input hashes, per-case checkpoints, parsed-token diagnostics and decoded arrays before inspecting treated-response metrics.
- Do not use treated expression, observed DEGs, response ranks, oracle tokens or test residuals to construct prompts, select tokens, refit decoders, or choose the cap.

**Baseline compatibility check:** Before the new inference run, recomputed all three prompt hashes from current locked controls, the training-only mean shift, sample manifest, compound records, pinned Tahoe decoder inputs and frozen prompt builder. All three matched the existing 50-token outputs. Model and tokenizer revisions, control profiles, decoder, preprocessing inputs, seed, sampling flag and temperature also matched. Only the protocol hash and runner-source hash differ, as expected for the new cap protocol and CLI/output-directory plumbing. Reusing the existing 50-token outputs is therefore prespecified and no 50-token regeneration is needed.

## Analysis and decision

After all three outputs are checkpointed, compare each cap with the same no-change and training-only mean-shift baselines, using the existing saved normalized log1p profiles and decoder artifacts. Report per-condition and mean transcriptome delta RMSE, transcriptome correlation, the prespecified ECM/stress panel RMSE, COL5A1/COL5A2 coverage and delta values, direction agreement, valid/unknown/malformed/duplicate tokens, actual generated tokens, truncation, runtime, process RSS, MPS allocation, system memory pressure and swap.

Absent COL5A1/COL5A2 tokens are unobserved, not evidence of no response. A truncated 80-token output is incomplete under the decoder's existing convention. Compare prediction error and coverage separately. No statistical or generalization claims are justified from three conditions. Choose among: accuracy improved, coverage improved without better accuracy, no improvement, or inconclusive.

## Limits

The 80-token cap is a bounded pilot setting, not a full ranked response. CellGemma's full-generation path uses a much larger token budget. The case set has one donor-derived non-cEDS line and was inspected in #81; chemical pretraining overlap is unknown. An RNA prediction does not establish functional collagen V, matrix repair, therapeutic efficacy or patient benefit.
