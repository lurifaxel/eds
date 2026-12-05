# Opt-in Modal runner for the GSE167128 CellGemma comparison

This document describes software support only. No Modal account, resource, upload, GPU job, or cost was used to implement it.

## Scope and guardrails

The runner compares three frozen prompts at 80 and up to 8,192 generated tokens. Both caps run sequentially on one A100 80 GB GPU. They use the same pinned CellGemma revision and BF16 weights.

The model receives only three exact prompt strings, case identifiers, and SHA-256 hashes. The local loader reads prompts from matching 50-token and 80-token generation records. It verifies both copies against frozen hashes before any remote call.

The Modal function receives no expression arrays, treatment responses, fitted decoders, or other repository data. It returns generated text and metadata only. Git ignores the local output directory.

Generation and evaluation use separate scripts. The Modal runner never imports evaluation code or scores treated responses. [The local evaluator](../scripts/evaluate_gse167128_cellgemma_modal.py) reads saved responses after generation completes. It reuses saved normalized profiles and the fitted decoder. It does not refit models or recompute contrasts.

These are previously inspected conditions from one non-cEDS fibroblast line. Metrics remain exploratory. They cannot establish cEDS relevance, functional collagen V, or treatment efficacy. See the [pilot protocol](gse167128-cellgemma-longer-output-protocol.md) and [results](gse167128-cellgemma-longer-output-results.md).

## Pinned runtime

The optional local SDK is pinned in `requirements-modal-cellgemma.txt`. The remote environment uses Python 3.12 and PyTorch 2.15.0 from the CUDA 13.2 wheel index. It also pins Transformers 5.25.1 and Accelerate 1.16.0. The Hub and tokenizer packages are pinned too.

Python 3.12 matches the pinned NumPy 2.5.5 minimum. PyTorch 2.15.0 requires Python 3.11 or newer. These release constraints were checked against PyPI on 2026-12-05.

The model ID and revision match the completed local evaluation. Before generation, the runner verifies CUDA 13.2 and exactly one A100. It requires at least 74 GiB reported memory, BF16 support, and BF16 model weights.

Modal API choices were checked against its official [GPU guide](https://modal.com/docs/guide/gpu), [image reference](https://modal.com/docs/sdk/py/latest/Image), and [Volume guide](https://modal.com/docs/guide/volumes) on 2026-12-05. We also checked its [timeouts](https://modal.com/docs/guide/timeouts), [retries](https://modal.com/docs/guide/retries), and [entrypoint guide](https://modal.com/docs/guide/apps). The Modal SDK pin follows its [PyPI 1.7.0 release](https://pypi.org/project/modal/1.7.0/). PyTorch’s [stable installation selector](https://pytorch.org/get-started/) lists CUDA 13.2 for the pinned release. The official [CellGemma card](https://huggingface.co/google/cellgemma-e4b) identifies BF16 weights and a 16K context.

## Batch and output behavior

The function accepts exactly three checked prompt records, in fixed order. The 80-token and 8,192-token caps run on one explicit `A100-80GB`. No GPU fallback is configured. Each generation resets seed 0 and samples at temperature 0.7, matching the pilot settings.

The runner checks that each prompt plus the larger cap fits the 16,384-token context. A stopping criterion observes the one-hour deadline during generation. Modal also sets a 3,600-second function timeout and 600-second startup timeout. It configures zero retries and one maximum container.

Each cap has its own generation manifest and case files on the model-cache Volume. The function commits after every case. After success, local copies go under `research/gse167128-results/modal-cellgemma-runs/<run-id>/cap_80/` and `cap_8192/`.

The remote run ID is unique. The function refuses to reuse an existing run directory. This prevents silently replaying a partially checkpointed run. Modal documents container rescheduling after crashes. `retries=0` disables configured retries but cannot prevent platform rescheduling. Existing case checkpoints remain on the Volume.

The 3,600-second execution timeout covers model download and generation inside the function. Modal scheduling and container startup occur outside it. The function receives a local deadline and stops between tokens. It refuses new generations after that deadline.

Modal Volumes persist model files and generation checkpoints. Storage and compute may incur charges. This repository change does not create the volume. An approved operator must create it before a future run.

## Future use after separate approval

First verify research data-use terms, account spend controls, current prices, and institutional review requirements. The previous [cost assessment](modal-cost-assessment.md) does not authorize compute or prompt transfer.

After those gates and explicit run approval, an authorized operator may install the SDK, create the cache volume, and start the one-off run:

```sh
python3 -m pip install -r requirements-modal-cellgemma.txt
modal setup
modal volume create eds-cellgemma-model-cache-v2 --version=2
modal run scripts/run_gse167128_cellgemma_modal.py --confirm-cloud-run
```

The command requires the explicit confirmation flag. It runs one ephemeral batch. The repository defines no deployment, scheduled function, service, or CI-triggered GPU job.

After the generation manifests are saved locally, evaluate them separately:

```sh
python scripts/evaluate_gse167128_cellgemma_modal.py \
  research/gse167128-results/modal-cellgemma-runs/RUN_ID
```

Replace `RUN_ID` with the generated run identifier.

For a failed or timed-out run, inspect committed manifests before acting. Retrieve output files with `modal volume get`. Do not reuse the run ID.

## Offline validation

Standard-library tests validate three prompt hashes and the input allowlist. They also check the explicit run gate, run-ID safety, separate manifests, and local evaluation boundary. Tests do not authenticate with Modal or access the network.

Run the focused checks from the repository root:

```sh
python3 -m unittest tests/test_modal_cellgemma_runner.py
python3 -m py_compile scripts/run_gse167128_cellgemma_modal.py scripts/evaluate_gse167128_cellgemma_modal.py
```

Numerical evaluator tests require the repository’s pinned NumPy and model-analysis dependencies. No GPU or Modal execution is part of these offline checks.
