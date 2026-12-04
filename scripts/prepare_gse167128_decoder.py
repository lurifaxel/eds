#!/usr/bin/env python3
"""Prepare locked GSE167128 oracle-decoder inputs without refitting DESeq2."""

import argparse
import csv
import gzip
import hashlib
import json
import platform
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.fetch_ensembl_grch37_mapping import select_unambiguous_symbols


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def read_csv(path):
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def load_mapping(path):
    selected, ambiguous = select_unambiguous_symbols(read_csv_gzip(path))
    symbols = sorted(selected)
    gene_index = {symbol: i for i, symbol in enumerate(symbols)}
    id_to_index = {row["ensembl_gene_id"]: gene_index[symbol] for symbol, row in selected.items()}
    return symbols, id_to_index, ambiguous


def read_csv_gzip(path):
    with gzip.open(path, "rt", newline="") as handle:
        return list(csv.DictReader(handle))


def condition_instances(deg_rows, condition_keys, residuals, baselines, gene_index):
    by_condition = defaultdict(list)
    for row in deg_rows:
        key = (row["run"], row["condition"])
        if key in condition_keys:
            by_condition[key].append(row)

    features, controls, targets, gene_indices, condition_indices = [], [], [], [], []
    retained_counts = defaultdict(int)
    for condition_index, key in enumerate(condition_keys):
        candidates = {"up": [], "down": []}
        for row in by_condition[key]:
            symbol_index = gene_index.get(row["gene_symbol"], None)
            if symbol_index is None:
                continue
            delta = float(residuals[condition_index][symbol_index])
            if delta > 0:
                candidates["up"].append((symbol_index, delta, row["gene_id"]))
            elif delta < 0:
                candidates["down"].append((symbol_index, delta, row["gene_id"]))
        for direction, is_up in (("up", 1.0), ("down", 0.0)):
            candidates[direction].sort(key=lambda x: (-abs(x[1]), x[2]))
        n_up, n_down = len(candidates["up"]), len(candidates["down"])
        for direction, is_up in (("up", 1.0), ("down", 0.0)):
            for rank, (symbol_index, delta, _) in enumerate(candidates[direction]):
                feature = [is_up, float(rank), float(n_up), float(n_down)] + [0.0] * 7 + [1.0]
                features.append(feature)
                controls.append(float(baselines[condition_index][symbol_index]))
                targets.append(delta)
                gene_indices.append(symbol_index)
                condition_indices.append(condition_index)
                retained_counts[key] += 1
    return features, controls, targets, gene_indices, condition_indices, retained_counts


