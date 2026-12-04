"""Train-only statistical decoders for CellGemma-style signed gene lists."""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
from datetime import datetime, timezone

import numpy as np


RIDGE_ALPHA = 10.0
METHOD_VERSION = "1.0.1"
TASK_FEATURE_COUNT = 8
MEAN_GLOBAL_TASK_INDEX = 7
FEATURE_ORDER = [
    "direction_up_1_down_0",
    "within_direction_rank_zero_based",
    "known_up_gene_count",
    "known_down_gene_count",
    *[f"task_one_hot_{index}" for index in range(TASK_FEATURE_COUNT)],
]


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def fit_rank_lookup(features: np.ndarray, targets: np.ndarray):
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


def apply_rank_lookup(features: np.ndarray, table: dict, fallback: dict) -> np.ndarray:
    output = np.zeros(len(features), dtype=np.float32)
    for index, row in enumerate(features):
        direction = int(round(float(row[0])))
        rank = int(round(float(row[1])))
        magnitude = table.get((direction, rank), fallback[direction])
        output[index] = magnitude if direction == 1 else -magnitude
    return output


def fit_ridge(features: np.ndarray, baselines: np.ndarray, targets: np.ndarray):
    x = np.column_stack((features, baselines)).astype(np.float64)
    mean = x.mean(axis=0)
    scale = x.std(axis=0)
    scale[scale == 0] = 1.0
    z = (x - mean) / scale
    design = np.column_stack((np.ones(len(z)), z))
    penalty = np.eye(design.shape[1], dtype=np.float64) * RIDGE_ALPHA
    penalty[0, 0] = 0.0
    coefficients = np.linalg.solve(
        design.T @ design + penalty,
        design.T @ targets.astype(np.float64),
    )
    return mean, scale, coefficients


def apply_ridge(features: np.ndarray, baselines: np.ndarray, state) -> np.ndarray:
    mean, scale, coefficients = state
    x = np.column_stack((features, baselines)).astype(np.float64)
    z = (x - mean) / scale
    design = np.column_stack((np.ones(len(z)), z))
    return (design @ coefficients).astype(np.float32)


