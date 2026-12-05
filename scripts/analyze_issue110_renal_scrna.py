#!/usr/bin/env python3
"""Per-GEO-sample descriptive audit of GSE290664 renal single-cell matrices.

This analysis does not reproduce the authors' fibroblast annotation or their
18-gene module: those inputs were not available in the public matrix archive.
It uses an explicit marker-high stromal cluster as a sensitivity analysis,
reports per-GEO-sample summaries, and never treats cells as independent
replicates or runs genome-wide DE. The sample-to-animal crosswalk is unresolved.
"""

from __future__ import annotations

import argparse
from importlib.metadata import version
import json
from pathlib import Path

import anndata as ad
import h5py
import numpy as np
import pandas as pd
import scanpy as sc
import scipy
from sklearn.neighbors import KNeighborsTransformer


SEED = 20261205
RESOLUTIONS = (0.4, 0.6, 0.8)
FIBRO_MARKERS = (
    "Col1a1", "Col1a2", "Col3a1", "Dcn", "Lum", "Pdgfra", "Pdpn",
    "Pi16", "Dpt", "Col15a1",
)
PERICYTE_MARKERS = ("Rgs5", "Kcnj8", "Abcc9", "Cspg4", "Pdgfrb")
MYOFIBROBLAST_MARKERS = ("Acta2", "Tagln", "Myh11", "Cnn1")
IMMUNE_MARKERS = ("Ptprc", "Lyz2", "Lst1", "Tyrobp")
ENDOTHELIAL_MARKERS = ("Pecam1", "Cdh5", "Kdr", "Emcn")
EPITHELIAL_MARKERS = ("Epcam", "Krt8", "Krt18", "Lrp2", "Aqp1", "Slc34a1")
TARGETS = ("Col5a1", "Itgav", "Itgb3", "Itgb5", "Col1a1", "Col1a2", "Acta2")
EXPECTED_SAMPLES = {
    "GSM8819030": "CKO_vehicle",
    "GSM8819031": "CKO_vehicle",
    "GSM8819032": "CKO_vehicle",
    "GSM8819033": "CKO_vehicle",
    "GSM8819034": "CKO_cilengitide",
    "GSM8819035": "CKO_cilengitide",
    "GSM8819036": "CKO_cilengitide",
    "GSM8819037": "CKO_cilengitide",
    "GSM8819038": "WT_vehicle",
    "GSM8819039": "WT_vehicle",
    "GSM8819040": "WT_vehicle",
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def sample_id(path: Path) -> str:
    return path.name.split("_", 1)[0]


def mean_signature(matrix: ad.AnnData, genes: tuple[str, ...]) -> float:
    present = [gene for gene in genes if gene in matrix.var_names]
    if not present:
        return 0.0
    return float(matrix[:, present].X.mean())


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--data-dir", type=Path,
        default=Path.home() / ".cache/eds-gse290664/inspect",
        help="Directory containing the 11 GEO filtered_feature_bc_matrix.h5 files",
    )
    parser.add_argument(
        "--output-dir", type=Path,
        default=Path("research/gse290664-results/issue110"),
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    files = sorted(args.data_dir.glob("GSM*_filtered_feature_bc_matrix.h5"))
    observed = {sample_id(path) for path in files}
    if observed != set(EXPECTED_SAMPLES) or len(files) != 11:
        raise SystemExit(f"Expected 11 GEO matrices, found {sorted(observed)}")

    samples: list[ad.AnnData] = []
    for path in files:
        sid = sample_id(path)
        matrix = sc.read_10x_h5(path, gex_only=True)
        matrix.var_names_make_unique()
        matrix.obs["sample"] = sid
        matrix.obs["title"] = path.name.removesuffix("_filtered_feature_bc_matrix.h5")
        matrix.obs["group"] = EXPECTED_SAMPLES[sid]
        samples.append(matrix)

    data = sc.concat(
        samples,
        join="inner",
        label="sample_key",
        keys=[sample_id(path) for path in files],
        index_unique=":",
    )
    data.var["mitochondrial"] = data.var_names.str.startswith("mt-")
    sc.pp.calculate_qc_metrics(
        data, qc_vars=["mitochondrial"], inplace=True, percent_top=None, log1p=False
    )
    data.obs["qc_keep"] = (
        (data.obs.n_genes_by_counts > 100)
        & (data.obs.total_counts > 500)
        & (data.obs.pct_counts_mitochondrial < 10)
    )
    qc = (
        data.obs.groupby(["sample", "title", "group"], observed=True)
        .agg(n_filtered_matrix_cells=("qc_keep", "size"), n_qc_retained=("qc_keep", "sum"))
        .reset_index()
    )
    data = data[data.obs.qc_keep].copy()
    sc.pp.normalize_total(data, target_sum=1e4)
    sc.pp.log1p(data)
    sc.pp.highly_variable_genes(data, n_top_genes=2000, flavor="seurat")

    hvg = data[:, data.var.highly_variable].copy()
    sc.pp.scale(hvg, max_value=10)
    sc.tl.pca(hvg, n_comps=30, svd_solver="arpack", random_state=SEED)
    sc.pp.neighbors(
        hvg,
        n_neighbors=15,
        n_pcs=30,
        random_state=SEED,
        transformer=KNeighborsTransformer(n_neighbors=15, mode="distance"),
    )

    marker_rows: list[dict[str, object]] = []
    candidate_rows: list[dict[str, object]] = []
    selected_cell_ids: dict[float, dict[str, set[str]]] = {}
    for resolution in RESOLUTIONS:
        key = f"leiden_{resolution:.1f}"
        sc.tl.leiden(
            hvg,
            resolution=resolution,
            random_state=SEED,
            flavor="igraph",
            n_iterations=2,
            key_added=key,
        )
        data.obs[key] = hvg.obs[key].astype(str).to_numpy()
        labels = data.obs[key].astype(str).to_numpy()
        clusters = sorted(set(labels), key=int)
        cluster_scores: list[tuple[str, float]] = []
        for cluster in clusters:
            mask = labels == cluster
            subset = data[mask]
            fib_score = mean_signature(subset, FIBRO_MARKERS)
            cluster_scores.append((cluster, fib_score))
            marker_rows.append({
                "resolution": resolution,
                "cluster": cluster,
                "n_cells": int(mask.sum()),
                "n_samples": int(subset.obs["sample"].nunique()),
                "fibroblast_marker_mean_lognorm": fib_score,
                "pericyte_marker_mean_lognorm": mean_signature(subset, PERICYTE_MARKERS),
                "myofibroblast_marker_mean_lognorm": mean_signature(subset, MYOFIBROBLAST_MARKERS),
                "immune_marker_mean_lognorm": mean_signature(subset, IMMUNE_MARKERS),
                "endothelial_marker_mean_lognorm": mean_signature(subset, ENDOTHELIAL_MARKERS),
                "epithelial_marker_mean_lognorm": mean_signature(subset, EPITHELIAL_MARKERS),
            })

        best_cluster = max(cluster_scores, key=lambda item: item[1])[0]
        candidate = labels == best_cluster
        candidate_data = data[candidate]
        sample_counts = candidate_data.obs.groupby("sample", observed=True).size().to_dict()
        candidate_rows.append({
            "resolution": resolution,
            "marker_high_cluster": best_cluster,
            "total_candidate_cells": int(candidate.sum()),
            "fibroblast_marker_mean_lognorm": max(score for _, score in cluster_scores),
            "candidate_cells_by_sample": json.dumps({key: int(sample_counts.get(key, 0)) for key in EXPECTED_SAMPLES}),
        })
        selected_cell_ids[resolution] = {}
        for sid, group in candidate_data.obs.groupby("sample", observed=True):
            selected_cell_ids[resolution][sid] = {
                str(index).split(":", 1)[0] for index in group.index
            }

    # Sum raw counts within each animal's candidate cells; CPM is descriptive.
    pseudobulk_rows: list[dict[str, object]] = []
    for resolution in RESOLUTIONS:
        for path in files:
            sid = sample_id(path)
            selected = selected_cell_ids[resolution].get(sid, set())
            raw = sc.read_10x_h5(path, gex_only=True)
            raw.var_names_make_unique()
            barcodes = [barcode for barcode in raw.obs_names if barcode in selected]
            raw = raw[barcodes, :]
            total_umi = int(raw.X.sum()) if raw.n_obs else 0
            row: dict[str, object] = {
                "resolution": resolution,
                "sample": sid,
                "sample_title": path.name.removesuffix("_filtered_feature_bc_matrix.h5"),
                "group": EXPECTED_SAMPLES[sid],
                "n_candidate_cells": int(raw.n_obs),
                "total_candidate_cell_umi": total_umi,
            }
            for gene in TARGETS:
                if gene in raw.var_names and raw.n_obs:
                    values = raw.X[:, raw.var_names.get_loc(gene)].toarray().ravel()
                    counts = int(values.sum())
                    row[f"{gene}_raw_umi"] = counts
                    row[f"{gene}_pct_cells_detected"] = round(100 * float((values > 0).mean()), 2)
                    row[f"{gene}_cpm"] = round(1e6 * counts / total_umi, 2) if total_umi else 0.0
                else:
                    row[f"{gene}_raw_umi"] = 0
                    row[f"{gene}_pct_cells_detected"] = 0.0
                    row[f"{gene}_cpm"] = 0.0
            pseudobulk_rows.append(row)

    qc.to_csv(args.output_dir / "cell-qc-by-sample.tsv", sep="\t", index=False)
    pd.DataFrame(marker_rows).to_csv(args.output_dir / "cluster-marker-summary.tsv", sep="\t", index=False)
    pd.DataFrame(candidate_rows).to_csv(args.output_dir / "candidate-cluster-sensitivity.tsv", sep="\t", index=False)
    pd.DataFrame(pseudobulk_rows).to_csv(args.output_dir / "per-sample-target-pseudobulk.tsv", sep="\t", index=False)

    metadata = {
        "seed": SEED,
        "qc": {"genes_gt": 100, "umis_gt": 500, "mitochondrial_pct_lt": 10},
        "normalization": "10,000 total counts per cell followed by natural-log transform",
        "highly_variable_genes": 2000,
        "pca_components": 30,
        "neighbors": 15,
        "leiden_resolutions": RESOLUTIONS,
        "candidate_rule": "At each resolution, use the cluster with the highest mean log-normalized expression across the fixed kidney stromal/fibroblast marker panel; report competing lineage marker summaries.",
        "raw_counts": "Summed by GEO sample within candidate cells. GEO sample-to-animal mapping was not independently verified; no animal-level inference is made.",
        "input_files": [{"name": path.name, "bytes": path.stat().st_size} for path in files],
        "versions": {
            "python": __import__("platform").python_version(),
            "scanpy": version("scanpy"),
            "anndata": version("anndata"),
            "numpy": np.__version__,
            "pandas": pd.__version__,
            "scipy": scipy.__version__,
            "h5py": h5py.__version__,
            "igraph": version("igraph"),
            "leidenalg": version("leidenalg"),
        },
        "cell_level_inference": False,
        "genome_wide_differential_expression": False,
    }
    (args.output_dir / "analysis-manifest.json").write_text(json.dumps(metadata, indent=2) + "\n")


if __name__ == "__main__":
    main()
