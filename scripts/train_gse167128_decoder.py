#!/usr/bin/env python3
"""Fit the assay-specific oracle decoder and locked train-only baselines."""

import argparse
import hashlib
import json
import platform
import resource
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import torch
from torch import nn


ALPHA = 50.0
BATCH_SIZE = 4096
EPOCHS = 1
LEARNING_RATE = 1e-3
SEED = 20261204
RIDGE_ALPHA = 10.0
ECM_STRESS_GENES = (
    "COL1A1", "COL1A2", "COL3A1", "FN1", "ACTA2", "CTGF", "SERPINE1",
    "TGFB1", "HSPA1A", "HMOX1", "ATF4", "DDIT3", "CDKN1A", "MKI67",
)


class ExpressionDecoder(nn.Module):
    def __init__(self):
        super().__init__()
        layers = [nn.BatchNorm1d(13)]
        width = 13
        for hidden in (32, 32, 32):
            layers.extend((nn.Linear(width, hidden), nn.ReLU()))
            width = hidden
        layers.append(nn.Linear(width, 1))
        self.mlp = nn.Sequential(*layers)

    def forward(self, features, baseline):
        eps = 1e-6
        control = baseline.view(-1, 1)
        raw = self.mlp(torch.cat((features, control), dim=1))
        safe = control - torch.where(raw >= 0, eps, -eps)
        exp_term = (raw / safe).clamp(max=88.0)
        negative = safe * (torch.exp(exp_term) - 1.0)
        return torch.where(raw > 0, raw, negative) + eps


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def asymmetric_mse(predicted, target):
    weight = torch.where(predicted.abs() > target.abs(), ALPHA, 1.0)
    return (weight * (predicted - target).square()).mean()


def fit_rank_lookup(features, targets):
    table = {}
    fallback = {}
    for direction in (0, 1):
        mask = np.rint(features[:, 0]).astype(int) == direction
        if not np.any(mask):
            fallback[direction] = 0.0
            continue
        fallback[direction] = float(np.mean(np.abs(targets[mask])))
        ranks = np.rint(features[mask, 1]).astype(int)
        values = np.abs(targets[mask])
        for rank in np.unique(ranks):
            table[(direction, int(rank))] = float(values[ranks == rank].mean())
    return table, fallback


def apply_rank_lookup(features, table, fallback):
    output = np.zeros(len(features), dtype=np.float32)
    for i, row in enumerate(features):
        direction = int(round(float(row[0])))
        rank = int(round(float(row[1])))
        magnitude = table.get((direction, rank), fallback[direction])
        output[i] = magnitude if direction == 1 else -magnitude
    return output


def fit_ridge(features, baselines, targets):
    x = np.column_stack((features, baselines)).astype(np.float64)
    mean = x.mean(axis=0)
    scale = x.std(axis=0)
    scale[scale == 0] = 1.0
    z = (x - mean) / scale
    design = np.column_stack((np.ones(len(z)), z))
    penalty = np.eye(design.shape[1], dtype=np.float64) * RIDGE_ALPHA
    penalty[0, 0] = 0.0
    coefficients = np.linalg.solve(design.T @ design + penalty, design.T @ targets.astype(np.float64))
    return mean, scale, coefficients


def apply_ridge(features, baselines, state):
    mean, scale, coefficients = state
    x = np.column_stack((features, baselines)).astype(np.float64)
    z = (x - mean) / scale
    design = np.column_stack((np.ones(len(z)), z))
    return (design @ coefficients).astype(np.float32)


def safe_corr(left, right):
    if np.std(left) == 0 or np.std(right) == 0:
        return None
    return float(np.corrcoef(left, right)[0, 1])


def bootstrap_mean_ci(values, seed, n_boot=2000):
    values = np.asarray(values, dtype=np.float64)
    values = values[np.isfinite(values)]
    if not len(values):
        return [None, None]
    rng = np.random.default_rng(seed)
    means = np.mean(rng.choice(values, size=(n_boot, len(values)), replace=True), axis=1)
    return [float(np.quantile(means, 0.025)), float(np.quantile(means, 0.975))]


