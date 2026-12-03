#!/usr/bin/env python3
"""Summarize direct collagen V RNA measurements in GEO series GSE246298."""

import argparse
import csv
import gzip
import hashlib
import json
import math
import statistics
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


FILES = {
    "series_matrix": "GSE246298_series_matrix.txt.gz",
    "raw_counts": "GSE246298_raw_counts.txt.gz",
    "normalized_counts": "GSE246298_DESeq2_normalized_table.txt.gz",
}
BASE_URL = "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE246nnn/GSE246298/"
GROUPS = {
    "control": "1",
    "fibrosis_dmso": "2",
    "fibrosis_azd4547": "3",
}
TARGETS = ("COL5A1", "COL5A2")


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def download_inputs(data_dir):
    data_dir.mkdir(parents=True, exist_ok=True)
    manifest = {"dataset": "GSE246298", "retrieved_utc": datetime.now(timezone.utc).isoformat(), "files": {}}
    for key, name in FILES.items():
        subdir = "suppl/" if key != "series_matrix" else ""
        url = f"{BASE_URL}{subdir}{name}"
        path = data_dir / name
        if not path.exists():
            temporary = path.with_suffix(path.suffix + ".tmp")
            with urllib.request.urlopen(url, timeout=60) as response, open(temporary, "wb") as target:
                while chunk := response.read(1024 * 1024):
                    target.write(chunk)
            temporary.replace(path)
        manifest["files"][key] = {"filename": name, "url": url, "bytes": path.stat().st_size, "sha256": sha256(path)}
    manifest_path = data_dir / "manifest.json"
    temporary = manifest_path.with_suffix(".json.tmp")
    temporary.write_text(json.dumps(manifest, indent=2) + "\n")
    temporary.replace(manifest_path)
    return manifest


def read_expression(path, targets):
    with gzip.open(path, "rt", newline="") as source:
        reader = csv.reader(source, delimiter="\t")
        header = next(reader)
        samples = header[1:]
        if len(samples) != 9 or len(set(samples)) != 9:
            raise ValueError("Expected nine unique GSE246298 organoid sample columns")
        found = {}
        for row in reader:
            if row and row[0] in targets:
                if row[0] in found:
                    raise ValueError(f"Duplicate gene row: {row[0]}")
                if len(row) != 10:
                    raise ValueError(f"Unexpected sample count for {row[0]}")
                found[row[0]] = [float(value) for value in row[1:]]
    missing = set(targets) - set(found)
    if missing:
        raise ValueError(f"Missing direct target rows: {', '.join(sorted(missing))}")
    return samples, found


def median_ratio_size_factors(path):
    with gzip.open(path, "rt", newline="") as source:
        reader = csv.reader(source, delimiter="\t")
        samples = next(reader)[1:]
        ratios = [[] for _ in samples]
        positive_genes = 0
        for row in reader:
            if not row:
                continue
            counts = [float(value) for value in row[1:]]
            if len(counts) != len(samples):
                raise ValueError(f"Unexpected sample count for {row[0]}")
            if all(value > 0 for value in counts):
                geometric_mean = math.exp(sum(math.log(value) for value in counts) / len(counts))
                for index, value in enumerate(counts):
                    ratios[index].append(value / geometric_mean)
                positive_genes += 1
    if not positive_genes or any(not values for values in ratios):
        raise ValueError("Cannot estimate median-of-ratios size factors")
    return samples, [statistics.median(values) for values in ratios], positive_genes


def summarize(samples, raw, normalized):
    sample_groups = {}
    for sample in samples:
        prefix, replicate = sample.rsplit("-", 1)
        group = next((name for name, suffix in GROUPS.items() if suffix == replicate), None)
        if group is None:
            raise ValueError(f"Unexpected sample label: {sample}")
        sample_groups.setdefault(group, []).append(sample)
    if any(len(sample_groups.get(group, [])) != 3 for group in GROUPS):
        raise ValueError("Expected three samples in each documented treatment group")

    results = {}
    for gene in TARGETS:
        normalized_by_sample = dict(zip(samples, normalized[gene]))
        raw_by_sample = dict(zip(samples, raw[gene]))
        group_values = {
            group: {
                "samples": sorted(sample_groups[group]),
                "raw_counts": [raw_by_sample[sample] for sample in sorted(sample_groups[group])],
                "normalized_counts": [normalized_by_sample[sample] for sample in sorted(sample_groups[group])],
                "mean_log2_normalized_plus_0_5": sum(
                    math.log2(normalized_by_sample[sample] + 0.5)
                    for sample in sample_groups[group]
                ) / 3,
            }
            for group in GROUPS
        }
        group_values["fibrosis_azd4547"]["difference_vs_fibrosis_dmso_log2"] = (
            group_values["fibrosis_azd4547"]["mean_log2_normalized_plus_0_5"]
            - group_values["fibrosis_dmso"]["mean_log2_normalized_plus_0_5"]
        )
        group_values["fibrosis_dmso"]["difference_vs_control_log2"] = (
            group_values["fibrosis_dmso"]["mean_log2_normalized_plus_0_5"]
            - group_values["control"]["mean_log2_normalized_plus_0_5"]
        )
        results[gene] = group_values
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=Path("data/geo/GSE246298"))
    parser.add_argument("--output", type=Path, default=Path("research/gse246298-collagen-v-expression.json"))
    args = parser.parse_args()
    manifest = download_inputs(args.data_dir)
    raw_samples, raw = read_expression(args.data_dir / FILES["raw_counts"], TARGETS)
    normalized_samples, normalized = read_expression(args.data_dir / FILES["normalized_counts"], TARGETS)
    if raw_samples != normalized_samples:
        raise ValueError("Raw and normalized sample columns differ")
    factor_samples, size_factors, positive_genes = median_ratio_size_factors(
        args.data_dir / FILES["raw_counts"]
    )
    if factor_samples != raw_samples:
        raise ValueError("Size-factor sample columns differ")
    normalization_check = {}
    for gene in TARGETS:
        differences = [
            abs(raw[gene][index] / size_factors[index] - normalized[gene][index])
            for index in range(len(raw_samples))
        ]
        relative_differences = [
            differences[index] / normalized[gene][index]
            for index in range(len(raw_samples))
        ]
        normalization_check[gene] = {
            "max_absolute_difference": max(differences),
            "max_relative_difference": max(relative_differences),
            "matches_nine_sample_median_ratio_within_1e-6_relative_error": max(relative_differences) < 1e-6,
        }
    output = {
        "dataset": "GSE246298",
        "method": "Descriptive difference in mean log2(normalized count + 0.5); no inferential model refit",
        "groups": GROUPS,
        "replicate_independence": "GEO labels three samples per group; independent donors or matched replicates are not established",
        "input_sha256": {key: value["sha256"] for key, value in manifest["files"].items()},
        "normalization_check": {
            "method": "DESeq2-style median of ratios using genes positive in all nine organoid samples",
            "positive_genes_used": positive_genes,
            "targets": normalization_check,
            "annotation_note": "GEO sample records state size factors came from 58 DCM and 12 control samples; this conflicts with the nine-sample reconstruction",
        },
        "results": summarize(raw_samples, raw, normalized),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary = args.output.with_suffix(args.output.suffix + ".tmp")
    temporary.write_text(json.dumps(output, indent=2) + "\n")
    temporary.replace(args.output)
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