def fit_train_only_artifacts(data_path: Path, output_path: Path) -> dict:
    metadata_path = output_path.with_suffix(".json")
    input_hash = sha256_file(data_path)
    preprocessing_metadata_path = data_path.with_suffix(".json")
    preprocessing_metadata = json.loads(preprocessing_metadata_path.read_text(encoding="utf-8")) if preprocessing_metadata_path.exists() else {}
    sidecar_hash = sha256_file(preprocessing_metadata_path) if preprocessing_metadata else None
    code_hash = sha256_file(Path(__file__))
    fit_cli_path = Path(__file__).with_name("fit_gse167128_statistical_decoders.py")
    fit_cli_hash = sha256_file(fit_cli_path)
    if preprocessing_metadata.get("output_npz_sha256", input_hash) != input_hash:
        raise ValueError("Preprocessing sidecar checksum does not match the NPZ input")
    if output_path.exists() and metadata_path.exists():
        prior = json.loads(metadata_path.read_text(encoding="utf-8"))
        if (prior.get("method_version") == METHOD_VERSION and prior.get("decoder_code_sha256") == code_hash
                and prior.get("preprocessing_sha256") == input_hash
                and prior.get("preprocessing_metadata_sha256") == sidecar_hash
                and prior.get("fit_cli_sha256") == fit_cli_hash
                and prior.get("artifact_sha256") == sha256_file(output_path)):
            prior["reused_existing_artifact"] = True
            return prior
    with np.load(data_path, allow_pickle=False) as data:
        genes = data["genes"]
        splits = data["condition_splits"]
        conditions = data["instance_condition_indices"]
        train_mask = splits[conditions] == "train"
        if not np.any(train_mask):
            raise ValueError("Locked preprocessing has no training instances")
        features = data["features"][train_mask]
        baselines = data["instance_baselines"][train_mask]
        targets = data["instance_target_deltas"][train_mask]
        rank_table, rank_fallback = fit_rank_lookup(features, targets)
        ridge_mean, ridge_scale, ridge_coefficients = fit_ridge(features, baselines, targets)
        mean_delta_global = data["mean_delta_global"]
        train_conditions = sorted(set(conditions[train_mask].tolist()))
        split_condition_count = int(np.sum(splits == "train"))
        if not {"COL5A1", "COL5A2"}.issubset(set(genes.tolist())):
            raise ValueError("Preprocessing gene order must directly include COL5A1 and COL5A2")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    temporary_artifact = output_path.with_name(output_path.stem + ".partial.npz")
    rank_keys = sorted(rank_table)
    np.savez_compressed(
        temporary_artifact,
        genes=genes,
        mean_delta_global=mean_delta_global,
        rank_direction=np.asarray([key[0] for key in rank_keys], dtype=np.int8),
        rank_zero_based=np.asarray([key[1] for key in rank_keys], dtype=np.int32),
        rank_absolute_effect=np.asarray([rank_table[key] for key in rank_keys], dtype=np.float32),
        rank_fallback=np.asarray([rank_fallback[0], rank_fallback[1]], dtype=np.float32),
        ridge_feature_mean=ridge_mean,
        ridge_feature_scale=ridge_scale,
        ridge_coefficients=ridge_coefficients,
    )
    os.replace(temporary_artifact, output_path)
    metadata = {
        "artifact": str(output_path),
        "artifact_sha256": sha256_file(output_path),
        "preprocessing_input": str(data_path),
        "preprocessing_sha256": input_hash,
        "preprocessing_metadata": str(preprocessing_metadata_path) if preprocessing_metadata else None,
        "preprocessing_metadata_sha256": sidecar_hash,
        "preprocessing_source_hashes": preprocessing_metadata.get("inputs", {}),
        "normalization": preprocessing_metadata.get("normalization", "not recorded in preprocessing sidecar"),
        "genes_sha256": hashlib.sha256("\n".join(genes.tolist()).encode()).hexdigest(),
        "mean_delta_global_sha256": hashlib.sha256(mean_delta_global.tobytes()).hexdigest(),
        "method_version": METHOD_VERSION,
        "decoder_code_sha256": code_hash,
        "fit_cli_sha256": fit_cli_hash,
        "split_policy": "Fit only instances whose condition belongs to the locked train partition; no validation or test response is used.",
        "training_split_condition_count": split_condition_count,
        "training_condition_count_with_token_instances": len(train_conditions),
        "training_instance_count": int(train_mask.sum()),
        "feature_order": FEATURE_ORDER,
        "baseline_scalar_appended_after_features": True,
        "direction_encoding": {"down": 0, "up": 1},
        "rank_encoding": "zero-based within the filtered up or down list",
        "task": "mean_global residual",
        "task_one_hot_index": MEAN_GLOBAL_TASK_INDEX,
        "rank_to_effect": "Mean absolute training residual by direction and exact rank; unseen ranks use the training direction-wide mean.",
        "ridge_alpha": RIDGE_ALPHA,
        "ridge_standardization": "Training-instance feature mean and population standard deviation; zero scales replaced by one; intercept unpenalized.",
        "expression_scale": "GSE167128 assay-specific protein-coding count normalization followed by natural log1p.",
        "statistical_methods_only": True,
        "created_utc": datetime.now(timezone.utc).isoformat(),
    }
    temporary_metadata = metadata_path.with_name(metadata_path.name + ".partial")
    temporary_metadata.write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    os.replace(temporary_metadata, metadata_path)
    return metadata


def load_artifact(path: Path) -> dict:
    with np.load(path, allow_pickle=False) as artifact:
        return {key: artifact[key].copy() for key in artifact.files}


def parse_signed_tokens(response: str, genes: list[str] | np.ndarray) -> dict:
    gene_to_index = {str(gene).upper(): index for index, gene in enumerate(genes)}
    up = []
    down = []
    unknown = []
    malformed = []
    for token in response.split():
        if not token.startswith(("+", "-")):
            continue
        if len(token) == 1:
            malformed.append(token)
            continue
        gene = token[1:].upper()
        if gene not in gene_to_index:
            unknown.append(token)
            continue
        record = {"token": token, "gene": gene, "gene_index": gene_to_index[gene]}
        (up if token[0] == "+" else down).append(record)
    seen = set()
    duplicates = []
    for record in up + down:
        if record["gene"] in seen:
            duplicates.append(record["token"])
        seen.add(record["gene"])
    return {"up": up, "down": down, "unknown": unknown, "malformed": malformed, "duplicates": duplicates}


