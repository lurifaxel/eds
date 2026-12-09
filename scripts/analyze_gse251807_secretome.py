#!/usr/bin/env python3
"""Summarize prespecified collagen and ECM genes in GSE251807 by batch.

Input files stay under ignored data/. This script reports descriptive ratios only.
"""

from __future__ import annotations

import argparse
import csv
import gzip
import json
import math
import re
from pathlib import Path


# Frozen before reading COL5A1/COL5A2 outcomes. The non-target panel gives context;
# it is not a statistical test of collagen-V selectivity.
GENES = {
    "COL5A1": "ENSG00000130635",
    "COL5A2": "ENSG00000204262",
    "COL1A1": "ENSG00000108821",
    "COL1A2": "ENSG00000164692",
    "COL3A1": "ENSG00000168542",
    "FN1": "ENSG00000115414",
    "ELN": "ENSG00000049540",
    "ACTA2": "ENSG00000107796",
    "MMP1": "ENSG00000196611",
}
TREATMENT_ALIASES = {
    "CM": "CM", "DM": "DM", "DMEM": "DMEM",
    "EV": "sEV", "sEV": "sEV", "NEXO": "NsEV", "NsEV": "NsEV",
}
TREATMENT_DESCRIPTIONS = {
    "CM": "NHDFs exposed to conditioned medium",
    "DM": "NHDFs exposed to depleted medium",
    "DMEM": "NHDFs incubated with DMEM (controls)",
    "sEV": "NHDFs exposed to small extracellular vesicles",
    "NsEV": "NHDFs exposed to non small extracellular vesicles",
}


def open_text(path: Path):
    return gzip.open(path, "rt", newline="") if path.suffix == ".gz" else path.open("r", newline="")


def read_soft(path: Path) -> dict[str, dict[str, str]]:
    samples: dict[str, dict[str, str]] = {}
    current: dict[str, str] | None = None
    current_id = ""
    with open_text(path) as handle:
        for line in handle:
            line = line.rstrip("\n")
            if line.startswith("^SAMPLE = "):
                current_id = line.split("=", 1)[1].strip()
                current = {"gsm": current_id}
                samples[current_id] = current
            elif current is not None:
                if line.startswith("!Sample_title = "):
                    current["title"] = line.split("=", 1)[1].strip()
                elif line.startswith("!Sample_characteristics_ch1 = "):
                    key, sep, value = line.split("=", 1)[1].strip().partition(":")
                    if sep:
                        current[key.strip().lower()] = value.strip()
    return samples


def parse_title(title: str) -> tuple[str, int]:
    match = re.fullmatch(r"([A-Za-z]+)_(\d+)", title)
    if not match or match.group(1) not in TREATMENT_ALIASES:
        raise ValueError(f"Unrecognized GEO sample title: {title!r}")
    return TREATMENT_ALIASES[match.group(1)], int(match.group(2))


def read_matrix(path: Path) -> tuple[list[str], dict[str, list[float]]]:
    with open_text(path) as handle:
        reader = csv.reader(handle)
        header = next(reader)
        if not header or header[0] != "":
            raise ValueError("Expected first matrix column to contain gene IDs")
        columns = header[1:]
        matrix: dict[str, list[float]] = {}
        for row in reader:
            if not row:
                continue
            if len(row) != len(header):
                raise ValueError(f"Malformed row {row[0]!r}: expected {len(header)} fields")
            matrix[row[0]] = [float(value) for value in row[1:]]
    return columns, matrix


def summarize(soft_path: Path, matrix_path: Path) -> dict:
    samples = read_soft(soft_path)
    columns, matrix = read_matrix(matrix_path)
    # GEO SOFT uses EV/NEXO; the processed matrix uses sEV/NsEV.
    by_title = {sample["title"]: sample for sample in samples.values()}
    if len(by_title) != len(samples):
        raise ValueError("GEO sample titles are not unique")
    columns_by_batch: dict[int, dict[str, list[int]]] = {}
    matched_titles: set[str] = set()
    for i, title in enumerate(columns):
        treatment, replicate = parse_title(title)
        geo_label = {"sEV": "EV", "NsEV": "NEXO"}.get(treatment, treatment)
        title_alias = f"{geo_label}_{replicate}"
        sample = by_title.get(title_alias)
        if sample is None:
            raise ValueError(f"Matrix column {title!r} has no GEO SOFT sample")
        if title_alias in matched_titles:
            raise ValueError(f"Multiple matrix columns map to GEO sample {title_alias!r}")
        matched_titles.add(title_alias)
        if sample.get("cell type") != "normal human dermal fibroblasts":
            raise ValueError(f"Unexpected cell type for {title}: {sample.get('cell type')}")
        if sample.get("treatment") != TREATMENT_DESCRIPTIONS[treatment]:
            raise ValueError(f"Treatment label disagrees with matrix title {title!r}")
        batch = int(sample["batch"])
        # Numeric suffixes index samples, not paired donor identities.
        columns_by_batch.setdefault(batch, {}).setdefault(treatment, []).append(i)
        sample["treatment_normalized"] = treatment
        sample["replicate_suffix"] = str(replicate)
    if len(columns) != len(samples):
        raise ValueError("SOFT samples and processed matrix columns differ in number")
    if matched_titles != set(by_title):
        raise ValueError("Processed matrix does not map one-to-one to all GEO samples")
    missing = [symbol for symbol, gene_id in GENES.items() if gene_id not in matrix]
    if missing:
        raise ValueError(f"Frozen panel IDs absent from matrix: {missing}")

    result = {
        "sample_count": len(samples),
        "batch_treatment_n": {
            str(batch): dict(sorted({k: len(v) for k, v in groups.items()}.items()))
            for batch, groups in sorted(columns_by_batch.items())
        },
        "genes": {},
    }
    for symbol, gene_id in GENES.items():
        per_gene = {}
        for batch, groups in sorted(columns_by_batch.items()):
            control_idx = groups.get("DMEM", [])
            if not control_idx:
                continue
            control_values = [matrix[gene_id][i] for i in control_idx]
            control_mean = sum(control_values) / len(control_values)
            group_results = {}
            for treatment, idx in sorted(groups.items()):
                if treatment == "DMEM":
                    continue
                treated_values = [matrix[gene_id][i] for i in idx]
                treated_mean = sum(treated_values) / len(treated_values)
                ratio = treated_mean / control_mean if control_mean else None
                group_results[treatment] = {
                    "n": len(idx),
                    "mean_normalized_count": treated_mean,
                    "mean_dmem_normalized_count": control_mean,
                    "ratio_of_means": ratio,
                    "log2_ratio_of_means": math.log2(ratio) if ratio and ratio > 0 else None,
                }
            per_gene[str(batch)] = group_results
        result["genes"][symbol] = per_gene
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("soft", type=Path)
    parser.add_argument("matrix", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    result = summarize(args.soft, args.matrix)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"Wrote descriptive summary to {args.output}")


if __name__ == "__main__":
    main()