def evaluate_profiles(method, deltas, split_mask, genes, condition_keys, treatment, control, baseline):
    results = []
    gene_index = {gene: i for i, gene in enumerate(genes)}
    for condition_i in np.flatnonzero(split_mask):
        predicted = baseline[condition_i].copy()
        if deltas is not None:
            predicted += deltas[condition_i]
        truth = treatment[condition_i]
        observed_change = truth - control[condition_i]
        predicted_change = predicted - control[condition_i]
        panel_indices = [gene_index[g] for g in ECM_STRESS_GENES if g in gene_index]
        collagen = {}
        for gene in ("COL5A1", "COL5A2"):
            i = gene_index[gene]
            collagen[gene] = {
                "predicted_change": float(predicted_change[i]),
                "observed_change": float(observed_change[i]),
            }
        results.append({
            "run": condition_keys[condition_i][0],
            "condition": condition_keys[condition_i][1],
            "delta_pearson": safe_corr(predicted_change, observed_change),
            "delta_rmse": float(np.sqrt(np.mean((predicted_change - observed_change) ** 2))),
            "expression_rmse": float(np.sqrt(np.mean((predicted - truth) ** 2))),
            "panel_delta_rmse": float(np.sqrt(np.mean((predicted_change[panel_indices] - observed_change[panel_indices]) ** 2))),
            "collagen": collagen,
        })
    return results


def summarize(results, seed):
    pearsons = np.asarray([row["delta_pearson"] for row in results if row["delta_pearson"] is not None], dtype=np.float64)
    out = {
        "conditions": len(results),
        "mean_condition_delta_pearson": float(np.mean(pearsons)) if len(pearsons) else None,
        "median_condition_delta_pearson": float(np.median(pearsons)) if len(pearsons) else None,
        "mean_delta_pearson_bootstrap_95ci": bootstrap_mean_ci(pearsons, seed),
        "mean_condition_delta_rmse": float(np.mean([x["delta_rmse"] for x in results])),
        "delta_rmse_bootstrap_95ci": bootstrap_mean_ci([x["delta_rmse"] for x in results], seed + 1),
        "mean_condition_expression_rmse": float(np.mean([x["expression_rmse"] for x in results])),
        "mean_condition_panel_delta_rmse": float(np.mean([x["panel_delta_rmse"] for x in results])),
    }
    collagen = {}
    for gene in ("COL5A1", "COL5A2"):
        observed = np.asarray([x["collagen"][gene]["observed_change"] for x in results], dtype=np.float64)
        predicted = np.asarray([x["collagen"][gene]["predicted_change"] for x in results], dtype=np.float64)
        collagen[gene] = {
            "conditions": len(observed),
            "delta_pearson": safe_corr(predicted, observed),
            "delta_rmse": float(np.sqrt(np.mean((predicted - observed) ** 2))),
            "delta_mae": float(np.mean(np.abs(predicted - observed))),
            "direction_agreement": float(np.mean(np.sign(predicted) == np.sign(observed))),
        }
    out["collagen_genes"] = collagen
    return out


