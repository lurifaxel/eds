#!/usr/bin/env python3
"""Run the frozen, validation-only GSE167128 decoder ablation."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import platform
import resource
import sys
import time
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.statistical_gse167128_decoder import sha256_file
from scripts.train_gse167128_decoder import ExpressionDecoder


DEFAULT_DATA = ROOT / "research/gse167128-results/gse167128_decoder_preprocessing.npz"
DEFAULT_REFERENCE_DIR = ROOT / "research/gse167128-results/decoder"
DEFAULT_OUTPUT_DIR = ROOT / "research/gse167128-results/decoder-ablation"
SEEDS = (20261204, 20261205, 20261206)
VARIANTS = (
    {"name": "epochs20_batch4096_alpha50", "epochs": 20, "batch_size": 4096, "alpha": 50.0},
    {"name": "epochs10_batch512_alpha50", "epochs": 10, "batch_size": 512, "alpha": 50.0},
    {"name": "epochs10_batch512_alpha1", "epochs": 10, "batch_size": 512, "alpha": 1.0},
)
PANEL = ("COL1A1", "COL1A2", "COL3A1", "FN1", "ACTA2", "CTGF", "SERPINE1",
         "TGFB1", "HSPA1A", "HMOX1", "ATF4", "DDIT3", "CDKN1A", "MKI67")


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def atomic_json(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".partial")
    temporary.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def checkpoint_provenance(input_hash: str, code_hash: str) -> dict:
    return {
        "input_sha256": input_hash,
        "analysis_code_sha256": code_hash,
        "model_code_sha256": sha256_file(ROOT / "scripts/train_gse167128_decoder.py"),
        "python_version": platform.python_version(),
        "numpy_version": np.__version__,
        "torch_version": str(torch.__version__),
        "requirements_sha256": sha256_file(ROOT / "requirements-gse167128-neural.txt"),
        "python_version_pin_sha256": sha256_file(ROOT / ".python-version"),
    }


def checkpoint_matches_provenance(state: dict, expected: dict) -> bool:
    return state.get("checkpoint_provenance") == expected


def log_event(path: Path, message: str) -> None:
    line = json.dumps({"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "message": message})
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(message, flush=True)


def weighted_mse(predicted: torch.Tensor, target: torch.Tensor, alpha: float) -> torch.Tensor:
    weights = torch.where(predicted.abs() > target.abs(), alpha, 1.0)
    return (weights * (predicted - target).square()).mean()


def safe_corr(left: np.ndarray, right: np.ndarray) -> float | None:
    if np.std(left) == 0 or np.std(right) == 0:
        return None
    return float(np.corrcoef(left, right)[0, 1])


def retain_train_validation_rows(condition_splits: list[str], instance_condition_indices: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    retained_conditions = np.flatnonzero(np.isin(condition_splits, ("train", "validation")))
    source_to_retained = np.full(len(condition_splits), -1, dtype=np.int32)
    source_to_retained[retained_conditions] = np.arange(len(retained_conditions))
    instance_splits = np.asarray(condition_splits)[instance_condition_indices]
    retained_instances = np.isin(instance_splits, ("train", "validation"))
    remapped_instance_conditions = source_to_retained[instance_condition_indices[retained_instances]]
    return retained_conditions, retained_instances, remapped_instance_conditions


def profile_results(data: dict, deltas: np.ndarray, method: str, splits: list[str],
                    condition_keys: list[tuple[str, str]], genes: list[str]) -> list[dict]:
    gene_index = {gene: index for index, gene in enumerate(genes)}
    panel_indices = [gene_index[gene] for gene in PANEL]
    validation_indices = [i for i, split in enumerate(splits) if split == "validation"]
    results = []
    for i in validation_indices:
        observed = data["treatment_profiles"][i] - data["control_profiles"][i]
        predicted = data["condition_baselines"][i] + deltas[i] - data["control_profiles"][i]
        collagen = {}
        for gene in ("COL5A1", "COL5A2"):
            j = gene_index[gene]
            collagen[gene] = {"predicted_change": float(predicted[j]), "observed_change": float(observed[j])}
        results.append({
            "method": method,
            "run": condition_keys[i][0],
            "condition": condition_keys[i][1],
            "delta_rmse": float(np.sqrt(np.mean(np.square(predicted - observed)))),
            "delta_pearson": safe_corr(predicted, observed),
            "panel_delta_rmse": float(np.sqrt(np.mean(np.square(predicted[panel_indices] - observed[panel_indices])))),
            "collagen": collagen,
        })
    return results


def metric_summary(rows: list[dict]) -> dict:
    keys = ("delta_rmse", "delta_pearson", "panel_delta_rmse")
    result = {"validation_conditions": len(rows)}
    for key in keys:
        values = [row[key] for row in rows if row[key] is not None]
        result[f"mean_{key}"] = float(np.mean(values)) if values else None
    collagen = {}
    for gene in ("COL5A1", "COL5A2"):
        observed = np.asarray([row["collagen"][gene]["observed_change"] for row in rows])
        predicted = np.asarray([row["collagen"][gene]["predicted_change"] for row in rows])
        collagen[gene] = {
            "delta_rmse": float(np.sqrt(np.mean(np.square(predicted - observed)))),
            "direction_agreement": float(np.mean(np.sign(predicted) == np.sign(observed))),
        }
    result["collagen"] = collagen
    return result


def load_inputs(data_path: Path, reference_dir: Path) -> tuple[dict, list[str], list[tuple[str, str]], list[str], dict]:
    input_hash = sha256_file(data_path)
    with np.load(data_path, allow_pickle=False) as archive:
        source_splits = archive["condition_splits"].tolist()
        source_instance_conditions = archive["instance_condition_indices"]
        source_condition_indices, retained_instance_mask, remapped_instance_conditions = retain_train_validation_rows(
            source_splits, source_instance_conditions
        )
        data = {
            "genes": archive["genes"].copy(),
            "condition_runs": archive["condition_runs"][source_condition_indices].copy(),
            "condition_names": archive["condition_names"][source_condition_indices].copy(),
            "condition_splits": np.asarray(source_splits)[source_condition_indices],
            "features": archive["features"][retained_instance_mask].copy(),
            "instance_baselines": archive["instance_baselines"][retained_instance_mask].copy(),
            "instance_target_deltas": archive["instance_target_deltas"][retained_instance_mask].copy(),
            "instance_gene_indices": archive["instance_gene_indices"][retained_instance_mask].copy(),
            "instance_condition_indices": remapped_instance_conditions,
            "treatment_profiles": archive["treatment_profiles"][source_condition_indices].copy(),
            "control_profiles": archive["control_profiles"][source_condition_indices].copy(),
            "condition_baselines": archive["condition_baselines"][source_condition_indices].copy(),
        }
    genes = data["genes"].tolist()
    splits = data["condition_splits"].tolist()
    condition_keys = list(zip(data["condition_runs"].tolist(), data["condition_names"].tolist()))
    instance_splits = np.asarray(splits)[data["instance_condition_indices"]]
    train_mask = instance_splits == "train"
    validation_mask = instance_splits == "validation"
    if not train_mask.any() or not validation_mask.any():
        raise ValueError("Locked preprocessing must contain train and validation instances")

    artifacts_path = reference_dir / "gse167128_oracle_artifacts.json"
    artifacts = json.loads(artifacts_path.read_text(encoding="utf-8"))
    for key in ("model", "predictions"):
        path = ROOT / artifacts[key]["path"]
        if sha256_file(path) != artifacts[key]["sha256"]:
            raise ValueError(f"Reference {key} checksum differs from its manifest")
    checkpoint_path = ROOT / artifacts["model"]["path"]
    checkpoint = torch.load(checkpoint_path, map_location="cpu", weights_only=True)
    if checkpoint.get("preprocessing_sha256") != input_hash:
        raise ValueError("Reference decoder checkpoint belongs to different preprocessing inputs")
    return data, genes, condition_keys, splits, {
        "input_sha256": input_hash,
        "reference_checkpoint_path": str(checkpoint_path),
        "reference_checkpoint_sha256": artifacts["model"]["sha256"],
        "reference_predictions_path": str(ROOT / artifacts["predictions"]["path"]),
        "reference_predictions_sha256": artifacts["predictions"]["sha256"],
        "source_condition_indices": source_condition_indices.tolist(),
        "train_mask": train_mask,
        "validation_mask": validation_mask,
        "instance_splits": instance_splits,
    }


def fit_variant(data: dict, provenance: dict, output_dir: Path, variant: dict, seed: int,
                code_hash: str, fit_provenance: dict, log_path: Path) -> tuple[ExpressionDecoder, list[dict]]:
    checkpoint_path = output_dir / "checkpoints" / f"{variant['name']}_seed{seed}.pt"
    torch.manual_seed(seed)
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    model = ExpressionDecoder()
    optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)
    generator = torch.Generator(device="cpu").manual_seed(seed)
    history = []
    completed_epoch = 0
    if checkpoint_path.exists():
        state = torch.load(checkpoint_path, map_location="cpu", weights_only=True)
        if (state.get("input_sha256") != provenance["input_sha256"]
                or state.get("code_sha256") != code_hash
                or not checkpoint_matches_provenance(state, fit_provenance)
                or state.get("variant") != variant or state.get("seed") != seed):
            raise ValueError(f"Checkpoint provenance mismatch: {checkpoint_path}")
        model.load_state_dict(state["model_state"])
        optimizer.load_state_dict(state["optimizer_state"])
        generator.set_state(state["generator_state"])
        history = state["history"]
        completed_epoch = state["completed_epoch"]
        log_event(log_path, f"resume variant={variant['name']} seed={seed} completed_epoch={completed_epoch}")
    else:
        log_event(log_path, f"start variant={variant['name']} seed={seed} epochs={variant['epochs']}")

    instance_splits = provenance["instance_splits"]
    train_mask = instance_splits == "train"
    validation_mask = instance_splits == "validation"
    features = data["features"]
    baselines = data["instance_baselines"]
    targets = data["instance_target_deltas"]
    train_x = torch.from_numpy(features[train_mask])
    train_b = torch.from_numpy(baselines[train_mask])
    train_y = torch.from_numpy(targets[train_mask])
    val_x = torch.from_numpy(features[validation_mask])
    val_b = torch.from_numpy(baselines[validation_mask])
    val_y = torch.from_numpy(targets[validation_mask])
    for epoch in range(completed_epoch, variant["epochs"]):
        epoch_started = time.perf_counter()
        epoch_cpu_started = time.process_time()
        model.train()
        permutation = torch.randperm(len(train_x), generator=generator)
        for start in range(0, len(train_x), variant["batch_size"]):
            indices = permutation[start:start + variant["batch_size"]]
            optimizer.zero_grad()
            predicted = model(train_x[indices], train_b[indices]).flatten()
            loss = weighted_mse(predicted, train_y[indices], variant["alpha"])
            loss.backward()
            optimizer.step()

        model.eval()
        with torch.no_grad():
            train_pred = model(train_x, train_b).flatten()
            val_pred = model(val_x, val_b).flatten()
            epoch_record = {
                "epoch": epoch + 1,
                "train_weighted_mse": float(weighted_mse(train_pred, train_y, variant["alpha"])),
                "validation_weighted_mse": float(weighted_mse(val_pred, val_y, variant["alpha"])),
                "train_residual_rmse": float(torch.mean((train_pred - train_y).square()).sqrt()),
                "validation_residual_rmse": float(torch.mean((val_pred - val_y).square()).sqrt()),
                "train_sign_agreement": float((torch.sign(train_pred) == torch.sign(train_y)).float().mean()),
                "validation_sign_agreement": float((torch.sign(val_pred) == torch.sign(val_y)).float().mean()),
                "elapsed_seconds": time.perf_counter() - epoch_started,
                "cpu_seconds": time.process_time() - epoch_cpu_started,
            }
        history.append(epoch_record)
        state = {
            "input_sha256": provenance["input_sha256"],
            "code_sha256": code_hash,
            "checkpoint_provenance": fit_provenance,
            "variant": variant,
            "seed": seed,
            "completed_epoch": epoch + 1,
            "model_state": model.state_dict(),
            "optimizer_state": optimizer.state_dict(),
            "generator_state": generator.get_state(),
            "history": history,
        }
        checkpoint_path.parent.mkdir(parents=True, exist_ok=True)
        temporary = checkpoint_path.with_suffix(".partial.pt")
        torch.save(state, temporary)
        os.replace(temporary, checkpoint_path)
        log_event(log_path, f"saved variant={variant['name']} seed={seed} epoch={epoch + 1} train_loss={epoch_record['train_weighted_mse']:.7g} validation_loss={epoch_record['validation_weighted_mse']:.7g}")
    return model, history


def validation_deltas(data: dict, provenance: dict, model: ExpressionDecoder) -> np.ndarray:
    splits = provenance["instance_splits"]
    mask = splits == "validation"
    x = torch.from_numpy(data["features"][mask])
    baseline_values = torch.from_numpy(data["instance_baselines"][mask])
    condition_indices = data["instance_condition_indices"][mask]
    gene_indices = data["instance_gene_indices"][mask]
    model.eval()
    with torch.no_grad():
        values = model(x, baseline_values).flatten().numpy()
    deltas = np.zeros_like(data["condition_baselines"], dtype=np.float32)
    deltas[condition_indices, gene_indices] = values
    return deltas


def run(data_path: Path, reference_dir: Path, output_dir: Path) -> dict:
    started = time.perf_counter()
    cpu_started = time.process_time()
    code_hash = sha256_file(Path(__file__))
    data, genes, condition_keys, splits, provenance = load_inputs(data_path, reference_dir)
    fit_provenance = checkpoint_provenance(provenance["input_sha256"], code_hash)
    output_dir.mkdir(parents=True, exist_ok=True)
    log_path = output_dir / "training.log.jsonl"
    log_event(log_path, f"run start input_sha256={provenance['input_sha256']} code_sha256={code_hash} train and validation only")

    reference = torch.load(provenance["reference_checkpoint_path"], map_location="cpu", weights_only=True)
    reference_model = ExpressionDecoder()
    reference_model.load_state_dict(reference["state_dict"])
    reference_delta = validation_deltas(data, provenance, reference_model)
    all_runs = [{"variant": "saved_reference_epoch1_batch4096_alpha50", "seed": reference["random_seed"],
                 "history": [{"epoch": 1, "training_loss_by_batch": reference["training_loss_by_batch"]}],
                 "metrics": metric_summary(profile_results(data, reference_delta, "legacy_decoder", splits, condition_keys, genes)),
                 "checkpoint_sha256": provenance["reference_checkpoint_sha256"]}]
    per_condition = profile_results(data, np.zeros_like(reference_delta), "mean_shift", splits, condition_keys, genes)
    baseline_rows = [per_condition]
    predictions = np.load(provenance["reference_predictions_path"], allow_pickle=False)
    validation_idx = np.asarray([label == "validation" for label in splits])
    validation_indices = np.flatnonzero(np.asarray(splits) == "validation")
    validation_source_indices = np.asarray(provenance["source_condition_indices"])[validation_indices]
    for method, key in (("rank_to_effect", "rank_to_effect_deltas"), ("ridge", "ridge_deltas")):
        delta = np.zeros_like(data["condition_baselines"])
        delta[validation_indices] = predictions[key][validation_source_indices]
        baseline_rows.append(profile_results(data, delta, method, splits, condition_keys, genes))

    for variant in VARIANTS:
        for seed in SEEDS:
            model, history = fit_variant(
                data, provenance, output_dir, variant, seed, code_hash, fit_provenance, log_path
            )
            deltas = validation_deltas(data, provenance, model)
            method = f"{variant['name']}_seed{seed}"
            rows = profile_results(data, deltas, method, splits, condition_keys, genes)
            checkpoint = output_dir / "checkpoints" / f"{variant['name']}_seed{seed}.pt"
            record = {
                "variant": variant["name"],
                "seed": seed,
                "epochs": variant["epochs"],
                "batch_size": variant["batch_size"],
                "alpha": variant["alpha"],
                "history": history,
                "metrics": metric_summary(rows),
                "checkpoint_sha256": sha256_file(checkpoint),
                "checkpoint_provenance": fit_provenance,
            }
            all_runs.append(record)
            baseline_rows.append(rows)
            atomic_json(output_dir / "completed_runs.json", {
                "runs": all_runs,
                "input_sha256": provenance["input_sha256"],
                "analysis_code_sha256": code_hash,
                "checkpoint_provenance": fit_provenance,
            })
            log_event(log_path, f"completed variant={variant['name']} seed={seed} validation_rmse={record['metrics']['mean_delta_rmse']:.7g}")

    baseline_summaries = {name: metric_summary(rows) for name, rows in zip(("mean_shift", "rank_to_effect", "ridge"), baseline_rows)}
    summaries = {}
    for variant in VARIANTS:
        variant_runs = [row for row in all_runs if row["variant"] == variant["name"]]
        summaries[variant["name"]] = {}
        for metric in ("mean_delta_rmse", "mean_delta_pearson", "mean_panel_delta_rmse"):
            values = [row["metrics"][metric] for row in variant_runs]
            summaries[variant["name"]][metric] = {
                "mean_across_seeds": float(np.mean(values)),
                "sd_across_seeds": float(np.std(values, ddof=1)),
                "per_seed": values,
            }

    flattened = []
    for rows in baseline_rows:
        for row in rows:
            flattened.append({key: value for key, value in row.items() if key != "collagen"} | {
                "COL5A1_predicted_change": row["collagen"]["COL5A1"]["predicted_change"],
                "COL5A1_observed_change": row["collagen"]["COL5A1"]["observed_change"],
                "COL5A2_predicted_change": row["collagen"]["COL5A2"]["predicted_change"],
                "COL5A2_observed_change": row["collagen"]["COL5A2"]["observed_change"],
            })
    per_condition_path = output_dir / "validation_per_condition.csv"
    with per_condition_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(flattened[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(flattened)
    report = {
        "status": "exploratory train-validation ablation; test conditions not evaluated",
        "input_sha256": provenance["input_sha256"],
        "analysis_code_sha256": code_hash,
        "checkpoint_provenance": fit_provenance,
        "reference_checkpoint_sha256": provenance["reference_checkpoint_sha256"],
        "reference_predictions_sha256": provenance["reference_predictions_sha256"],
        "neural_requirements_sha256": sha256_file(ROOT / "requirements-gse167128-neural.txt"),
        "python_version_pin_sha256": sha256_file(ROOT / ".python-version"),
        "python": platform.python_version(),
        "numpy": np.__version__,
        "torch": torch.__version__,
        "device": "cpu",
        "torch_threads": 1,
        "train_conditions": int(sum(split == "train" for split in splits)),
        "validation_conditions": int(sum(split == "validation" for split in splits)),
        "train_instances": int(provenance["train_mask"].sum()),
        "validation_instances": int(provenance["validation_mask"].sum()),
        "test_outcomes_used_for_fitting_or_metrics": False,
        "partition_access": "Only train and validation rows are retained for downstream calculations. The source NPZ stores all partitions together.",
        "variants": list(VARIANTS),
        "seeds": list(SEEDS),
        "baseline_validation": baseline_summaries,
        "seed_summaries": summaries,
        "runs": all_runs,
        "fitted_model_elapsed_seconds": float(sum(
            epoch["elapsed_seconds"] for row in all_runs for epoch in row["history"]
            if isinstance(epoch, dict) and "elapsed_seconds" in epoch
        )),
        "fitted_model_cpu_seconds": float(sum(
            epoch["cpu_seconds"] for row in all_runs for epoch in row["history"]
            if isinstance(epoch, dict) and "cpu_seconds" in epoch
        )),
        "per_condition_metrics_path": str(per_condition_path),
        "per_condition_metrics_sha256": sha256_file(per_condition_path),
        "run_log_path": str(log_path),
        "run_log_sha256": sha256_file(log_path),
        "elapsed_seconds": time.perf_counter() - started,
        "cpu_seconds": time.process_time() - cpu_started,
        "max_rss_mb": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / (1024 * 1024 if platform.system() == "Darwin" else 1024),
        "interpretation_limit": "Seven validation conditions from one non-cEDS GM00942 line; variants are exploratory and not independent confirmation.",
    }
    atomic_json(output_dir / "decoder_ablation_metrics.json", report)
    return report


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA)
    parser.add_argument("--reference-dir", type=Path, default=DEFAULT_REFERENCE_DIR)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()
    print(json.dumps(run(args.data, args.reference_dir, args.output_dir), indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
