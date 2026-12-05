# CellGemma Metal 2-bit MPS compatibility check

**Outcome:** Compatibility no-go in the frozen local runtime; no output tokens were generated. This does not show that Metal 2-bit is impossible on the M5 or that CellGemma itself is incompatible with Metal quantization.

## Prespecified run

The task compared documented Transformers Metal affine quantization at 2 bits/group size 64 with the existing M5 bitsandbytes 4-bit/BF16 Tahoe quickstart. It used the already cached CellGemma revision `6212145e0131d3744171739ea5232afc6aaa7c76`, a 4,128-token official Tahoe Panobinostat prompt, explicit MPS, seed 0, and a 50-token cap. Stop limits were 14 GiB MPS, 20% system-wide free memory, and 180 seconds. The command and acceptance criteria are in [the plan](cellgemma-24gb-metal-2bit-plan.md).

The frozen environment was Python 3.14.5, PyTorch 2.15.0, Transformers 5.25.1, and kernels 0.19.1. `MetalConfig(bits=2, group_size=64)` imported, the full model loaded and quantized, and the runner's 14 GiB post-load MPS check passed. The first model forward then failed when the Metal kernel was lazily loaded. Transformers 5.25.1 called `get_kernel(..., version=1)`; none of the available v1 build variants supported Torch 2.15. The error listed a Torch 2.15-compatible build in kernel version 2. No generated tokens or decoded predictions were produced.

The official Transformers Metal guide documents 2-, 4- and 8-bit loading on MPS and explains that Metal kernels download on the first quantized forward. The current Transformers integration source hardcodes kernel version 1. The kernel repository card exposes versioned retrieval, but the pinned library did not request v2. See [Metal quantization docs](https://huggingface.co/docs/transformers/main/quantization/metal), [the integration source](https://github.com/huggingface/transformers/blob/main/src/transformers/integrations/metal_quantization.py), and [the Metal kernel repository](https://huggingface.co/kernels-community/mlx-quantization-metal-kernels).

## Resource observations

The memory monitor sampled system-wide free memory at 82% before loading, then 49%, 28%, 21%, and 22% during/after weight loading and the failed first forward. The lowest observed free memory was 21%, above the 20% stop threshold. Swap use increased from 1.75 GiB to 6374 MiB (about 6.23 GiB) during loading. After the process exited, free memory recovered to 84% and swap use fell to 2.64 GiB. The process exited; no model remained active. The exact post-load MPS byte count was not persisted, but the runner passed its 14 GiB check before entering generation. The progress samples and machine-readable failure record are preserved next to this report.

## Decision

Treat this as a software compatibility failure in the pinned Transformers/kernel combination, not a Metal performance measurement. Do not retry by monkey-patching Transformers internals in this benchmark. Reassess if an official Transformers release pins a Torch 2.15-compatible Metal kernel or a new protocol validates a separate supported runtime. Keep the existing 4-bit/BF16 configuration as the only measured M5 path. No quantization accuracy, prediction-quality, collagen V, cEDS, or treatment conclusion follows.


## Follow-up scoping: MLX-LM

A read-only source and cached-metadata check found that current upstream MLX-LM has a dedicated `gemma4_text` implementation matching the checkpoint architecture, including per-layer inputs and shared KV support; the standard tokenizer JSON and explicit turn-token prompt are present. This is a credible next compatibility path, not proof that the exact checkpoint loads or generates correctly. No MLX package was installed and no model was loaded or converted. See the [compatibility scout](cellgemma-mlx-compatibility-scout.md). Update issue #84 and prespecify a low-risk loader/tokenizer check, disk-space preflight, and memory stop limits before substantive MLX execution.
