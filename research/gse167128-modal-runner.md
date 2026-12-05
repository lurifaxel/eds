# Opt-in Modal runner for the GSE167128 CellGemma comparison

This document describes software support only. No Modal account, resource, upload, GPU job, or cost was used to implement it.

## Scope and guardrails

The runner compares three frozen prompts at 80 and up to 8,192 generated tokens. Both caps run sequentially on one A100 80 GB GPU. They use the same pinned CellGemma revision and BF16 weights.

The model receives only three exact prompt strings, case identifiers, and SHA-256 hashes. The local loader reads prompts from matching 50-token and 80-token generation records. It verifies both copies against frozen hashes before any remote call.

The Modal function receives no expression arrays, treatment responses, fitted decoders, or other repository data. It returns generated text and metadata only. Git ignores the local output directory.

Generation and evaluation use separate scripts. The Modal runner never imports evaluation code or scores treated responses. [The local evaluator](../scripts/evaluate_gse167128_cellgemma_modal.py) reads saved responses after generation completes. It reuses saved normalized profiles and the fitted decoder. It does not refit models or recompute contrasts.

These are previously inspected conditions from one non-cEDS fibroblast line. Metrics remain exploratory. They cannot establish cEDS relevance, functional collagen V, or treatment efficacy. See the [pilot protocol](gse167128-cellgemma-longer-output-protocol.md) and [results](gse167128-cellgemma-longer-output-results.md).

## Pinned runtime

The optional local SDK is pinned in `requirements-modal-cellgemma.txt`. Direct remote package pins are in `requirements-modal-cellgemma-runtime.txt`. The complete 61-package Python 3.12 Linux x86_64 resolution is locked in `requirements-modal-cellgemma-runtime.lock.txt`.

Python 3.12 matches the pinned NumPy 2.5.5 minimum. PyTorch 2.15.0 requires Python 3.11 or newer. These release constraints were checked against PyPI on 2026-12-05.

The model ID and revision match the completed local evaluation. Before generation, the runner verifies CUDA 13.2 and exactly one A100. It requires at least 74 GiB reported memory, BF16 support, and BF16 model weights.