def token_features(parsed: dict) -> tuple[np.ndarray, np.ndarray]:
    up, down = parsed["up"], parsed["down"]
    features = []
    indices = []
    task = [0.0] * TASK_FEATURE_COUNT
    task[MEAN_GLOBAL_TASK_INDEX] = 1.0
    for direction, records in ((1.0, up), (0.0, down)):
        for rank, record in enumerate(records):
            features.append([direction, float(rank), float(len(up)), float(len(down)), *task])
            indices.append(record["gene_index"])
    return np.asarray(features, dtype=np.float32).reshape((-1, 12)), np.asarray(indices, dtype=np.int32)


def reconstruct_from_tokens(
    response: str,
    control_expression: np.ndarray,
    artifact: dict,
    method: str,
    truncated: bool,
) -> dict:
    genes = artifact["genes"]
    control = np.asarray(control_expression, dtype=np.float32)
    if control.shape != artifact["mean_delta_global"].shape:
        raise ValueError("Control profile length must match the saved gene order")
    if np.any(control < 0) or not np.all(np.isfinite(control)):
        raise ValueError("Control expression must be finite and nonnegative")
    baseline = np.maximum(0.0, control + artifact["mean_delta_global"])
    parsed = parse_signed_tokens(response, genes)
    features, indices = token_features(parsed)
    deltas = np.zeros_like(baseline)
    direction_agreement = []
    if len(features):
        known_baselines = baseline[indices]
        if method == "rank_to_effect":
            table = {
                (int(direction), int(rank)): float(value)
                for direction, rank, value in zip(
                    artifact["rank_direction"], artifact["rank_zero_based"], artifact["rank_absolute_effect"]
                )
            }
            fallback = {0: float(artifact["rank_fallback"][0]), 1: float(artifact["rank_fallback"][1])}
            predicted_deltas = apply_rank_lookup(features, table, fallback)
        elif method == "ridge":
            state = (
                artifact["ridge_feature_mean"],
                artifact["ridge_feature_scale"],
                artifact["ridge_coefficients"],
            )
            predicted_deltas = apply_ridge(features, known_baselines, state)
        else:
            raise ValueError("method must be 'rank_to_effect' or 'ridge'")
        predicted_deltas = np.maximum(predicted_deltas, -known_baselines)
        deltas[indices] = predicted_deltas
        for row, delta in zip(features, predicted_deltas):
            direction_agreement.append(bool((row[0] == 1 and delta > 0) or (row[0] == 0 and delta < 0)))
    elif method not in {"rank_to_effect", "ridge"}:
        raise ValueError("method must be 'rank_to_effect' or 'ridge'")

    predicted_expression = baseline + deltas
    token_genes = {record["gene"] for record in parsed["up"] + parsed["down"]}
    collagen = {}
    for gene in ("COL5A1", "COL5A2"):
        if gene in set(genes.tolist()):
            if gene in token_genes:
                status = "decoded_token"
            elif truncated:
                status = "unknown_due_to_truncation"
            else:
                status = "baseline_only_no_residual_token"
            index = int(np.flatnonzero(genes == gene)[0])
            collagen[gene] = {
                "status": status,
                "control_expression": float(control[index]),
                "mean_shift_baseline": float(baseline[index]),
                "predicted_expression": float(predicted_expression[index]),
                "predicted_change_from_control": float(predicted_expression[index] - control[index]),
            }
    return {
        "method": method,
        "truncated": bool(truncated),
        "interpretation": "truncated lists are incomplete; absent genes are unknown, not zero-response predictions" if truncated else "decoded genes receive a residual; absent genes retain the mean-shift baseline only",
        "input_signed_gene_count": int(len(indices)),
        "up_gene_count": len(parsed["up"]),
        "down_gene_count": len(parsed["down"]),
        "unknown_signed_tokens": parsed["unknown"],
        "malformed_signed_tokens": parsed["malformed"],
        "duplicate_tokens": parsed["duplicates"],
        "direction_agreement_fraction": float(np.mean(direction_agreement)) if direction_agreement else None,
        "gene_order": genes.tolist(),
        "baseline_expression": baseline,
        "residual_deltas": deltas,
        "predicted_expression": predicted_expression,
        "predicted_change_from_control": predicted_expression - control,
        "collagen_v": collagen,
    }