def prepare(counts_path, sample_path, split_path, mapping_path, deg_path, output_path, cache_root):
    import numpy as np

    metadata_rows = read_csv(sample_path)
    split_rows = read_csv(split_path)
    split_by_sample = {row["sample_id"]: row for row in split_rows}
    if len(split_by_sample) != len(split_rows):
        raise ValueError("Split manifest contains duplicate sample IDs")
    split_by_condition = {}
    for row in split_rows:
        key = (row["run"], row["condition"])
        if key in split_by_condition and split_by_condition[key] != row["split"]:
            raise ValueError(f"Condition crosses partitions: {key}")
        split_by_condition[key] = row["split"]
    condition_keys = sorted(split_by_condition)
    condition_index = {key: i for i, key in enumerate(condition_keys)}
    split_labels = [split_by_condition[key] for key in condition_keys]

    metadata_by_id = {row["sampleID_demultiplexed"]: row for row in metadata_rows}
    if set(split_by_sample) - set(metadata_by_id):
        raise ValueError("Split manifest contains samples absent from source metadata")
    treatments_by_condition = defaultdict(list)
    for sample_id, split_row in split_by_sample.items():
        source_row = metadata_by_id[sample_id]
        if (source_row["experiment"], source_row["condition"]) != (split_row["run"], split_row["condition"]):
            raise ValueError(f"Sample metadata disagree with locked split: {sample_id}")
        treatments_by_condition[(split_row["run"], split_row["condition"])].append(sample_id)

    runs = sorted({key[0] for key in condition_keys})
    controls_by_run = defaultdict(list)
    for row in metadata_rows:
        if row["cellType"] == "GM00942" and row["condition"] == "DMSOonly-control" and row["read_qualified"] == "TRUE":
            if row["experiment"] in runs:
                controls_by_run[row["experiment"]].append(row["sampleID_demultiplexed"])
    if any(not controls_by_run[run] for run in runs):
        raise ValueError("A treatment run lacks qualified same-run DMSO controls")

    genes, id_to_gene_index, ambiguous = load_mapping(mapping_path)
    if not {"COL5A1", "COL5A2"}.issubset(genes):
        raise ValueError("Direct COL5A1/COL5A2 features are missing after mapping")
    gene_index = {gene: i for i, gene in enumerate(genes)}
    sample_ids = sorted(set(split_by_sample) | {sample for values in controls_by_run.values() for sample in values})
    sample_index = {sample: i for i, sample in enumerate(sample_ids)}
    raw = np.zeros((len(genes), len(sample_ids)), dtype=np.int64)
    seen = set()
    with gzip.open(counts_path, "rt", newline="") as handle:
        reader = csv.reader(handle)
        header = next(reader)
        source_index = {sample: header.index(sample) for sample in sample_ids if sample in header}
        if set(source_index) != set(sample_ids):
            missing = sorted(set(sample_ids) - set(source_index))
            raise ValueError(f"Samples missing from count matrix: {missing[:5]}")
        for row in reader:
            gene_id = row[0]
            target_index = id_to_gene_index.get(gene_id)
            if target_index is None:
                continue
            if gene_id in seen:
                raise ValueError(f"Duplicate mapped Ensembl row: {gene_id}")
            seen.add(gene_id)
            values = np.fromiter((int(row[source_index[sample]]) for sample in sample_ids), dtype=np.int64, count=len(sample_ids))
            if np.any(values < 0):
                raise ValueError(f"Negative raw counts for {gene_id}")
            raw[target_index, :] = values
    if len(seen) != len(genes):
        raise ValueError(f"Expected {len(genes)} selected gene rows, found {len(seen)}")

    library_sizes = raw.sum(axis=0).astype(np.float64)
    if np.any(library_sizes <= 0):
        raise ValueError("At least one selected sample has zero protein-coding library size")
    train_and_control_samples = {
        sample for key, sample_group in treatments_by_condition.items()
        if split_by_condition[key] == "train" for sample in sample_group
    }
    train_and_control_samples.update(sample for values in controls_by_run.values() for sample in values)
    depth = float(np.median([library_sizes[sample_index[sample]] for sample in train_and_control_samples]))
    normalized = np.log1p(raw.astype(np.float64) / library_sizes[np.newaxis, :] * depth).astype(np.float32)

    control_profile_by_run = {}
    for run in runs:
        indices = [sample_index[sample] for sample in controls_by_run[run]]
        control_profile_by_run[run] = normalized[:, indices].mean(axis=1)
    treatment_profiles = np.zeros((len(condition_keys), len(genes)), dtype=np.float32)
    control_profiles = np.zeros_like(treatment_profiles)
    for key, i in condition_index.items():
        indices = [sample_index[sample] for sample in treatments_by_condition[key]]
        treatment_profiles[i] = normalized[:, indices].mean(axis=1)
        control_profiles[i] = control_profile_by_run[key[0]]

    train_rows = [i for i, label in enumerate(split_labels) if label == "train"]
    if not train_rows:
        raise ValueError("Locked split contains no training conditions")
    mean_delta_global = (treatment_profiles[train_rows] - control_profiles[train_rows]).mean(axis=0)
    condition_baselines = np.maximum(0.0, control_profiles + mean_delta_global)
    residuals = treatment_profiles - condition_baselines

    deg_rows = read_csv(deg_path)
    gene_id_to_symbol = {gene_id: genes[index] for gene_id, index in id_to_gene_index.items()}
    usable_degs = []
    for row in deg_rows:
        key = (row["run"], row["condition"])
        if key in condition_index and row["gene_id"] in gene_id_to_symbol:
            row["gene_symbol"] = gene_id_to_symbol[row["gene_id"]]
            usable_degs.append(row)
    instance_result = condition_instances(usable_degs, condition_keys, residuals, condition_baselines, gene_index)
    features, controls, targets, instance_gene_indices, instance_condition_indices, retained_counts = instance_result

    primary_caches = sorted(cache_root.rglob("primary-contrast-*.rds"))
    if len(primary_caches) != 55:
        raise ValueError(f"Expected 55 cached primary contrast results, found {len(primary_caches)}")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    npz_path = output_path.with_suffix(".npz")
    np.savez_compressed(
        npz_path,
        genes=np.asarray(genes),
        condition_runs=np.asarray([key[0] for key in condition_keys]),
        condition_names=np.asarray([key[1] for key in condition_keys]),
        condition_splits=np.asarray(split_labels),
        treatment_profiles=treatment_profiles,
        control_profiles=control_profiles,
        condition_baselines=condition_baselines,
        residual_profiles=residuals,
        mean_delta_global=mean_delta_global,
        features=np.asarray(features, dtype=np.float32),
        instance_baselines=np.asarray(controls, dtype=np.float32),
        instance_target_deltas=np.asarray(targets, dtype=np.float32),
        instance_gene_indices=np.asarray(instance_gene_indices, dtype=np.int32),
        instance_condition_indices=np.asarray(instance_condition_indices, dtype=np.int32),
    )
    metadata = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "script": "scripts/prepare_gse167128_decoder.py",
        "inputs": {str(path): sha256(path) for path in (counts_path, sample_path, split_path, mapping_path, deg_path)},
        "primary_contrast_cache_sha256": {str(path.relative_to(cache_root)): sha256(path) for path in primary_caches},
        "python_version": platform.python_version(),
        "numpy_version": np.__version__,
        "output_npz": str(npz_path),
        "output_npz_sha256": sha256(npz_path),
        "normalization": "Raw counts over selected unambiguous Ensembl GRCh37 release 116 protein-coding rows; per-well library-size scaling to the median depth across training treatment wells and all qualified same-run DMSO controls; natural log1p.",
        "training_only_mean_delta": "Equal-weight mean of training condition means minus their same-run qualified DMSO control profiles; validation and test treatment outcomes are excluded.",
        "target_library_depth": depth,
        "samples_in_matrix": len(sample_ids),
        "training_treatment_conditions": len(train_rows),
        "condition_count": len(condition_keys),
        "gene_count": len(genes),
        "ambiguous_symbol_exclusions": len(ambiguous),
        "direct_COL5A1_COL5A2": True,
        "cache_DEGs": "Prespecified cached DESeq2 primary contrasts, padj < 0.05; no DESeq2 models or contrasts refitted.",
        "retained_oracle_token_instances": len(features),
        "conditions_with_oracle_tokens": len(retained_counts),
        "rank_and_direction_encoding": "Executable CellGemma inference example: up=1, down=0, zero-based rank, global-mean residual task one-hot at index 7. The technical report instead describes sign +/-1 and ranks starting at 1; see protocol discrepancy note.",
        "limitation": "Oracle token rankings use measured responses; decoder reconstruction is not evidence that CellGemma predicts unknown responses.",
    }
    output_path.write_text(json.dumps(metadata, indent=2) + "\n")
    print(json.dumps({
        "target_library_depth": depth,
        "genes": len(genes),
        "conditions": len(condition_keys),
        "training_conditions": len(train_rows),
        "oracle_token_instances": len(features),
        "conditions_with_tokens": len(retained_counts),
        "output_npz_sha256": metadata["output_npz_sha256"],
    }, indent=2))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("counts", type=Path)
    parser.add_argument("sample_manifest", type=Path)
    parser.add_argument("split_manifest", type=Path)
    parser.add_argument("gene_mapping", type=Path)
    parser.add_argument("cached_degs", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--cache-root", type=Path, default=None)
    args = parser.parse_args()
    prepare(args.counts, args.sample_manifest, args.split_manifest, args.gene_mapping, args.cached_degs, args.output,
            args.cache_root or args.output.parent / "cache")


if __name__ == "__main__":
    main()
