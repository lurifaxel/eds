# CellGemma inference on a 24 GB Mac — issue #84

**Status:** In progress; configuration verified, pinned model download underway (2026-12-04).

## Question and scope

Can the pinned CellGemma quickstart run more practically on the available 24 GB Mac than on the previously measured 16 GB M1 Pro? This is a hardware/runtime comparison only. It cannot validate CellGemma prediction accuracy for cEDS, GSE167128, collagen V function, or treatment effects.

## Verified host and environment

- MacBook Pro model identifier `Mac17,2`, Apple M5, 10 CPU cores, 24 GB unified memory.
- macOS 27.2.1 (arm64); current host Python is 3.14.6.
- Before downloading, `memory_pressure` reported 83% system-wide free memory and the system volume had 444 GiB available. Access to this machine is available in this session.
- The isolated benchmark environment uses the repository freeze: Python 3.14.5, PyTorch 2.15.0, Transformers 5.25.1, bitsandbytes 0.50.2, and the other exact versions in [`cellgemma-python-freeze.txt`](cellgemma-python-freeze.txt).
- `torch.backends.mps.is_available()` and `is_built()` both returned true on this machine.

The host-specific Python patch differs from the frozen patch, so the benchmark uses the frozen Python 3.14.5 environment rather than the system interpreter.

## Model and benchmark inputs

The official `google/cellgemma-e4b` model is pinned to revision `6212145e0131d3744171739ea5232afc6aaa7c76`. The Hub API returned the same revision, the Apache-2.0 card license, and 15,605,677,626 bytes across 51 files. The full pinned snapshot is downloading to `~/.cache/eds-cellgemma-hf/hub`; it is not stored in Git. No model cache existed before this run.

The comparison reuses the official Tahoe Panobinostat 0.5 µM quickstart, prompt, Tahoe control and decoder, explicit MPS placement, 4-bit bitsandbytes quantization, BF16 compute, seed 0, and a 50-token cap. Inputs are loaded from the exact pinned local snapshot after acquisition. Report cold load and generation separately. The output is stochastic and hardware/library behavior may differ.

## Previous 16 GB reference

The recorded M1 Pro run used the same Python/package freeze, model revision, prompt, placement, quantization, precision, seed, and token cap. It had 4,128 input tokens; model load took 11.29 s and generation of 50 tokens took 101.05 s. Peak process RSS was 2.32 GB and MPS driver allocation after generation was 13.08 GB. The previous report records free memory reaching 25% and swap reaching about 9.38 GB of 10.24 GB. It produced 25 valid signed entries; neither COL5A1 nor COL5A2 appeared in the truncated output. These are execution and output observations, not accuracy or biological evidence.

## Execution limits and outstanding results

This run will remain bounded to the official 50-token smoke, with a 15-minute total wall-time stop and the project's existing 14 GiB MPS allocation stop criterion. Record actual load/generation/total time, prompt and generated tokens, valid/invalid tokens, COL5A1/COL5A2 coverage, process RSS, MPS allocation, system memory pressure, and swap before/after. Do not extend generation or change quantization based on runtime alone. This report is provisional until the run finishes or a stop condition is reached.

## Sources and provenance

- Official pinned model revision and model card: https://huggingface.co/google/cellgemma-e4b/tree/6212145e0131d3744171739ea5232afc6aaa7c76
- Official inference example and prior run details: [`cellgemma-local-feasibility.md`](cellgemma-local-feasibility.md) and [`cellgemma-smoke-result.json`](cellgemma-smoke-result.json).
- Frozen software inventory: [`cellgemma-python-freeze.txt`](cellgemma-python-freeze.txt).
