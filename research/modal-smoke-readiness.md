# Modal staged smoke readiness

**Issue:** [#113](https://github.com/lurifaxel/eds/issues/113)
**Assessed:** 2026-12-05
**Status:** Stage A passed. The first Stage B1 attempt failed during remote import. One chat-authorized retry returned the synthetic result, but Modal billing did not expose CPU usage. Both apps are stopped. No further attempt is authorized.

## Scope and reading

This assessment followed [AGENTS.md](../AGENTS.md), the mission, status, roadmap, tracks, decision log, README, and the Modal runner guide. It also checked issues [#85](https://github.com/lurifaxel/eds/issues/85), [#112](https://github.com/lurifaxel/eds/issues/112), and [#113](https://github.com/lurifaxel/eds/issues/113).

The frozen #112 prompts, model revision, and comparison protocol were not changed. No research prompt, expression value, decoder, or private data was sent to Modal.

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

This resolves the previous builder-version blocker. The setting was already updated when checked; this assessment made no account changes. No image build or remote function ran.

The migration guide says the next deployment may rebuild images and take longer. The full image-build resource cost is still unmeasured, so a complete stage-cost estimate is not ready.

## Terms and research-data boundary

The pinned CellGemma revision `6212145e0131d3744171739ea5232afc6aaa7c76` was verified through Hugging Face's public model metadata. It is public, non-gated, and labeled Apache-2.0. No model files were downloaded during this assessment.

The proposed Stage B2 input is synthetic and contains no patient or dataset measurements. It uses only generic gene symbols in the documented prompt structure. This avoids transferring the three GSE167128 prompts during the smoke.

GEO's [data disclaimer](https://www.ncbi.nlm.nih.gov/geo/info/disclaimer.html) allows access without NCBI restrictions, but submitters may assert rights. Dataset-specific rights for #112 remain unverified. Do not send its frozen prompts until those rights are reviewed.

No human participants or identifiable data are planned for this synthetic technical smoke. Institutional requirements were not independently determined. The owner should confirm whether any institutional policy applies before Stage B.

## Offline validation

The supported research launcher was never invoked as a cloud run. Tests call its preflight with mocked subprocesses. They confirm no subprocess call occurs without approval, when files are absent, or after a frozen prompt changes.

The staged smoke launcher also has offline coverage. It checks the exact active profile, workspace, environment, CLI version, and builder support. Tests reject a missing stage approval, the current legacy builder, a mismatched account, a non-`main` environment, or a failed CPU manifest before starting a Modal process. A mocked CPU run verifies the result manifest and explicit `lurifaxel` / `main` targeting. Both smoke modules import without initializing Modal when approval markers are absent.

An extracted deadline predicate now has direct boundary coverage. Existing recovery coverage preserves partial timeout checkpoints and rejects incomplete evaluation. The numerical evaluator regression still uses synthetic arrays and fitted-decoder fixtures.

Commands and results:

```sh
python3 -m unittest \
  tests/test_modal_smoke_launcher.py \
  tests/test_modal_cellgemma_runner.py
# 33 tests passed

uv run --with numpy==2.5.5 python3 -m unittest \
  tests/test_modal_smoke_launcher.py \
  tests/test_modal_cellgemma_runner.py \
  tests/test_modal_cellgemma_evaluation.py
# 34 tests passed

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

No Modal app, image, volume, or remote function was started. No GPU, account resource, upload, or cost occurred.

## Bounded smoke plan for a later approval

The original Stage B1 approval and one later chat-authorized retry have both been used. Do not launch again without new owner approval and resolved usage visibility.

```sh
python3 scripts/launch_modal_cellgemma_smoke.py \
  --stage cpu --confirm-cpu-smoke
```

Proceed only after a successful CPU result and separate Stage B2 approval. Pass the successful CPU manifest path to:

```sh
python3 scripts/launch_modal_cellgemma_smoke.py \
  --stage gpu --confirm-gpu-smoke \
  --cpu-result-manifest research/modal-smoke-runs/<cpu-run-id>/manifest.json
```

The launcher pins the `lurifaxel` profile and `main` environment. It records before-and-after billing summaries in stage manifests under `research/modal-smoke-runs/`. It requires numeric metered and billed costs, credit adjustments, and a numeric usage breakdown. It fails closed if pre-run visibility is unavailable. Missing post-run usage preserves the result but makes the stage fail. A passing stage requires increased workspace metered cost. GPU execution requires a successful CPU result and increased usage. This monthly workspace aggregate can include concurrent activity, so record other workspace runs during the smoke. Do not rerun failed stages automatically.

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
- The owner later authorized one retry in chat. Its outcome is recorded below. No further Stage B1 attempt is authorized.

### Stage B1 retry: 2026-12-05

- The owner asked in chat to check the issues and try again after PR #116 fixed the imported-module defect. This authorized exactly one more CPU attempt.
- The command was `python3 scripts/launch_modal_cellgemma_smoke.py --stage cpu --confirm-cpu-smoke`.
- Account preflight again passed for `lurifaxel` / `main`, CLI 1.7.0, and Image Builder 2026.10. The previous app was stopped.
- The result manifest is `research/modal-smoke-runs/cpu-20261205T165358Z-3fa75eb0/manifest.json`. It records `result_returned_usage_unconfirmed`, because workspace metered cost did not increase.
- The runner returned `Python 3.12.16`, and the synthetic input hash matched. No error occurred inside the function.
- App `ap-aeIxL4cnIBECheSS71YRWu` stopped with zero tasks. No GPU, cache, research prompt, or persistent resource was used.
- Both billing summaries reported `$0.00011506` metered and `$0` billed.
- The detailed `modal billing report --for 'this month' --show-resources --json` returned `[]`.
- It remained empty after a 30-second wait.
- Modal CLI documentation says billing reports include full intervals only. The absence of a current-interval row does not establish zero metered compute.
- Focused offline validation remains 33 tests, or 34 with NumPy 2.5.5. No further cloud attempt is authorized.

### Stage B2: synthetic GPU generation

Run only if Stage B1 succeeds and separate approval covers B2.

- One ephemeral `A100-80GB`, one physical CPU core, 32 GiB host memory, one container, and zero retries.
- Pin the existing Python 3.12 dependency lock, CellGemma model revision, CUDA 13.2, and BF16 weights.
- Download the model into ephemeral container storage. Create no persistent volume and reuse no model cache.
- Use one synthetic fibroblast-like prompt with generic gene symbols and a fictional perturbation label. Generate at most 16 tokens.
- Enforce a 600-second function timeout, a separate 600-second startup timeout, and the default 60-second idle window. The function timeout covers model download, load, and generation.
- At the current public list rate of `$0.000747` per A100-80GB second, plus one CPU and 32 GiB RAM, 1,260 seconds compute is about `$1.0473`. Round known compute to `$1.06` for this stage.
- This excludes image-build work. No complete Stage B2 total is available until that cost is bounded.
- Require a positive change in workspace metered cost before calling a stage operationally successful. This is aggregate usage, so concurrent workspace activity limits attribution.
- Do not repeat a failed stage. Record versions, GPU, timing, memory, generated-token count, returned manifest, workspace billing summary, credits, and any error.

The current [public Modal rate page](https://modal.com/pricing) lists A100-80GB at `$0.000747/second`. The authenticated `modal billing rates` command returned `$2.50/hour`, equivalent to about `$0.000694/second`. This assessment uses the higher public rate. Recheck both before approval.

These estimates cover known function startup, execution, idle time, CPU, GPU, and memory. They exclude unmeasured custom image-build work. The CPU runner defines no custom image or build layer. Modal's [image guide](https://modal.com/docs/guide/images) says builder changes can lengthen the next image build. The [budget guide](https://modal.com/docs/guide/budgets) distinguishes gross usage limits from net spend limits. Ask the owner to approve each stage separately after total costs are bounded.

## Decision and next actions

Stage A passed. The first Stage B1 attempt failed during remote import. The authorized retry returned the synthetic result, but billing usage remained unconfirmed. Both apps are stopped. Do not launch again without new owner approval and resolved usage visibility.

Issue #112 remains blocked. Start #112 only after a successful approved Stage B2 smoke, verified data-use rights, institutional review, and separate explicit approval for the frozen research run.
