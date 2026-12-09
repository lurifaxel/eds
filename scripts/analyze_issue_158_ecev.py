#!/usr/bin/env python3
"""Descriptive fixed-panel analysis of GSE293186 ECEV RNA-seq counts.

Input and generated summaries remain under ignored data/issue-158-ecev-collagen-v/.
No inferential p-values are calculated because donor/replicate independence is unclear.
"""
from __future__ import annotations

import csv
import gzip
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "issue-158-ecev-collagen-v"
INPUT = DATA / "GSE293186_gene_count.csv.gz"
OUTPUT = DATA / "fixed_panel_descriptive.json"

# Fixed from the primary paper's stated ECEV/ETV1/ECM mechanism and its measured
# collagen and matrix endpoints. These are contextual markers, not an unbiased panel.
PANEL = (
    "COL5A1", "COL5A2", "COL1A1", "COL1A2", "COL3A1", "FN1", "ELN",
    "ACTA2", "MMP1", "ETV1", "FGF2",
)
GROUPS = {
    "control": ("CTRL_72h_1", "CTRL_72h_2", "CTRL_72h_3"),
    "ecev": ("ECEV_72h_1", "ECEV_72h_2", "ECEV_72h_3"),
}


def load_counts() -> list[dict[str, str]]:
    with gzip.open(INPUT, "rt", newline="") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
        columns = list(reader.fieldnames or [])
    expected = [*GROUPS["control"], *GROUPS["ecev"]]
    if not set(expected).issubset(columns):
        raise ValueError(f"Missing expected sample columns: {set(expected) - set(columns)}")
    return rows


def main() -> None:
    rows = load_counts()
    genes: dict[str, dict[str, str]] = {}
    for row in rows:
        symbol = row.get("gene_name", "")
        if symbol in PANEL:
            if symbol in genes:
                raise ValueError(f"Non-unique gene symbol in count table: {symbol}")
            genes[symbol] = row
    if set(genes) != set(PANEL):
        raise ValueError(f"Missing panel genes: {set(PANEL) - set(genes)}")

    # DESeq2-style median-of-ratios size factors, used only for descriptive scaling.
    positive_rows = []
    sample_columns = [*GROUPS["control"], *GROUPS["ecev"]]
    for row in rows:
        values = [int(float(row[column])) for column in sample_columns]
        if all(value > 0 for value in values):
            geometric_mean = math.exp(sum(math.log(value) for value in values) / len(values))
            positive_rows.append((row, geometric_mean))
    ratios: dict[str, list[float]] = {column: [] for column in sample_columns}
    for row, geometric_mean in positive_rows:
        for column in sample_columns:
            ratios[column].append(int(float(row[column])) / geometric_mean)
    factors = {column: sorted(values)[len(values) // 2] for column, values in ratios.items()}
    # Average the two central values for even-sized distributions.
    for column, values in ratios.items():
        if len(values) % 2 == 0:
            ordered = sorted(values)
            factors[column] = (ordered[len(values)//2 - 1] + ordered[len(values)//2]) / 2

    result = {
        "accession": "GSE293186",
        "scale": "raw feature-count table with DESeq2-style median-ratio size-factor descriptive normalization",
        "size_factors": factors,
        "panel": {},
        "inference": "none; sample independence and donor mapping are not established",
    }
    for symbol in PANEL:
        row = genes[symbol]
        group_means = {}
        for group, samples in GROUPS.items():
            normalized = [int(float(row[sample])) / factors[sample] for sample in samples]
            group_means[group] = sum(normalized) / len(normalized)
        ratio = group_means["ecev"] / group_means["control"]
        result["panel"][symbol] = {
            "ensembl_gene_id": row["gene_id"],
            "control_mean_normalized_count": group_means["control"],
            "ecev_mean_normalized_count": group_means["ecev"],
            "ecev_to_control_ratio": ratio,
            "log2_ratio": math.log2(ratio),
        }
    OUTPUT.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
