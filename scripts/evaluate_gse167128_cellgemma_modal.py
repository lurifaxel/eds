#!/usr/bin/env python3
"""Evaluate saved Modal generations locally against frozen GSE167128 artifacts."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.run_gse167128_cellgemma_modal import (
    CAPS,
    MODEL_ID,
    MODEL_REVISION,
    PROMPT_CASES,
    case_filename,
    sha256_text,
    validate_run_id,
)
from scripts.statistical_gse167128_decoder import (
    load_artifact,
    parse_signed_tokens,
    reconstruct_from_tokens,
    sha256_file,
)

PREPROCESSING = ROOT / "research/gse167128-results/gse167128_decoder_preprocessing.npz"
DECODER = ROOT / "research/gse167128-results/decoder/gse167128_statistical_decoders.npz"


def _write_json_atomic(path: Path, value: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".partial")
    temporary.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def _correlation(left: np.ndarray, right: np.ndarray) -> float | None:
    if float(np.std(left)) == 0 or float(np.std(right)) == 0:
        return None
    return float(np.corrcoef(left, right)[0, 1])


def _load_generation(run_dir: Path, cap: int) -> tuple[dict[str, Any], dict[str, dict[str, Any]]]:
    cap_dir = run_dir / f"cap_{cap}"
    manifest_path = cap_dir / "generation_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("status") != "complete" or manifest.get("max_new_tokens") != cap:
        raise ValueError(f"Cap {cap} generation is not complete")
    outputs = {}
    for row in manifest.get("outputs", []):
        case_id = row.get("case_id")
        if case_id in outputs or case_id not in PROMPT_CASES:
            raise ValueError(f"Unexpected or duplicate generated case: {case_id}")
        case_path = cap_dir / case_filename(case_id)
        record = json.loads(case_path.read_text(encoding="utf-8"))
        if (record != row or row.get("prompt_sha256") != PROMPT_CASES[case_id]
                or sha256_text(row.get("response", "")) != row.get("response_sha256")
                or row.get("max_new_tokens") != cap):
            raise ValueError(f"Generation checkpoint does not match manifest for {case_id}")
        outputs[case_id] = row
    if list(outputs) != list(PROMPT_CASES):
        raise ValueError(f"Cap {cap} needs all three approved cases in frozen order")
    return manifest, outputs


def evaluate_run(
    run_dir: Path,
    preprocessing_path: Path = PREPROCESSING,
    decoder_path: Path = DECODER,
) -> dict[str, Any]:
    run_dir = Path(run_dir)
    run_manifest_path = run_dir / "run_manifest.json"
    run_manifest = json.loads(run_manifest_path.read_text(encoding="utf-8"))
    run_id = validate_run_id(run_manifest.get("run_id", ""))
    if (run_manifest.get("status") != "generation_complete"
            or run_manifest.get("model_id") != MODEL_ID
            or run_manifest.get("model_revision") != MODEL_REVISION):
        raise ValueError("Modal outputs are incomplete or do not use the pinned CellGemma model")

    manifests = {}
    generated = {}
    for cap in CAPS:
        manifests[cap], generated[cap] = _load_generation(run_dir, cap)
    for case_id in PROMPT_CASES:
        if generated[CAPS[0]][case_id]["prompt_sha256"] != generated[CAPS[1]][case_id]["prompt_sha256"]:
            raise ValueError(f"Prompt hashes differ between token caps for {case_id}")

    artifact = load_artifact(decoder_path)
    with np.load(preprocessing_path, allow_pickle=False) as data:
        genes = data["genes"].tolist()
        runs = data["condition_runs"].tolist()
        conditions = data["condition_names"].tolist()
        truth_profiles = data["treatment_profiles"]
        control_profiles = data["control_profiles"]
        mean_shift = data["mean_delta_global"]
        condition_indices = {(run, condition): index for index, (run, condition) in enumerate(zip(runs, conditions))}
        gene_index = {gene: index for index, gene in enumerate(genes)}
        panel_indices = [gene_index[g] for g in (
            "COL1A1", "COL1A2", "COL3A1", "FN1", "ACTA2", "CTGF", "SERPINE1",
            "TGFB1", "HSPA1A", "HMOX1", "ATF4", "DDIT3", "CDKN1A", "MKI67",
        ) if g in gene_index]
        results = {}
        for cap in CAPS:
            scored = []
            for case_id in PROMPT_CASES:
                run, condition = case_id.split("/", 1)
                index = condition_indices[(run, condition)]
                control = control_profiles[index]
                truth = truth_profiles[index]
                actual_delta = truth - control
                generated_row = generated[cap][case_id]
                parsed = parse_signed_tokens(generated_row["response"], genes)
                predictions = {}
                reconstructions = {}
                for method in ("ridge", "rank_to_effect"):
                    reconstructed = reconstruct_from_tokens(
                        generated_row["response"], control, artifact, method, bool(generated_row["truncated"])
                    )
                    reconstructions[method] = reconstructed
                    predictions[f"cellgemma_{method}"] = reconstructed["predicted_expression"]
                predictions["no_change"] = control
                predictions["mean_shift"] = np.maximum(0.0, control + mean_shift)
                row: dict[str, Any] = {
                    "case_id": case_id,
                    "prompt_sha256": generated_row["prompt_sha256"],
                    "generated_tokens": generated_row["generated_tokens"],
                    "truncated": generated_row["truncated"],
                    "generation_seconds": generated_row["generation_seconds"],
                    "valid_signed_token_occurrences": len(parsed["up"]) + len(parsed["down"]),
                    "unique_valid_signed_genes": len({record["gene"] for record in parsed["up"] + parsed["down"]}),
                    "unknown_signed_tokens": parsed["unknown"],
                    "malformed_signed_tokens": parsed["malformed"],
                    "duplicate_tokens": parsed["duplicates"],
                    "observed_collagen_v_delta": {
                        gene: float(actual_delta[gene_index[gene]])
                        for gene in ("COL5A1", "COL5A2")
                    },
                    "collagen_v_interpretation": {
                        method: reconstructed["collagen_v"]
                        for method, reconstructed in reconstructions.items()
                    },
                    "metrics": {},
                }
                for method, prediction in predictions.items():
                    predicted_delta = prediction - control
                    panel_rmse = float(np.sqrt(np.mean((predicted_delta[panel_indices] - actual_delta[panel_indices]) ** 2)))
                    row["metrics"][method] = {
                        "delta_rmse": float(np.sqrt(np.mean((predicted_delta - actual_delta) ** 2))),
                        "delta_pearson": _correlation(predicted_delta, actual_delta),
                        "ecm_stress_delta_rmse": panel_rmse,
                        "COL5A1_delta": float(predicted_delta[gene_index["COL5A1"]]),
                        "COL5A2_delta": float(predicted_delta[gene_index["COL5A2"]]),
                    }
                scored.append(row)
            metric_names = ("no_change", "mean_shift", "cellgemma_ridge", "cellgemma_rank_to_effect")
            summary = {}
            for method in metric_names:
                correlations = [
                        row["metrics"][method]["delta_pearson"] for row in scored
                        if row["metrics"][method]["delta_pearson"] is not None
                    ]
                summary[method] = {
                    "mean_condition_delta_rmse": float(np.mean([row["metrics"][method]["delta_rmse"] for row in scored])),
                    "mean_condition_delta_pearson": float(np.mean(correlations)) if correlations else None,
                    "mean_condition_ecm_stress_delta_rmse": float(np.mean([
                        row["metrics"][method]["ecm_stress_delta_rmse"] for row in scored
                    ])),
                }
            report = {
                "status": "exploratory; no confirmatory inference",
                "run_id": run_id,
                "max_new_tokens": cap,
                "model_id": run_manifest["model_id"],
                "model_revision": MODEL_REVISION,
                "generation_manifest_sha256": sha256_file(run_dir / f"cap_{cap}" / "generation_manifest.json"),
                "preprocessing_sha256": sha256_file(preprocessing_path),
                "decoder_sha256": sha256_file(decoder_path),
                "prediction_metrics_evaluated_locally": True,
                "conditions": scored,
                "summary": summary,
                "limitations": [
                    "Three previously inspected test conditions come from one non-cEDS donor-derived fibroblast line.",
                    "This local re-evaluation is exploratory and is not an independent test.",
                    "Truncated output makes absent COL5A1/COL5A2 tokens unknown, not zero-response observations.",
                    "RNA reconstruction does not measure functional collagen V or matrix repair.",
                ],
            }
            _write_json_atomic(run_dir / f"cap_{cap}" / "local_evaluation.json", report)
            results[str(cap)] = report

    comparison = {
        "status": "exploratory; no confirmatory inference",
        "run_id": run_id,
        "caps": {str(cap): results[str(cap)]["summary"] for cap in CAPS},
        "higher_cap_minus_80": {
            method: {
                metric: _difference(
                    results[str(CAPS[1])]["summary"][method][metric],
                    results[str(CAPS[0])]["summary"][method][metric],
                )
                for metric in ("mean_condition_delta_rmse", "mean_condition_delta_pearson", "mean_condition_ecm_stress_delta_rmse")
            }
            for method in results[str(CAPS[0])]["summary"]
        },
        "interpretation": "Descriptive comparison only; no significance testing or therapeutic inference.",
    }
    _write_json_atomic(run_dir / "local_comparison.json", comparison)
    return comparison


def _difference(higher: float | None, lower: float | None) -> float | None:
    if higher is None or lower is None:
        return None
    return higher - lower


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_dir", type=Path, help="Completed local Modal output directory for one run")
    parser.add_argument("--preprocessing", type=Path, default=PREPROCESSING)
    parser.add_argument("--decoder", type=Path, default=DECODER)
    args = parser.parse_args()
    print(json.dumps(evaluate_run(args.run_dir, args.preprocessing, args.decoder), indent=2))


if __name__ == "__main__":
    main()
