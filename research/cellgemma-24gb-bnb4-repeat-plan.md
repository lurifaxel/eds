# CellGemma M5 4-bit repeat-run resource check

**Status:** Complete; the corrected repeat retained memory samples.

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

## First repeat and record correction

The first repeat completed in 14.254 s with 6.405 s load and 6.816 s generation, 50 generated tokens and 25 valid signed genes. Its response exactly matched the original seed-0 M5 run. Load-time MPS allocation was 9,797,828,608 bytes, post-generation allocation 13,624,590,336 bytes, and reported peak RSS 8,499,707,904 bytes. The sample sidecar was deleted on successful exit before its 2-second system-memory/swap samples were included in the output JSON. A one-line runner correction now embeds those samples and the interval in the result. One final repeat will recover the missing memory trace; it will remain a separate uncontrolled repeat, not a warm-start experiment.


## Final repeat result

The corrected repeat completed successfully: 50 generated tokens, 25 valid signed Tahoe genes, and no invalid signed tokens. Its complete decoded response and signed-token list matched the original seed-0 M5 50-token output. Load was 7.066 s, generation 6.999 s, and total 15.136 s. MPS driver allocation was 9,797,828,608 bytes after loading and 13,624,590,336 bytes after generation; peak process RSS was 8,187,461,632 bytes. Nine two-second samples were retained in the result JSON; free memory ranged from 84% to 25%, and sampled swap peaked at 3509.75 MiB. The process completed within 180 seconds and did not hit the 20% stop. This is a repeat observation only: the faster run relative to the original is not attributable to controlled page-cache warmth or hardware change. The 25-token run was not repeated, and no task-accuracy result follows.
