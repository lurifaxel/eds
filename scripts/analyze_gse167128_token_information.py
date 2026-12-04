#!/usr/bin/env python3
"""Bounded oracle-only analysis of filtering, ranking, and list truncation."""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.prepare_gse167128_decoder import load_mapping
from scripts.statistical_gse167128_decoder import (
    apply_rank_lookup,
    apply_ridge,
    fit_rank_lookup,
    fit_ridge,
    sha256_file,
)


DEFAULT_DATA = ROOT / "research/gse167128-results/gse167128_decoder_preprocessing.npz"
DEFAULT_STATS = ROOT / "research/gse167128-results/gse167128_cached_all_gene_stats.csv.gz"
DEFAULT_MAPPING = ROOT / "research/gse167128-results/ensembl-grch37-release116.csv.gz"
DEFAULT_CACHE = ROOT / "research/gse167128-results/cache"
DEFAULT_OUTPUT = ROOT / "research/gse167128-results/token-information"
DEFAULT_TOKEN_COSTS = DEFAULT_OUTPUT / "cellgemma_tokenizer_costs.json"
THRESHOLDS = (0.05, 0.10, 0.25, 0.50, 1.00)
CAPS = (25, 50, 100, 250, None)
MODEL_TOKEN_CAPS = (50,)
PANEL = ("COL1A1", "COL1A2", "COL3A1", "FN1", "ACTA2", "CTGF", "SERPINE1", "TGFB1",
         "HSPA1A", "HMOX1", "ATF4", "DDIT3", "CDKN1A", "MKI67")


