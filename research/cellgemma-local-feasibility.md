# CellGemma local feasibility and GSE167128 benchmark gate

## Question and conclusion

CellGemma runs on the project Mac using an isolated Python environment and 4-bit MPS inference. This establishes runtime feasibility only.

No defensible GSE167128 benchmark was run. The pinned release contains no matching decoder, and official guidance warns against transferring decoders across assay technologies or normalization methods [S222, S223, S224].

The result does not support a cEDS treatment candidate or a collagen V drug shortlist. No disease-specific activity, functional collagen V, or treatment efficacy was tested.

## Host, environment, and model provenance

The execution host is an Apple M1 Pro MacBook Pro with 16 GB unified memory and macOS 26.6.2 arm64. Python is version 3.14.5.

The model is `google/cellgemma-e4b`, pinned to Hugging Face revision `6212145e0131d3744171739ea5232afc6aaa7c76`. The model card identifies the license as Apache 2.0 [S223, S224].

Python package versions are frozen in [cellgemma-python-freeze.txt](cellgemma-python-freeze.txt). The full model cache remains outside Git at `~/.cache/eds-cellgemma-hf/hub`.

The official repository snapshot contained 51 files and occupied about 15 GB. Downloading it took 16 minutes and 47 seconds. The repository provides 13 decoder directories, including `tahoe` and `l1000`; it contains no GSE167128 decoder [S224].

## Bounded runtime smoke

The smoke follows Google's Tahoe Panobinostat example at 0.5 uM [S222]. It uses the official prompt format, Tahoe control cell, Tahoe mean-shift vector, and Tahoe expression decoder.

An automatic device map failed because Transformers attempted CPU or disk offload. Explicit MPS placement loaded the 4-bit model with BF16 computation.

The load took 11.3 seconds. Generating the official quickstart limit of 50 tokens took 101 seconds. The prompt had 4,128 tokens.

The output contained 25 signed gene entries. All 25 matched the Tahoe decoder gene universe. Neither COL5A1 nor COL5A2 appeared in this truncated output.

The reported collagen values are the Tahoe mean-shift baseline only. COL5A1 was −0.01390 and COL5A2 was −0.01085 on the model's normalized log1p expression scale.

These are not drug-specific residual predictions or conventional log2 fold changes. The model card specifies library-size normalization followed by log1p [S223]. The [smoke output](cellgemma-smoke-result.json) records this distinction.

Process peak RSS was 2.32 GB. MPS driver allocation after generation was 13.08 GB. During the run, system free-memory readings reached 25%, and swap use peaked near 9.38 GB of 10.24 GB.

The official full-generation setup allows 8,192 new tokens [S222, S223]. It was not attempted because the 50-token smoke was slow and already consumed 13.08 GB of MPS memory. Four-bit inference is documented as a demo mode without formal accuracy benchmarking [S222].

## GSE167128 compatibility assessment

GSE167128 is bulk RNAtag-seq in one non-cEDS dermal fibroblast line. It directly measures COL5A1 and COL5A2 in raw counts [S192, S193].

The CellGemma model card describes pseudobulked single-cell inputs, library-size normalization, and log1p transformation [S223]. Its L1000 fine-tuning data are a different bulk assay. The model card says decoders do not transfer across assays with different technology or normalization [S223].

The `l1000` mean-shift file contains COL5A1 and COL5A2 among 11,923 gene keys. Their presence does not establish direct measurement. The project’s LINCS audit classifies both as inferred rather than landmark measurements [E3].

GSE167128 has 75 conditions across three runs. Each condition appears in only one run, so a held-out comparison must preserve the same-run control structure. The existing primary analysis handles this confounding with separate run models [research/gse167128-analysis-plan.md](gse167128-analysis-plan.md).

The model card states that CellGemma was fine-tuned on LINCS L1000 and reports aggregate held-out benchmarks [S223]. The technical report describes synchronized chemical holdouts across four drug screens using normalized names and canonical SMILES [S225]. That procedure does not identify whether any GSE167128 compounds were held out.

The pinned repository's recursive 65-item listing contains no path with split, train, test, or manifest in its name [S224]. A public Hugging Face discussion requests exact identifiers, but does not establish their absence elsewhere [S226]. Compound-level training exposure and split membership could not be verified from the inspected report and pinned repository.

## Reproducibility

Download the exact model snapshot into an external cache:

```sh
HF_HOME="$HOME/.cache/eds-cellgemma-hf" python - <<'PY'
from pathlib import Path
from huggingface_hub import snapshot_download

snapshot_download(
    "google/cellgemma-e4b",
    revision="6212145e0131d3744171739ea5232afc6aaa7c76",
    cache_dir=str(Path.home() / ".cache/eds-cellgemma-hf/hub"),
)
PY
```

Run the bounded Tahoe smoke with the frozen environment:

```sh
python scripts/smoke_test_cellgemma.py \
  --cache-dir "$HOME/.cache/eds-cellgemma-hf/hub" \
  --output research/cellgemma-smoke-result.json
```

The script caps generation at 50 tokens and uses cached files only. The output is stochastic and may differ across hardware and library versions.

## Decision and next steps

Close the local feasibility task as complete with a negative benchmark decision. Do not rank interventions from the Tahoe smoke.

Reconsider a GSE167128 benchmark only with a matched decoder and mean-shift, prespecified held-out perturbations, training-overlap checks, and comparisons against no-change and mean-shift baselines.

The dataset can assess transcript prediction only. It cannot establish functional collagen V assembly, secretion, deposition, matrix function, or clinical efficacy.

Independent review corrected the interpretation of the collagen outputs and the L1000 gene coverage. Qualified human specialist review remains appropriate before experimental or clinical interpretation.
