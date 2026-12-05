# Modal staged smoke readiness

**Issue:** [#113](https://github.com/lurifaxel/eds/issues/113)
**Assessed:** 2026-12-05
**Status:** Stage A, CPU smoke, and synthetic GPU smoke passed. The bounded #112 comparison completed and received independent AI critical review. All apps stopped; the temporary cache was deleted.

## Scope and reading

This assessment followed [AGENTS.md](../AGENTS.md), the mission, status, roadmap, tracks, decision log, README, and the Modal runner guide. It also checked issues [#85](https://github.com/lurifaxel/eds/issues/85), [#112](https://github.com/lurifaxel/eds/issues/112), and [#113](https://github.com/lurifaxel/eds/issues/113).

The frozen #112 prompts, model revision, and comparison protocol were not changed. The smoke used synthetic inputs only. The full run sends only three hash-verified public-data prompts.

## Read-only account and tool checks

The installed Modal CLI reports version `1.7.0`, matching the project pin. The active profile and workspace are `lurifaxel`. A second configured profile, `staffli`, was not selected. The active environment is `main`.

Read-only commands included:

```sh
modal --version
modal profile current
modal profile list
modal workspace settings list --json
modal environment list --json
modal billing rates --json
modal billing summary --for 'this month' --json
```

The initial read-only check found no environment-level builder override. `main` inherited workspace Image Builder `2023.12`. The workspace settings output exposed no usage limit, spend limit, or remaining-credit fields.

The current-month billing summary reported `$0.00011506` metered volume usage and `$0` billed cost. Its free-storage adjustment offset the metered amount. The credits adjustment was `$0`. This summary does not reveal the remaining credit balance or configured limits.

The owner reported a `$0` net-spend limit, `$30` remaining compute credits, and a `$30` usage limit. These are owner-provided values, not independently visible in CLI output. Recheck them before any remote run.

## Follow-up workspace check

On 2026-12-05, a follow-up read-only check found workspace Image Builder `2026.10`. The active `main` environment has no override and inherits that setting. Modal CLI and SDK version `1.7.0` support `2026.10`; Modal lists this builder as requiring client version `1.6.3` or later. [Release notes](https://modal.com/docs/sdk/py/releases), [migration guide](https://modal.com/docs/guide/migrate-image-builder).

This resolved the previous builder-version blocker. The setting was already updated when checked; this assessment made no account changes. The later GPU smoke built the locked image successfully.

The migration guide notes that builder changes can lengthen image builds. Modal billing later reported image and runtime usage together; no separate build charge was isolated.

## Terms and research-data boundary

The pinned CellGemma revision `6212145e0131d3744171739ea5232afc6aaa7c76` was verified through Hugging Face's public model metadata. It is public, non-gated, and labeled Apache-2.0. The authorized smoke downloaded and loaded the checkpoint.

The Stage B2 input was synthetic and contained no patient or dataset measurements. It used generic gene symbols in the documented prompt structure. No GSE167128 prompt was sent during the smoke.

The official [GSE167128 record](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE167128) describes public RNAtag-seq data from cultured human cells. NCBI's [GEO disclaimer](https://www.ncbi.nlm.nih.gov/geo/info/disclaimer.html) places no use restrictions, while warning that submitters may assert rights. No specific restriction was found in the accession or inspected public record. The owner authorized transfer of only the three frozen prompts. No identifiers, raw matrices, or evaluation data are transferred. This limited processing is not a blanket redistribution license.

Hugging Face metadata for the exact [CellGemma revision](https://huggingface.co/google/cellgemma-e4b/tree/6212145e0131d3744171739ea5232afc6aaa7c76) labels it Apache-2.0. The official model repository reports that license for the pinned revision.

The smoke used synthetic inputs and no participant data. The research run used public, non-cEDS fibroblast prompts without identifiers. No human or animal experiment occurred. Institutional review applicability was not independently determined.

## Offline validation

Tests call the research launcher's preflight with mocked subprocesses. They confirm no remote call occurs without approval, when files are absent, or after a frozen prompt changes.

The staged smoke launcher also has offline coverage. It checks the exact active profile, workspace, environment, CLI version, and builder support. Tests reject missing approval, a mismatched account, a non-`main` environment, or a failed CPU manifest. Billing changes are reported but do not invalidate a returned result. Both smoke modules import without initializing Modal when approval markers are absent.

An extracted deadline predicate now has direct boundary coverage. Existing recovery coverage preserves partial timeout checkpoints and rejects incomplete evaluation. The numerical evaluator regression still uses synthetic arrays and fitted-decoder fixtures.

Commands and results:

```sh
python3 -m unittest \
  tests/test_modal_smoke_launcher.py \
  tests/test_modal_cellgemma_runner.py
# 34 tests passed

uv run --with numpy==2.5.5 python3 -m unittest \
  tests/test_modal_smoke_launcher.py \
  tests/test_modal_cellgemma_runner.py \
  tests/test_modal_cellgemma_evaluation.py
# 35 tests passed

python3 -m py_compile \
  scripts/modal_smoke_common.py \
  scripts/launch_modal_cellgemma_smoke.py \
  scripts/modal_cpu_smoke.py \
  scripts/modal_cellgemma_gpu_smoke.py \
  scripts/run_gse167128_cellgemma_modal.py \
  tests/test_modal_smoke_launcher.py \
  tests/test_modal_cellgemma_runner.py

git diff --check
```

Offline validation passed before the remote stages. Modal execution and its resulting costs are recorded below.

## Execution record

The owner authorized #113 and #112 under a combined $10 credit ceiling and $0 out-of-pocket limit. The owner reported a $0 net-spend limit, $30 usage cap, and $30 remaining credits. The CLI did not expose those settings. Every remote stage used the `lurifaxel` profile and `main` environment.

The CPU retry manifest records a returned `Python 3.12.16` result with the expected synthetic-input hash. Its old status was `result_returned_usage_unconfirmed`, because billing had not yet changed. The launcher now treats billing delay or rounding as informational after a verified result. Pre-run account and billing checks remain active.

The GPU smoke used one A100-80GB, zero retries, a 600-second function timeout, and a 600-second startup timeout. It used the pinned Python lock, CUDA 13.2, and BF16 weights. Its prompt was synthetic, and it generated at most 16 tokens.

### GPU smoke attempt 1

- Run ID: `gpu-20261205T195832Z-3b887467`.
- The checkpoint loaded, but the local client failed to deserialize the returned PyTorch version object because local PyTorch was absent.
- The app stopped. Its manifest records the failure. No result was accepted.

### GPU smoke attempt 2

- Run ID: `gpu-20261205T200326Z-ea632084`; app `ap-rq7MwZ16cZ3XerKaVYesJu` stopped with zero tasks.
- The pinned CellGemma revision ran on `NVIDIA A100-SXM4-80GB`, CUDA `13.2`, BF16, and PyTorch `2.15.0+cu132`.
- Download took 52.51 seconds, model loading 5.18 seconds, and generation 1.52 seconds.
- It returned 16 synthetic tokens. Peak allocated GPU memory was 15.48 GB; reserved memory was 15.49 GB.
- The fix converts PyTorch's version object to plain text before returning metadata.
- Final smoke billing summary showed `$0.26640520` metered and `$0` billed. Billing summaries can lag and can change between checks.

### Full #112 run: completed

- Run ID: `20261205T200558Z-976ce48c`; app `ap-baoIFhdIDvrfz8YG77XPZw`.
- The approved version-2 cache was created. It holds the pinned model and per-case generation checkpoints.
- All three 80-token generations completed at 80 tokens and were cap-truncated.
- In the 8,192-token arm, `RNAtagTest4/d13` stopped naturally after 1,227 tokens and 119.77 seconds.
- `RNAtagTest5/d37` reached 8,192 tokens after 791.17 seconds and was cap-truncated.
- `RNAtagTest6/pair_10` completed at 8,192 tokens and was cap-truncated. All three 8,192-token cases returned; one other case stopped naturally at 1,227 tokens.
- Local evaluation completed after all outputs were retrieved. The longer cap worsened both decoders' aggregate RMSE, Pearson, and ECM/stress RMSE versus the 80-token cap. See the [experiment report](gse167128-cellgemma-modal-results.md) and versioned [run artifacts](cellgemma-modal-2026-12-05/run/).
- An independent AI reviewer checked the manifests, hashes, case coverage, metrics, and collagen V interpretation. It found no material error. This is not qualified human review.
- Final workspace summary: `$1.61861917` metered and `$0` billed. This workspace-wide amount can include unrelated usage and delayed charges. It is below the authorized `$10` credit ceiling. The apps stopped, and the task-specific cache was deleted after retrieval.

### Stage B1: CPU-only dispatch

- One ephemeral CPU function; no volume, service, retries, or project data.
- Request the platform minimum: 0.125 physical CPU cores and 128 MiB memory.
- Set 60-second startup and execution timeouts. Allow one default 60-second post-input idle interval in the estimate.
- At current public rates, 180 seconds of startup, execution, and idle compute is approximately `$0.000345`. Round known compute to `$0.001`.
- The CPU module declares no custom `modal.Image`, install layer, model download, or external dataset. It uses Modal's default Debian/Python runtime.
- The 60-second startup timeout bounds application/container loading in this estimate. A separate default-image build charge is not visible in the preflight billing API.
- The `$0.001` ceiling therefore assumes no separately billed default-image build outside the startup allowance. Modal's builder-update documentation warns that image rebuilds may take longer.
- Confirm the result returns and inspect workspace usage immediately afterward.

### Stage B1 attempt: 2026-12-05

- The command was `python3 scripts/launch_modal_cellgemma_smoke.py --stage cpu --confirm-cpu-smoke`.
- Account preflight passed for profile/workspace `lurifaxel`, environment `main`, and builder `2026.10`.
- The local client timed out at its 300-second limit. The ignored local manifest was `research/modal-smoke-runs/cpu-20261205T161402Z-49f20a13/manifest.json`.
- Modal logs show `ModuleNotFoundError: No module named 'scripts'` while importing `/root/modal_cpu_smoke.py`. The function entered a startup crash loop; no result returned.
- App `ap-cqobi4BWt3noSU5ZA1KCts` had zero tasks and was explicitly stopped. `modal app list` confirmed state `stopped`.
- The immediate post-stop summary remained `$0.00011506` metered and `$0` billed. Its breakdown contained only the previous volume amount. Billing data can be delayed, so this is not a final invoice.
- The same helper-import defect affected the unrun GPU smoke module. Both modules now define their small shared constants and run-ID validator locally.
- An isolated-file test now simulates Modal's uploaded module without the repository package. Focused offline validation passes 33 tests, or 34 with NumPy 2.5.5.
- `py_compile` and `git diff --check` pass. The later retry is recorded below.
- The owner later authorized one retry in chat. Its outcome is recorded below and counts as passed.

### Stage B1 retry: 2026-12-05

- The owner asked in chat to check the issues and try again after PR #116 fixed the imported-module defect. This authorized exactly one more CPU attempt.
- The command was `python3 scripts/launch_modal_cellgemma_smoke.py --stage cpu --confirm-cpu-smoke`.
- Account preflight again passed for `lurifaxel` / `main`, CLI 1.7.0, and Image Builder 2026.10. The previous app was stopped.
- The result manifest is `research/modal-smoke-runs/cpu-20261205T165358Z-3fa75eb0/manifest.json`. It records `result_returned_usage_unconfirmed`, because workspace metered cost did not increase immediately.
- The runner returned `Python 3.12.16`, and the synthetic input hash matched. No error occurred inside the function.
- App `ap-aeIxL4cnIBECheSS71YRWu` stopped with zero tasks. No GPU, cache, research prompt, or persistent resource was used.
- Both billing summaries reported `$0.00011506` metered and `$0` billed.
- The detailed `modal billing report --for 'this month' --show-resources --json` returned `[]`.
- It remained empty after a 30-second wait.
- Modal CLI documentation says billing reports include full intervals only. The absence of a current-interval row does not establish zero metered compute.
- The returned Python version and synthetic-input hash verify the CPU smoke. A billing delta is not required for pass status.

### Stage B2: synthetic GPU generation

- One ephemeral `A100-80GB`, one physical CPU core, 32 GiB host memory, one container, and zero retries.
- Pin the existing Python 3.12 dependency lock, CellGemma model revision, CUDA 13.2, and BF16 weights.
- Download the model into ephemeral container storage. Create no persistent volume and reuse no model cache.
- Use one synthetic fibroblast-like prompt with generic gene symbols and a fictional perturbation label. Generate at most 16 tokens.
- Enforce a 600-second function timeout, a separate 600-second startup timeout, and the default 60-second idle window. The function timeout covers model download, load, and generation.
- Public rates put the maximum 1,200-second GPU smoke near `$1.00`, including one CPU and 32 GiB RAM.
- The first smoke attempt failed during local result deserialization. The corrected second attempt returned successfully.
- Billing delta visibility is recorded, but does not determine operational pass status.
- Both smoke attempts used zero configured retries. The failed attempt and successful rerun remain documented.

The current [public Modal rate page](https://modal.com/pricing) lists A100-80GB at `$0.000747/second`. The authenticated `modal billing rates` command returned `$2.50/hour`, equivalent to about `$0.000694/second`. This assessment uses the higher public rate. Recheck both before approval.

The `$1.00` smoke estimate conservatively counts startup and execution at the public A100, CPU, and memory rates. The full #112 run has a separate one-hour hard limit. Modal's [budget guide](https://modal.com/docs/guide/budgets) distinguishes gross usage limits from net spend limits. The owner authorized both stages under the combined `$10` credit ceiling and `$0` net-spend limit.

## Decision and next actions

Stage A passed. The prior CPU result counts as passed despite delayed billing. The synthetic GPU smoke passed on its second attempt. Both GPU smoke apps are stopped. Issue #113 is ready for completion.

Issues #112 and #113 are ready to close after the result changes are integrated. The run is a bounded negative benchmark: token coverage rose, but predictive performance did not improve. Do not treat gene-expression reconstruction as functional collagen V or patient benefit.