def export_cached_statistics(cache_dir: Path, mapping_path: Path, output_path: Path,
                             preprocessing_path: Path = DEFAULT_DATA) -> None:
    genes, id_to_index, _ = load_mapping(mapping_path)
    gene_ids = [None] * len(genes)
    for gene_id, index in id_to_index.items():
        gene_ids[index] = gene_id
    if any(value is None for value in gene_ids):
        raise ValueError("Mapped gene order does not resolve to Ensembl identifiers")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="gse167128-token-info-") as temp_dir:
        ids_path = Path(temp_dir) / "gene_ids.txt"
        ids_path.write_text("\n".join(gene_ids) + "\n", encoding="utf-8")
        exporter = ROOT / "scripts/export_gse167128_cached_contrasts.R"
        subprocess.run(["Rscript", str(exporter), str(cache_dir), str(ids_path), str(output_path)], check=True)
    cache_files = sorted(cache_dir.rglob("primary-contrast-*.rds"))
    if len(cache_files) != 55:
        raise ValueError(f"Expected 55 cached primary contrasts, found {len(cache_files)}")
    preprocessing_manifest_path = preprocessing_path.with_suffix(".json")
    preprocessing_manifest = json.loads(preprocessing_manifest_path.read_text(encoding="utf-8"))
    expected_cache_hashes = preprocessing_manifest.get("primary_contrast_cache_sha256", {})
    observed_cache_hashes = {
        str(path.relative_to(cache_dir)): sha256_file(path) for path in cache_files
    }
    if expected_cache_hashes != observed_cache_hashes:
        raise ValueError("Cached contrasts differ from checksums recorded during preprocessing")
    manifest = {
        "cache_files": observed_cache_hashes,
        "cache_count": len(cache_files),
        "preprocessing_manifest_sha256": sha256_file(preprocessing_manifest_path),
        "mapping_sha256": sha256_file(mapping_path),
        "export_code_sha256": sha256_file(ROOT / "scripts/export_gse167128_cached_contrasts.R"),
        "gene_statistics_sha256": sha256_file(output_path),
        "provenance": "Read-only extraction of saved DESeq2 result data.frames; no model or contrast was fitted.",
    }
    output_path.with_suffix(output_path.suffix + ".json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )


def load_stats(path: Path, id_to_index: dict[str, int]) -> dict[tuple[str, str], dict[int, tuple[float, float]]]:
    result: dict[tuple[str, str], dict[int, tuple[float, float]]] = {}
    with gzip.open(path, "rt", newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            key = (row["run"], row["condition"])
            index = id_to_index.get(row["gene_id"])
            if index is None:
                continue
            padj = float(row["padj"]) if row["padj"] else float("nan")
            lfc = float(row["log2FoldChange"]) if row["log2FoldChange"] else float("nan")
            result.setdefault(key, {})[index] = (padj, lfc)
    return result


def select_ranked_indices(residual: np.ndarray, stats: dict[int, tuple[float, float]], threshold: float,
                          cap: int | None, gene_ids: list[str], gene_costs: dict[str, dict],
                          token_budget: int | None = None) -> tuple[np.ndarray, np.ndarray, int]:
    selected = []
    for index, (padj, _) in stats.items():
        if np.isfinite(padj) and padj < threshold and residual[index] != 0:
            selected.append(index)
    selected.sort(key=lambda i: (-abs(float(residual[i])), gene_ids[i]))
    if cap is not None:
        selected = selected[:cap]
    model_tokens_used = 0
    if token_budget is not None:
        token_limited = []
        for index in selected:
            sign = "up" if residual[index] > 0 else "down"
            position = "first" if not token_limited else "after_space"
            token_cost = gene_costs[gene_ids[index]][f"{sign}_{position}_token_count"]
            if model_tokens_used + token_cost > token_budget:
                break
            token_limited.append(index)
            model_tokens_used += token_cost
        selected = token_limited
    else:
        for position, index in enumerate(selected):
            sign = "up" if residual[index] > 0 else "down"
            prefix = "first" if position == 0 else "after_space"
            model_tokens_used += gene_costs[gene_ids[index]][f"{sign}_{prefix}_token_count"]
    up = [i for i in selected if residual[i] > 0]
    down = [i for i in selected if residual[i] < 0]
    ordered = up + down
    features = []
    for direction, indices in ((1.0, up), (0.0, down)):
        for rank, _ in enumerate(indices):
            features.append([direction, float(rank), float(len(up)), float(len(down)),
                             0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0])
    return (np.asarray(ordered, dtype=np.int32),
            np.asarray(features, dtype=np.float32).reshape((-1, 12)), model_tokens_used)


def pearson(left: np.ndarray, right: np.ndarray) -> float | None:
    if np.std(left) == 0 or np.std(right) == 0:
        return None
    return float(np.corrcoef(left, right)[0, 1])


def rmse(left: np.ndarray, right: np.ndarray) -> float:
    return float(np.sqrt(np.mean(np.square(left - right))))


def analyse(data_path: Path, stats_path: Path, mapping_path: Path, token_costs_path: Path, output_dir: Path) -> dict:
    data_hash = sha256_file(data_path)
    stats_hash = sha256_file(stats_path)
    stats_manifest_path = stats_path.with_suffix(stats_path.suffix + ".json")
    if not stats_manifest_path.exists():
        raise ValueError("Cached gene statistics require their provenance sidecar")
    preprocessing_manifest_path = data_path.with_suffix(".json")
    if not preprocessing_manifest_path.exists():
        raise ValueError("Preprocessing artifact requires its provenance sidecar")
    preprocessing_manifest = json.loads(preprocessing_manifest_path.read_text(encoding="utf-8"))
    if preprocessing_manifest.get("output_npz_sha256") != data_hash:
        raise ValueError("Preprocessing matrix checksum does not match its provenance sidecar")
    stats_manifest = json.loads(stats_manifest_path.read_text(encoding="utf-8"))
    preprocessing_manifest_hash = sha256_file(preprocessing_manifest_path)
    if stats_manifest.get("preprocessing_manifest_sha256") != preprocessing_manifest_hash:
        raise ValueError("Cached gene statistics were exported from a different preprocessing manifest")
    stats_manifest_hash = sha256_file(stats_manifest_path) if stats_manifest_path.exists() else None
    mapping_hash = sha256_file(mapping_path)
    code_hash = sha256_file(Path(__file__))
    decoder_code_hash = sha256_file(ROOT / "scripts/statistical_gse167128_decoder.py")
    mapping_code_hash = sha256_file(ROOT / "scripts/prepare_gse167128_decoder.py")
    export_code_hash = sha256_file(ROOT / "scripts/export_gse167128_cached_contrasts.R")
    tokenizer_costs_hash = sha256_file(token_costs_path)
    tokenizer_export_code_hash = sha256_file(ROOT / "scripts/export_gse167128_tokenizer_costs.py")
    runtime_versions = {"python": sys.version.split()[0], "numpy": np.__version__}
    sidecar = output_dir / "token_information.json"
    metrics_path = output_dir / "token_information_metrics.csv"
    per_condition_path = output_dir / "token_information_per_condition.csv"
    model_path = output_dir / "token_information_train_models.npz"
    prediction_path = output_dir / "token_information_predictions.npz"
    if (sidecar.exists() and metrics_path.exists() and per_condition_path.exists()
            and model_path.exists() and prediction_path.exists()):
        old = json.loads(sidecar.read_text(encoding="utf-8"))
        if (old.get("preprocessing_sha256") == data_hash and old.get("statistics_sha256") == stats_hash
                and old.get("mapping_sha256") == mapping_hash and old.get("analysis_code_sha256") == code_hash
                and old.get("statistics_manifest_sha256") == stats_manifest_hash
                and old.get("preprocessing_manifest_sha256") == preprocessing_manifest_hash
                and old.get("export_code_sha256") == export_code_hash
                and old.get("decoder_code_sha256") == decoder_code_hash
                and old.get("mapping_code_sha256") == mapping_code_hash
                and old.get("tokenizer_costs_sha256") == tokenizer_costs_hash
                and old.get("tokenizer_export_code_sha256") == tokenizer_export_code_hash
                and old.get("runtime_versions") == runtime_versions
                and old.get("models_sha256") == sha256_file(model_path)
                and old.get("metrics_sha256") == sha256_file(metrics_path)
                and old.get("per_condition_metrics_sha256") == sha256_file(per_condition_path)
                and old.get("predictions_sha256") == sha256_file(prediction_path)):
            old["reused_existing_analysis"] = True
            return old

    if stats_manifest.get("gene_statistics_sha256") != stats_hash:
        raise ValueError("Cached gene statistics checksum does not match their provenance sidecar")
    if stats_manifest.get("mapping_sha256") != mapping_hash or stats_manifest.get("export_code_sha256") != export_code_hash:
        raise ValueError("Cached gene statistics provenance differs from current mapping or exporter")
    token_costs_record = json.loads(token_costs_path.read_text(encoding="utf-8"))
    if token_costs_record.get("preprocessing_sha256") != data_hash:
        raise ValueError("Tokenizer cost artifact belongs to different preprocessing inputs")
    tokenizer_costs = token_costs_record["gene_costs"]
    genes, id_to_index, _ = load_mapping(mapping_path)
    stats = load_stats(stats_path, id_to_index)
    with np.load(data_path, allow_pickle=False) as source:
        source_genes = source["genes"].tolist()
        if source_genes != genes:
            raise ValueError("Mapping gene order differs from locked preprocessing")
        runs = source["condition_runs"].tolist()
        names = source["condition_names"].tolist()
        splits = source["condition_splits"].tolist()
        residuals = source["residual_profiles"].copy()
        treatment = source["treatment_profiles"].copy()
        control = source["control_profiles"].copy()
        baseline = source["condition_baselines"].copy()
        mean_shift = source["mean_delta_global"].copy()
    keys = list(zip(runs, names))
    if set(stats) != set(keys):
        raise ValueError(f"Statistics conditions do not match preprocessing: {set(keys) ^ set(stats)}")
    gene_index = {gene: i for i, gene in enumerate(genes)}
    gene_ids = [None] * len(genes)
    for gene_id, index in id_to_index.items():
        gene_ids[index] = gene_id
    if any(value is None for value in gene_ids):
        raise ValueError("Mapped gene order does not resolve to Ensembl identifiers")
    gene_costs_by_id = {gene_ids[index]: tokenizer_costs[gene]
                        for index, gene in enumerate(genes)}
    panel_indices = [gene_index[g] for g in PANEL if g in gene_index]
    collagen_indices = [gene_index[g] for g in ("COL5A1", "COL5A2")]
    model_records = {}
    rows = []
    per_condition_rows = []
    arrays = {}

    configurations = [("gene_entries", cap, None) for cap in CAPS]
    configurations.extend(("model_tokens", None, cap) for cap in MODEL_TOKEN_CAPS)
    for threshold in THRESHOLDS:
        for cap_mode, cap, token_budget in configurations:
            cap_value = "all" if cap is None and token_budget is None else (token_budget if token_budget is not None else cap)
            signature = f"q{threshold:.2f}_{cap_mode}{cap_value}"
            train_features, train_bases, train_targets = [], [], []
            condition_indices = []
            lists = []
            coverage = []
            for i, key in enumerate(keys):
                indices, features, model_tokens_used = select_ranked_indices(
                    residuals[i], stats[key], threshold, cap, gene_ids, gene_costs_by_id, token_budget
                )
                lists.append((indices, features))
                if len(indices):
                    condition_indices.extend([i] * len(indices))
                    train_features.append(features)
                    train_bases.append(baseline[i, indices])
                    train_targets.append(residuals[i, indices])
                abs_total = float(np.abs(residuals[i]).sum())
                abs_selected = float(np.abs(residuals[i, indices]).sum()) if len(indices) else 0.0
                padj_map = stats[key]
                eligible = [j for j, (q, _) in padj_map.items()
                            if np.isfinite(q) and q < threshold and residuals[i, j] != 0]
                eligible_signs = [np.sign(residuals[i, j]) == np.sign(padj_map[j][1]) for j in eligible
                                   if np.isfinite(padj_map[j][1]) and padj_map[j][1] != 0]
                listed_signs = [np.sign(residuals[i, j]) == np.sign(padj_map[j][1]) for j in indices
                                if np.isfinite(padj_map[j][1]) and padj_map[j][1] != 0]
                coverage.append({
                    "listed_gene_count": len(indices),
                    "eligible_gene_count": len(eligible),
                    "model_tokens_used": model_tokens_used,
                    "absolute_residual_coverage": abs_selected / abs_total if abs_total else None,
                    "collagen_v_token_count": int(sum(j in set(indices.tolist()) for j in collagen_indices)),
                    "eligible_deseq_residual_sign_agreement": float(np.mean(eligible_signs)) if eligible_signs else None,
                    "listed_deseq_residual_sign_agreement": float(np.mean(listed_signs)) if listed_signs else None,
                })
            if not train_features:
                raise ValueError(f"No training tokens for {signature}")
            train_condition_index = np.asarray(condition_indices)
            train_mask = np.asarray([splits[i] == "train" for i in train_condition_index])
            x = np.concatenate(train_features)[train_mask]
            b = np.concatenate(train_bases)[train_mask]
            y = np.concatenate(train_targets)[train_mask]
            rank_table, rank_fallback = fit_rank_lookup(x, y)
            ridge_state = fit_ridge(x, b, y)
            model_records[signature] = {
                "train_instance_count": int(len(y)),
                "rank_table": rank_table,
                "rank_fallback": rank_fallback,
                "ridge_mean": ridge_state[0],
                "ridge_scale": ridge_state[1],
                "ridge_coefficients": ridge_state[2],
            }
            rank_delta = np.zeros_like(residuals)
            ridge_delta = np.zeros_like(residuals)
            for i, (indices, features) in enumerate(lists):
                if not len(indices):
                    continue
                baselines = baseline[i, indices]
                rank_pred = apply_rank_lookup(features, rank_table, rank_fallback)
                ridge_pred = apply_ridge(features, baselines, ridge_state)
                rank_delta[i, indices] = np.maximum(rank_pred, -baselines)
                ridge_delta[i, indices] = np.maximum(ridge_pred, -baselines)
            arrays[f"{signature}_rank_delta"] = rank_delta
            arrays[f"{signature}_ridge_delta"] = ridge_delta
            for split in ("train", "validation", "test"):
                selected_conditions = [i for i, value in enumerate(splits) if value == split]
                if not selected_conditions:
                    continue
                for method, predicted_delta in (
                    ("no_change", None),
                    ("mean_shift", np.zeros_like(residuals)),
                    ("full_information", residuals),
                    ("rank_to_effect", rank_delta),
                    ("ridge", ridge_delta),
                ):
                    rmses, pears, panel_rmses, collagen = [], [], [], {"COL5A1": [], "COL5A2": []}
                    token_rmses, token_directions = [], []
                    for i in selected_conditions:
                        observed_change = treatment[i] - control[i]
                        if method == "no_change":
                            predicted_change = np.zeros_like(control[i])
                            predicted_residual = control[i] - baseline[i]
                        else:
                            predicted_change = baseline[i] + predicted_delta[i] - control[i]
                            predicted_residual = predicted_delta[i]
                        rmses.append(rmse(predicted_change, observed_change))
                        pears.append(pearson(predicted_change, observed_change))
                        panel_rmses.append(rmse(predicted_change[panel_indices], observed_change[panel_indices]))
                        token_indices = lists[i][0]
                        token_rmses.append(rmse(predicted_residual[token_indices], residuals[i, token_indices])
                                           if len(token_indices) else None)
                        token_directions.append(float(np.mean(
                            np.sign(predicted_residual[token_indices]) == np.sign(residuals[i, token_indices])
                        )) if len(token_indices) else None)
                        for g, j in zip(("COL5A1", "COL5A2"), collagen_indices):
                            collagen[g].append({
                                "predicted": float(predicted_change[j]),
                                "observed": float(observed_change[j]),
                                "listed": bool(lists[i][0].size and j in lists[i][0]),
                            })
                        per_condition_rows.append({
                            "threshold": threshold,
                            "cap_mode": cap_mode,
                            "cap_value": cap_value,
                            "split": split,
                            "run": runs[i],
                            "condition": names[i],
                            "method": method,
                            "eligible_genes": coverage[i]["eligible_gene_count"],
                            "listed_genes": coverage[i]["listed_gene_count"],
                            "model_tokens_used": coverage[i]["model_tokens_used"],
                            "absolute_residual_coverage": coverage[i]["absolute_residual_coverage"],
                            "DESeq_residual_sign_agreement": coverage[i]["eligible_deseq_residual_sign_agreement"],
                            "listed_DESeq_residual_sign_agreement": coverage[i]["listed_deseq_residual_sign_agreement"],
                            "COL5A1_listed": collagen["COL5A1"][-1]["listed"],
                            "COL5A2_listed": collagen["COL5A2"][-1]["listed"],
                            "delta_rmse": rmses[-1],
                            "delta_pearson": pears[-1],
                            "panel_delta_rmse": panel_rmses[-1],
                            "token_residual_rmse": token_rmses[-1],
                            "token_residual_direction_agreement": token_directions[-1],
                            "COL5A1_observed_delta": collagen["COL5A1"][-1]["observed"],
                            "COL5A1_predicted_delta": collagen["COL5A1"][-1]["predicted"],
                            "COL5A2_observed_delta": collagen["COL5A2"][-1]["observed"],
                            "COL5A2_predicted_delta": collagen["COL5A2"][-1]["predicted"],
                        })
                    finite_pears = [value for value in pears if value is not None]
                    rows.append({
                        "threshold": threshold,
                        "cap_mode": cap_mode,
                        "cap_value": cap_value,
                        "split": split,
                        "method": method,
                        "conditions": len(selected_conditions),
                        "mean_condition_delta_rmse": float(np.mean(rmses)),
                        "mean_condition_delta_pearson": float(np.mean(finite_pears)) if finite_pears else None,
                        "mean_condition_panel_delta_rmse": float(np.mean(panel_rmses)),
                        "mean_token_residual_rmse": float(np.mean([x for x in token_rmses if x is not None])) if any(x is not None for x in token_rmses) else None,
                        "mean_token_residual_direction_agreement": float(np.mean([x for x in token_directions if x is not None])) if any(x is not None for x in token_directions) else None,
                        "mean_absolute_residual_coverage": float(np.mean([
                            item["absolute_residual_coverage"] for i, item in enumerate(coverage)
                            if i in selected_conditions and item["absolute_residual_coverage"] is not None
                        ])),
                        "mean_deseq_residual_sign_agreement": float(np.mean([
                            coverage[i]["eligible_deseq_residual_sign_agreement"] for i in selected_conditions
                            if coverage[i]["eligible_deseq_residual_sign_agreement"] is not None
                        ])) if any(coverage[i]["eligible_deseq_residual_sign_agreement"] is not None for i in selected_conditions) else None,
                        "mean_listed_deseq_residual_sign_agreement": float(np.mean([
                            coverage[i]["listed_deseq_residual_sign_agreement"] for i in selected_conditions
                            if coverage[i]["listed_deseq_residual_sign_agreement"] is not None
                        ])) if any(coverage[i]["listed_deseq_residual_sign_agreement"] is not None for i in selected_conditions) else None,
                        "condition_count_with_any_tokens": int(sum(lists[i][0].size > 0 for i in selected_conditions)),
                        "mean_listed_genes": float(np.mean([coverage[i]["listed_gene_count"] for i in selected_conditions])),
                        "mean_model_tokens_used": float(np.mean([coverage[i]["model_tokens_used"] for i in selected_conditions])),
                        "COL5A1_token_conditions": int(sum(item["listed"] for item in collagen["COL5A1"])),
                        "COL5A2_token_conditions": int(sum(item["listed"] for item in collagen["COL5A2"])),
                        "COL5A1_delta_rmse": rmse(np.asarray([x["predicted"] for x in collagen["COL5A1"]]),
                                                   np.asarray([x["observed"] for x in collagen["COL5A1"]])),
                        "COL5A2_delta_rmse": rmse(np.asarray([x["predicted"] for x in collagen["COL5A2"]]),
                                                   np.asarray([x["observed"] for x in collagen["COL5A2"]])),
                    })

    output_dir.mkdir(parents=True, exist_ok=True)
    metrics_path.parent.mkdir(parents=True, exist_ok=True)
    with metrics_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    with per_condition_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(per_condition_rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(per_condition_rows)
    model_arrays = {}
    model_index = []
    for n, (signature, record) in enumerate(model_records.items()):
        model_index.append(signature)
        model_arrays[f"{n}_ridge_mean"] = record["ridge_mean"]
        model_arrays[f"{n}_ridge_scale"] = record["ridge_scale"]
        model_arrays[f"{n}_ridge_coefficients"] = record["ridge_coefficients"]
        model_arrays[f"{n}_rank_fallback"] = np.asarray([record["rank_fallback"][0], record["rank_fallback"][1]])
        rank_keys = sorted(record["rank_table"])
        model_arrays[f"{n}_rank_keys"] = np.asarray(rank_keys, dtype=np.int32)
        model_arrays[f"{n}_rank_values"] = np.asarray([record["rank_table"][key] for key in rank_keys], dtype=np.float32)
    np.savez_compressed(model_path, model_signatures=np.asarray(model_index), **model_arrays)
    np.savez_compressed(prediction_path, genes=np.asarray(genes), **arrays)
    report = {
        "status": "exploratory oracle information-loss analysis; no treatment inference",
        "preprocessing_sha256": data_hash,
        "statistics_sha256": stats_hash,
        "statistics_manifest_sha256": stats_manifest_hash,
        "preprocessing_manifest_sha256": preprocessing_manifest_hash,
        "mapping_sha256": mapping_hash,
        "analysis_code_sha256": code_hash,
        "export_code_sha256": export_code_hash,
        "decoder_code_sha256": decoder_code_hash,
        "mapping_code_sha256": mapping_code_hash,
        "tokenizer_costs_sha256": tokenizer_costs_hash,
        "tokenizer_export_code_sha256": tokenizer_export_code_hash,
        "runtime_versions": runtime_versions,
        "models_sha256": sha256_file(model_path),
        "metrics_sha256": sha256_file(metrics_path),
        "per_condition_metrics_sha256": sha256_file(per_condition_path),
        "predictions_sha256": sha256_file(prediction_path),
        "thresholds": list(THRESHOLDS),
        "gene_caps": ["all" if value is None else value for value in CAPS],
        "model_token_caps": list(MODEL_TOKEN_CAPS),
        "split_policy": "Existing locked 37/7/11 intervention split; calibrators fit on train conditions only. Validation and test rows are descriptive. The 11 test conditions were previously inspected and are exploratory.",
        "training_instances_by_configuration": {key: value["train_instance_count"] for key, value in model_records.items()},
        "conditions": len(keys),
        "genes": len(genes),
        "methods": ["no_change", "mean_shift", "full_information", "rank_to_effect", "ridge"],
        "full_information_definition": "Observed full measured response profile; reference only and not an achievable token decoder.",
        "cap_definition": "Gene-entry caps and budgets of summed pinned-tokenizer per-entry costs are evaluated separately. Lists are ranked by absolute assay residual magnitude. Cost additivity was verified on three saved pilot outputs, not exhaustively across all possible lists.",
        "tokenizer_model_revision": token_costs_record["model_revision"],
        "tokenizer_file_sha256": token_costs_record["tokenizer_file_sha256"],
        "mapped_gene_symbols": token_costs_record["gene_symbol_count"],
        "single_token_gene_symbols": token_costs_record["single_token_gene_symbols"],
        "multi_token_gene_symbols": token_costs_record["multi_token_gene_symbols"],
        "normalization": "Existing train-depth-scaled natural log1p protein-coding count profiles from locked preprocessing.",
        "uncertainty": "No inferential test; split has 37/7/11 conditions from one donor-derived non-cEDS line and repeated runs.",
        "reused_existing_analysis": False,
    }
    sidecar.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA)
    parser.add_argument("--stats", type=Path, default=DEFAULT_STATS)
    parser.add_argument("--mapping", type=Path, default=DEFAULT_MAPPING)
    parser.add_argument("--tokenizer-costs", type=Path, default=DEFAULT_TOKEN_COSTS)
    parser.add_argument("--cache", type=Path, default=DEFAULT_CACHE)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--export-cached-stats", action="store_true")
    args = parser.parse_args()
    if args.export_cached_stats or not args.stats.exists():
        export_cached_statistics(args.cache, args.mapping, args.stats, args.data)
    print(json.dumps(analyse(args.data, args.stats, args.mapping, args.tokenizer_costs, args.output), indent=2))


if __name__ == "__main__":
    main()
