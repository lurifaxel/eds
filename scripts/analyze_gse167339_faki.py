#!/usr/bin/env python3
"""Summarize fixed genes from GEO GSE167339 10x count matrices."""

import argparse
import csv
import gzip
import hashlib
import json
import math
from collections import defaultdict
from pathlib import Path

PANEL = {
    "COL5A1": "ENSG00000130635", "COL5A2": "ENSG00000204262",
    "COL1A1": "ENSG00000108821", "COL1A2": "ENSG00000164692",
    "COL3A1": "ENSG00000168542", "MMP1": "ENSG00000196611",
    "MMP3": "ENSG00000149968", "MMP10": "ENSG00000166670",
    "TIMP1": "ENSG00000102265", "TIMP2": "ENSG00000035862",
    "EGR1": "ENSG00000120738", "MFGE8": "ENSG00000140545",
    "ACTA2": "ENSG00000107796", "POSTN": "ENSG00000133110",
}
SAMPLES = {
    "GSM5102531": (1, "control"), "GSM5102532": (1, "strain_vehicle"),
    "GSM5102533": (1, "strain_faki"), "GSM5102534": (2, "control"),
    "GSM5102535": (2, "strain_vehicle"), "GSM5102536": (2, "strain_vehicle"),
    "GSM5102537": (2, "strain_faki"),
}


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def verify_source_manifest(data_dir, manifest_path):
    expected = {}
    samples_by_suffix = defaultdict(set)
    with manifest_path.open(newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            name, gsm = row["file"], row["gsm"]
            if name in expected or gsm not in SAMPLES or not name.startswith(gsm + "_"):
                raise ValueError(f"Invalid or duplicate pinned manifest row: {name}")
            expected[name] = (int(row["bytes"]), row["sha256"])
            for suffix in ("barcodes.tsv.gz", "features.tsv.gz", "matrix.mtx.gz"):
                if name.endswith("_" + suffix):
                    samples_by_suffix[suffix].add(gsm)
                    break
            else:
                raise ValueError(f"Unexpected source file type: {name}")
    if len(expected) != 21 or any(samples_by_suffix[s] != set(SAMPLES) for s in samples_by_suffix) or len(samples_by_suffix) != 3:
        raise ValueError("Pinned manifest must list three file types for all seven analyzed samples")
    for name, (size, digest) in expected.items():
        path = data_dir / name
        if not path.is_file():
            raise ValueError(f"Missing pinned source file: {name}")
        actual_size = path.stat().st_size
        actual_digest = sha256(path)
        if actual_size != size or actual_digest != digest:
            raise ValueError(f"Pinned source mismatch for {name}: {actual_size}/{actual_digest}")
    return expected


def get_file(root, gsm, suffix):
    matches = list(root.glob(f"{gsm}_*_{suffix}"))
    if len(matches) != 1:
        raise ValueError(f"Expected one {gsm} {suffix}, found {len(matches)}")
    return matches[0]


def read_features(path):
    rows = [line.decode().rstrip("\r\n").split("\t") for line in gzip.open(path, "rb")]
    matches = defaultdict(list)
    for i, row in enumerate(rows):
        if len(row) >= 2:
            for symbol, ensembl in PANEL.items():
                if row[1] == symbol:
                    if row[0] != ensembl:
                        raise ValueError(f"Ensembl mismatch for {symbol}: {row[0]} != {ensembl}")
                    matches[symbol].append(i)
    for symbol, idx in matches.items():
        if len(idx) != 1:
            raise ValueError(f"Feature {symbol} maps to {len(idx)} rows")
    missing = set(PANEL) - matches.keys()
    if missing:
        raise ValueError(f"Missing panel features: {sorted(missing)}")
    return rows, {k: v[0] for k, v in matches.items()}


def read_matrix(path, feature_path, barcode_path):
    features, indices = read_features(feature_path)
    barcodes = sum(1 for _ in gzip.open(barcode_path, "rb"))
    with gzip.open(path, "rt") as f:
        header = f.readline().strip()
        while header.startswith("%"):
            header = f.readline().strip()
        n_features, n_cells, declared_nnz = map(int, header.split())
        if n_features != len(features) or n_cells != barcodes:
            raise ValueError(f"Matrix shape mismatch: {(n_features,n_cells)} vs {(len(features),barcodes)}")
        targets = {v: k for k, v in indices.items()}
        gene_counts = {g: 0 for g in PANEL}
        gene_cells = {g: 0 for g in PANEL}
        cell_totals = [0] * n_cells
        cell_hits = {g: set() for g in PANEL}
        nnz = 0
        for line in f:
            i, j, count = map(int, line.split())
            i -= 1; j -= 1
            nnz += 1
            cell_totals[j] += count
            if i in targets:
                gene = targets[i]
                gene_counts[gene] += count
                cell_hits[gene].add(j)
        if nnz != declared_nnz:
            raise ValueError(f"Nonzero count mismatch: {nnz} != {declared_nnz}")
    for gene in PANEL:
        gene_cells[gene] = len(cell_hits[gene])
    return {"cells": n_cells, "total_umis": sum(cell_totals), "counts": gene_counts,
            "detected_cells": gene_cells, "feature_count": len(features), "nnz": nnz,
            "hashes": {p.name: sha256(p) for p in (path, feature_path, barcode_path)}}


def pool(rows):
    out = {"cells": sum(x["cells"] for x in rows),
           "total_umis": sum(x["total_umis"] for x in rows),
           "counts": {g: sum(x["counts"][g] for x in rows) for g in PANEL},
           "detected_cells": {g: sum(x["detected_cells"][g] for x in rows) for g in PANEL}}
    return out


def summarize(samples):
    contrasts = {
        "donor1_strain_faki_vs_strain_vehicle": (pool([samples["GSM5102533"]]), pool([samples["GSM5102532"]])),
        "donor2_strain_faki_vs_pooled_strain_vehicle": (pool([samples["GSM5102537"]]), pool([samples["GSM5102535"], samples["GSM5102536"]])),
        "donor2_strain_faki_vs_vehicle_v1": (pool([samples["GSM5102537"]]), pool([samples["GSM5102535"]])),
        "donor2_strain_faki_vs_vehicle_repeat": (pool([samples["GSM5102537"]]), pool([samples["GSM5102536"]])),
        "donor2_strain_vehicle_vs_control": (pool([samples["GSM5102535"], samples["GSM5102536"]]), pool([samples["GSM5102534"]])),
        "donor1_strain_vehicle_vs_control": (pool([samples["GSM5102532"]]), pool([samples["GSM5102531"]])),
    }
    results = []
    for name, (case, ref) in contrasts.items():
        for gene in PANEL:
            case_cpm = case["counts"][gene] / case["total_umis"] * 10000
            ref_cpm = ref["counts"][gene] / ref["total_umis"] * 10000
            case_det = case["detected_cells"][gene] / case["cells"] * 100
            ref_det = ref["detected_cells"][gene] / ref["cells"] * 100
            results.append({"contrast": name, "gene": gene, "case_counts": case["counts"][gene],
                            "case_umis": case["total_umis"], "case_cells": case["cells"],
                            "case_cpm10k": case_cpm, "case_detection_pct": case_det,
                            "reference_counts": ref["counts"][gene], "reference_umis": ref["total_umis"],
                            "reference_cells": ref["cells"], "reference_cpm10k": ref_cpm,
                            "reference_detection_pct": ref_det,
                            "delta_cpm10k": case_cpm-ref_cpm,
                            "delta_log2_cpm10k_plus_0_1": math.log2(case_cpm+0.1)-math.log2(ref_cpm+0.1),
                            "delta_detection_percentage_points": case_det-ref_det})
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", type=Path, default=Path("data/geo/GSE167339"))
    ap.add_argument("--out-dir", type=Path, default=Path("research/outputs/issue-145"))
    ap.add_argument("--source-manifest", type=Path, default=Path("research/outputs/issue-145/source_manifest.tsv"))
    args = ap.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)
    verify_source_manifest(args.data_dir, args.source_manifest)
    samples = {}
    file_manifest = []
    for gsm, (donor, condition) in SAMPLES.items():
        matrix = get_file(args.data_dir, gsm, "matrix.mtx.gz")
        features = get_file(args.data_dir, gsm, "features.tsv.gz")
        barcodes = get_file(args.data_dir, gsm, "barcodes.tsv.gz")
        x = read_matrix(matrix, features, barcodes)
        x.update({"donor": donor, "condition": condition, "gsm": gsm})
        samples[gsm] = x
        for path, digest in x["hashes"].items():
            file_manifest.append({"file": path, "sha256": digest, "bytes": (args.data_dir/path).stat().st_size})
    with (args.out_dir / "sample_qc.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["gsm", "donor", "condition", "cells", "total_umis", "feature_count", "nnz"], lineterminator="\n")
        w.writeheader()
        for gsm, x in samples.items():
            w.writerow({k: x[k] for k in w.fieldnames})
    with (args.out_dir / "gene_summary.csv").open("w", newline="") as f:
        rows = summarize(samples)
        w = csv.DictWriter(f, fieldnames=rows[0].keys(), lineterminator="\n"); w.writeheader(); w.writerows(rows)
    payload = {"accession": "GSE167339", "scope": "processed per-sample 10x matrices GSM5102531-2537 only",
               "excluded": "GSM5102538 mixed hashtag conditions unresolved; raw archive and reads not downloaded",
               "panel_ensembl": PANEL, "files": file_manifest,
               "sources": ["https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE167339",
                           "https://doi.org/10.1038/s41467-021-25410-z"],
               "article_license": "CC BY 4.0; GEO source data not redistributed"}
    (args.out_dir / "input_manifest.json").write_text(json.dumps(payload, indent=2)+"\n")
    print(f"Analyzed {len(samples)} matrices; {sum(x['cells'] for x in samples.values())} cells; outputs: {args.out_dir}")


if __name__ == "__main__":
    main()