The exact Modal 1.7.0 wheel was downloaded locally and its source signatures checked. Its SHA-256 is `bdabc75f7946dbf0666f5f466cdda1c86878747856e4b807ac91abd44f1bd859`. Checked APIs include `Volume.from_name(version, create_if_missing)`, image requirements indexes, and function GPU, volume, retry, timeout, startup, and container arguments. The wheel is listed on [PyPI](https://pypi.org/project/modal/1.7.0/). Official API references cover [images](https://modal.com/docs/sdk/py/latest/Image), [Volumes](https://modal.com/docs/sdk/py/latest/Volume), [App functions](https://modal.com/docs/sdk/py/latest/App), and [`modal volume get`](https://modal.com/docs/cli/latest/volume).

`uv pip compile` resolved all 61 runtime packages for CPython 3.12 and Linux x86_64 using the configured PyTorch CUDA 13.2 index and PyPI. The pinned [PyTorch selector](https://pytorch.org/get-started/) lists version 2.15.0 with CUDA 13.2. NVIDIA lists A100 at compute capability 8.0, which CUDA supports. See NVIDIA's [GPU table](https://developer.nvidia.com/cuda/gpus). These are package and hardware metadata checks, not a built-image or executed-GPU test.

The public [CellGemma model card](https://huggingface.co/google/cellgemma-e4b) documents `AutoTokenizer` and `AutoModelForCausalLM`, BF16 weights, Apache-2.0 licensing, and a 16K context. No Hub token is embedded. Download access to the pinned checkpoint was not tested. Verify current access terms and availability before a separately approved run.

## Batch and output behavior

The function accepts exactly three checked prompt records, in fixed order. The 80-token and 8,192-token caps run on one explicit `A100-80GB`. No GPU fallback is configured. Each generation resets seed 0 and samples at temperature 0.7, matching the pilot settings.

The runner checks that each prompt plus the larger cap fits the 16,384-token context. A stopping criterion observes the one-hour deadline during generation. Modal also sets a 3,600-second function timeout and 600-second startup timeout. It configures zero retries and one maximum container.

The supported entrypoint is the local launcher below. It verifies all frozen prompt files and hashes before invoking the Modal CLI. It also checks the explicit approval flag. The app module creates Modal objects only after preflight or inside a Modal container. The Modal entrypoint repeats the run-flag check.

Each cap has its own generation manifest and case files on the model-cache Volume. The function commits after every case. After success, local copies go under `research/gse167128-results/modal-cellgemma-runs/<run-id>/cap_80/` and `cap_8192/`.

The remote run ID is unique. The function refuses to reuse an existing run directory. This prevents silently replaying a partially checkpointed run. Modal documents container rescheduling after crashes. `retries=0` disables configured retries but cannot prevent platform rescheduling. Existing case checkpoints remain on the Volume.

The 3,600-second execution timeout covers model download and generation inside the function. Modal scheduling and container startup occur outside it. The function receives a local deadline and stops between tokens. It refuses new generations after that deadline.

Modal Volumes persist model files and generation checkpoints. Storage and compute may incur charges. This repository change does not create the volume. An approved operator must create it before a future run.

## Future use after separate approval

First verify research data-use terms, account spend controls, current prices, and institutional review requirements. The previous [cost assessment](modal-cost-assessment.md) does not authorize compute or prompt transfer.

After those gates and explicit run approval, an authorized operator may install the SDK and create the cache volume.

```sh
python3 -m pip install -r requirements-modal-cellgemma.txt
modal setup
modal volume create eds-cellgemma-model-cache-v2 --version=2
```

Then start the one-off run through its preflight launcher:

```sh
python3 scripts/launch_gse167128_cellgemma_modal.py --confirm-cloud-run
```

The launcher is the only supported run command. It requires explicit confirmation before starting the Modal CLI. The Modal entrypoint checks the flag again. It runs one ephemeral batch. The repository defines no deployment, schedule, service, or CI-triggered GPU job.

After the generation manifests are saved locally, evaluate them separately:

```sh
python scripts/evaluate_gse167128_cellgemma_modal.py \
  research/gse167128-results/modal-cellgemma-runs/RUN_ID
```

Replace `RUN_ID` with the generated run identifier.

For a failed or timed-out run, retrieve committed checkpoints without invoking inference:

```sh
python3 scripts/retrieve_gse167128_cellgemma_modal.py \
  --confirm-volume-read RUN_ID
```

This command requires separate volume-read approval and runs `modal volume get`. It preserves complete and partial case files under the ignored output directory. Its recovery manifest identifies each cap's state and case count. A partial batch cannot be scored; local evaluation accepts only complete manifests with all three cases per cap. Never reuse a recovered run ID.

## Offline validation

Standard-library tests validate three prompt hashes and the input allowlist. They also check approval gates, preflight rejection for missing prompts, run-ID safety, partial recovery, and local-only evaluation. A synthetic numerical regression runs the documented evaluator command with small fixtures and checks both cap reports and null Pearson differences. Tests do not authenticate with Modal or access the network.

Run the focused checks from the repository root:

```sh
python3 -m unittest tests/test_modal_cellgemma_runner.py
uv run --with numpy==2.5.5 python3 -m unittest tests/test_modal_cellgemma_runner.py tests/test_modal_cellgemma_evaluation.py
python3 -m py_compile scripts/run_gse167128_cellgemma_modal.py scripts/launch_gse167128_cellgemma_modal.py scripts/retrieve_gse167128_cellgemma_modal.py scripts/evaluate_gse167128_cellgemma_modal.py
```

The numerical regression uses only NumPy and synthetic fixtures. It does not read or alter research results. No Modal login, resource, image build, upload, GPU execution, or cloud cost is part of these checks.
