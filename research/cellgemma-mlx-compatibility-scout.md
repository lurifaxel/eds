# CellGemma MLX-LM compatibility scout

**Date:** 2026-12-05  
**Scope:** Read-only source and cached-metadata inspection following the Transformers Metal 2-bit kernel failure. No package installation, model conversion, model loading, or inference was performed.

## Finding

Current upstream MLX-LM has a dedicated `gemma4_text` implementation, matching the pinned CellGemma config's `model_type: gemma4_text` and `Gemma4ForCausalLM` architecture. The implementation explicitly handles per-layer input embeddings and shared key/value projections. Those features are present in the pinned checkpoint (42 layers, per-layer input embedding tensors, and 18 shared-KV layers). MLX-LM's tokenizer loader reads the standard `tokenizer.json`; that file exists in the pinned local snapshot, alongside a Gemma tokenizer config. The existing bounded prompt uses explicit Gemma turn tokens rather than a model-specific chat-template call.

This establishes a credible compatibility path worth a bounded local check. It does **not** establish that the exact checkpoint weights load, that tokenizer IDs/special-token handling match, that generated output matches the existing decoder's expectations, or that memory/time limits can be met. No scientific or prediction-quality result follows.

## Evidence inspected

- Cached model: `google/cellgemma-e4b`, revision `6212145e0131d3744171739ea5232afc6aaa7c76`; config reports `gemma4_text`, 42 layers, vocab size 282240, per-layer input vocab size 282240, and `num_kv_shared_layers: 18`.
- Cached artifacts include `tokenizer.json`, `tokenizer_config.json`, `model.safetensors.index.json`, and three safetensors shards. The tokenizer config names `GemmaTokenizer` and explicit turn/channel tokens.
- The existing smoke script constructs the same explicit `<bos><|turn>user ... <turn|> <|turn>model` prefix and stops on `<turn|>` or EOS.
- Upstream MLX-LM source (inspected 2026-12-05): [Gemma4 text config](https://github.com/ml-explore/mlx-lm/blob/main/mlx_lm/models/gemma4_text/config.py), [model implementation](https://github.com/ml-explore/mlx-lm/blob/main/mlx_lm/models/gemma4_text/model.py), [weight sanitizer](https://github.com/ml-explore/mlx-lm/blob/main/mlx_lm/models/gemma4_text/checkpoint.py), and [tokenizer loader](https://github.com/ml-explore/mlx-lm/blob/main/mlx_lm/tokenizer_utils.py).

## Limitation and next action

This is preliminary scoping, not completed compatibility verification. Before a substantive MLX run, update issue #84 and its protocol with exact runtime/version pins, a tokenizer/prompt/decoder equivalence check, a disk-space and memory preflight, and conservative stop limits. Prefer a loader-only compatibility check before generation or conversion. The earlier Metal attempt reached 21% system-free memory and about 6.23 GiB swap while loading, so do not start a full-precision conversion or inference until its peak-memory behavior is understood.