def fit_and_evaluate(data_path, output_dir, force_fit=False):
    start = time.perf_counter()
    npz = np.load(data_path, allow_pickle=False)
    genes = npz["genes"].tolist()
    runs = npz["condition_runs"].tolist()
    names = npz["condition_names"].tolist()
    condition_keys = list(zip(runs, names))
    condition_splits = npz["condition_splits"].tolist()
    treatment = npz["treatment_profiles"]
    control = npz["control_profiles"]
    baseline = npz["condition_baselines"]
    features = npz["features"]
    instance_baselines = npz["instance_baselines"]
    targets = npz["instance_target_deltas"]
    instance_genes = npz["instance_gene_indices"]
    instance_conditions = npz["instance_condition_indices"]

    train_mask = np.asarray([condition_splits[i] == "train" for i in instance_conditions])
    if not np.any(train_mask):
        raise ValueError("No training instances in locked split")
    train_x = features[train_mask]
    train_baselines = instance_baselines[train_mask]
    train_y = targets[train_mask]
    torch.manual_seed(SEED)
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    model = ExpressionDecoder()
    output_dir.mkdir(parents=True, exist_ok=True)
    model_path = output_dir / "gse167128_oracle_decoder.pt"
    input_hash = sha256(data_path)
    reused_model = model_path.exists() and not force_fit
    if reused_model:
        checkpoint = torch.load(model_path, map_location="cpu", weights_only=True)
        if checkpoint.get("preprocessing_sha256") != input_hash:
            raise ValueError("Saved decoder checkpoint belongs to different preprocessing inputs")
        model.load_state_dict(checkpoint["state_dict"])
        batch_losses = checkpoint["training_loss_by_batch"]
    else:
        optimizer = torch.optim.Adam(model.parameters(), lr=LEARNING_RATE)
        rng = np.random.default_rng(SEED)
        order = rng.permutation(len(train_x))
        model.train()
        batch_losses = []
        for start_i in range(0, len(order), BATCH_SIZE):
            indices = order[start_i:start_i + BATCH_SIZE]
            optimizer.zero_grad()
            pred = model(torch.from_numpy(train_x[indices]), torch.from_numpy(train_baselines[indices])).flatten()
            target = torch.from_numpy(train_y[indices])
            loss = asymmetric_mse(pred, target)
            loss.backward()
            optimizer.step()
            batch_losses.append(float(loss.detach()))
        torch.save({
            "state_dict": model.state_dict(), "input_dim": 12, "hidden_dims": [32, 32, 32],
            "preprocessing_sha256": input_hash, "random_seed": SEED,
            "training_loss_by_batch": batch_losses, "epochs": EPOCHS,
            "batch_size": BATCH_SIZE, "learning_rate": LEARNING_RATE,
            "asymmetric_overprediction_weight": ALPHA,
        }, model_path)
    model_hash = sha256(model_path)
    model.eval()

    rank_table, rank_fallback = fit_rank_lookup(train_x, train_y)
    ridge_state = fit_ridge(train_x, train_baselines, train_y)
    ranked_delta = np.zeros((len(condition_keys), len(genes)), dtype=np.float32)
    ridge_delta = np.zeros_like(ranked_delta)
    decoder_delta = np.zeros_like(ranked_delta)
    prediction = model(torch.from_numpy(features), torch.from_numpy(instance_baselines)).detach().numpy().flatten()
    ridge_prediction = apply_ridge(features, instance_baselines, ridge_state)
    rank_prediction = apply_rank_lookup(features, rank_table, rank_fallback)
    for i, (condition_i, gene_i) in enumerate(zip(instance_conditions, instance_genes)):
        decoder_delta[condition_i, gene_i] = prediction[i]
        ridge_delta[condition_i, gene_i] = max(float(ridge_prediction[i]), -float(instance_baselines[i]))
        ranked_delta[condition_i, gene_i] = max(float(rank_prediction[i]), -float(baseline[condition_i, gene_i]))

    all_results = {}
    per_condition = []
    for split_name in ("validation", "test"):
        split_mask = np.asarray([label == split_name for label in condition_splits])
        methods = {
            "mean_shift": None,
            "rank_to_effect": ranked_delta,
            "ridge": ridge_delta,
            "expression_decoder": decoder_delta,
        }
        split_results = {}
        raw_results = {}
        for method_i, (method, deltas) in enumerate(methods.items()):
            method_results = evaluate_profiles(method, deltas, split_mask, genes, condition_keys, treatment, control, baseline)
            raw_results[method] = method_results
            split_results[method] = summarize(method_results, SEED + method_i)
            for row in method_results:
                per_condition.append({"split": split_name, "method": method, **{k: v for k, v in row.items() if k != "collagen"},
                                     "COL5A1_predicted_change": row["collagen"]["COL5A1"]["predicted_change"],
                                     "COL5A1_observed_change": row["collagen"]["COL5A1"]["observed_change"],
                                     "COL5A2_predicted_change": row["collagen"]["COL5A2"]["predicted_change"],
                                     "COL5A2_observed_change": row["collagen"]["COL5A2"]["observed_change"]})
        reference = raw_results["mean_shift"]
        for method, method_results in raw_results.items():
            if method == "mean_shift":
                continue
            pearson_differences = [
                current["delta_pearson"] - base["delta_pearson"]
                for current, base in zip(method_results, reference)
                if current["delta_pearson"] is not None and base["delta_pearson"] is not None
            ]
            rmse_reductions = [base["delta_rmse"] - current["delta_rmse"] for current, base in zip(method_results, reference)]
            split_results[method]["paired_improvement_over_mean_shift"] = {
                "mean_condition_delta_pearson_difference": float(np.mean(pearson_differences)) if pearson_differences else None,
                "delta_pearson_difference_bootstrap_95ci": bootstrap_mean_ci(pearson_differences, SEED + 100 + len(method)),
                "mean_condition_delta_rmse_reduction": float(np.mean(rmse_reductions)),
                "delta_rmse_reduction_bootstrap_95ci": bootstrap_mean_ci(rmse_reductions, SEED + 200 + len(method)),
            }
        all_results[split_name] = split_results

    predictions_path = output_dir / "gse167128_oracle_predictions.npz"
    np.savez_compressed(
        predictions_path,
        genes=np.asarray(genes),
        condition_runs=np.asarray(runs),
        condition_names=np.asarray(names),
        condition_splits=np.asarray(condition_splits),
        treatment_profiles=treatment,
        control_profiles=control,
        condition_baselines=baseline,
        mean_shift_deltas=np.zeros_like(baseline),
        rank_to_effect_deltas=ranked_delta,
        ridge_deltas=ridge_delta,
        decoder_deltas=decoder_delta,
    )
    import csv
    per_condition_path = output_dir / "gse167128_oracle_per_condition.csv"
    with per_condition_path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(per_condition[0]))
        writer.writeheader()
        writer.writerows(per_condition)
    rss_mb = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024 / 1024
    report = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "input_npz": str(data_path),
        "input_sha256": input_hash,
        "model_sha256": model_hash,
        "predictions_sha256": sha256(predictions_path),
        "python": platform.python_version(),
        "numpy": np.__version__,
        "torch": torch.__version__,
        "device": "cpu",
        "random_seed": SEED,
        "training_instances": int(train_mask.sum()),
        "training_condition_count": int(sum(s == "train" for s in condition_splits)),
        "training_loss_by_batch": batch_losses,
        "model_checkpoint_reused": reused_model,
        "architecture": {"input_features": 12, "baseline_scalar": True, "batch_norm_features": 13, "hidden_dims": [32, 32, 32], "activation": "ReLU", "epochs": EPOCHS, "batch_size": BATCH_SIZE, "optimizer": "Adam", "learning_rate": LEARNING_RATE, "asymmetric_overprediction_weight": ALPHA},
        "rank_to_effect": "Training-set mean absolute residual by direction and exact rank; unseen ranks use the training direction-wide mean.",
        "ridge": {"alpha": RIDGE_ALPHA, "features": "12 oracle features plus baseline expression, standardized on training instances; unpenalized intercept"},
        "results": all_results,
        "outputs": {"predictions": str(predictions_path), "per_condition_metrics": str(per_condition_path)},
        "elapsed_seconds": time.perf_counter() - start,
        "max_rss_mb": rss_mb,
        "interpretation_limit": "Oracle rankings use measured responses; this tests only the expression decoder. The held-out split is 11 conditions from the same donor-derived line and known runs.",
    }
    report_path = output_dir / "gse167128_oracle_metrics.json"
    report_path.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    artifacts = {
        "model": {"path": str(model_path), "sha256": model_hash},
        "predictions": {"path": str(predictions_path), "sha256": sha256(predictions_path)},
        "per_condition_metrics": {"path": str(per_condition_path), "sha256": sha256(per_condition_path)},
        "metrics": {"path": str(report_path), "sha256": sha256(report_path)},
    }
    (output_dir / "gse167128_oracle_artifacts.json").write_text(json.dumps(artifacts, indent=2) + "\n")
    print(json.dumps({"training_instances": report["training_instances"], "results": all_results, "elapsed_seconds": report["elapsed_seconds"], "max_rss_mb": rss_mb}, indent=2, allow_nan=False))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("preprocessed_npz", type=Path)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--force-fit", action="store_true", help="Ignore and replace any compatible fitted checkpoint")
    args = parser.parse_args()
    fit_and_evaluate(args.preprocessed_npz, args.output_dir, force_fit=args.force_fit)


if __name__ == "__main__":
    main()
