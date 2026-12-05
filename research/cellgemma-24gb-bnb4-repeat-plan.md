# CellGemma M5 4-bit repeat-run resource check

**Status:** Prespecified; not run.

**Date:** 2026-12-05

## Question

Can a second bounded local-cache invocation of the established M5 4-bit/BF16 CellGemma quickstart reproduce the prior 50-token runtime and record load-time system memory/swap and process peak RSS? This closes a measurement gap in #84. The first run reported 9.69 s model load and 11.07 s generation but did not instrument MPS allocation during weight loading. OS page-cache warmth is uncontrolled, so label this a repeat run and do not claim a warm-start benchmark.

## Protocol

- Use only the cached model snapshot `6212145e0131d3744171739ea5232afc6aaa7c76`, official Tahoe Panobinostat prompt, seed 0, explicit MPS, bitsandbytes 4-bit, BF16 compute, and 50 generated tokens.
- No model or dataset download; use the existing frozen environment and local HF cache.
- Start only if system-wide free memory is at least 50%; preflight disk and record swap. Stop at <20% system free, >14 GiB MPS allocation after load/generation, instability, or 180 seconds.
- Persist the raw output, environment, load/generation/total times, prompt/output token counts, signed-token validity, process RSS, MPS allocation and 2-second system memory/swap samples. Do not score biological accuracy or compare prediction quality in this runtime-only repeat.
- Compare to the existing first M5 run (9.69 s load, 11.07 s generation, 22.22 s total, 13.62 GB post-generation MPS allocation, 2.57 GB process RSS). Distinguish observed repeat timing from a controlled cache-temperature result.

## Expected value and limits

This can add directly comparable resource and load-time observations to the practical M5 recommendation. It cannot provide a cold/warm causal comparison, because OS page-cache state is not controlled, and one run does not estimate variability. If the run stops at the memory threshold, preserve that as a resource observation and do not retry.
