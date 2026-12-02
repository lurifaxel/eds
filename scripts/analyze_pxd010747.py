#!/usr/bin/env python3
"""Summarize collagen V peak areas from PRIDE project PXD010747."""

from __future__ import annotations

import argparse
import csv
import math
import re
import statistics
from collections import defaultdict
from pathlib import Path
from typing import TextIO

SAMPLE = re.compile(r"^NC_(PDGF_DTT|PDGF|DTT|CONTROL)_([123])_([ABC])$")
PROTEINS = {"P20908": "COL5A1", "P05997": "COL5A2"}
CONDITIONS = ("CONTROL", "PDGF", "DTT", "PDGF_DTT")
BIOLOGICAL_REPLICATES = ("1", "2", "3")
TECHNICAL_REPLICATES = ("A", "B", "C")


def summarize(source: TextIO) -> tuple[
    dict[str, dict[str, list[float]]], dict[str, dict[str, float]], dict[str, float]
]:
    """Calculate relative peak areas and average technical runs within each culture."""
    reader = csv.DictReader(source)
    if not reader.fieldnames:
        raise ValueError("Missing CSV header")
    sample_columns = [name for name in reader.fieldnames if SAMPLE.fullmatch(name)]
    expected = {
        f"NC_{condition}_{biological}_{technical}"
        for condition in CONDITIONS
        for biological in BIOLOGICAL_REPLICATES
        for technical in TECHNICAL_REPLICATES
    }
    if set(sample_columns) != expected or len(sample_columns) != len(expected):
        raise ValueError("Expected 36 samples across four conditions and three replicates")

    totals = {column: 0.0 for column in sample_columns}
    calibrant: dict[str, float] = {}
    target_rows: dict[str, dict[str, float]] = {}
    for row in reader:
        if row.get("Use", "").upper() != "TRUE":
            continue
        accession = row.get("Peak Name", "")
        values: dict[str, float] = {}
        for column in sample_columns:
            raw = row.get(column, "")
            if not raw or raw.upper() in {"N/A", "NA"}:
                continue
            value = float(raw)
            if not math.isfinite(value) or value < 0:
                raise ValueError(f"Invalid peak area for {accession} in {column}")
            totals[column] += value
            values[column] = value
        if accession in PROTEINS:
            if accession in target_rows:
                raise ValueError(f"Duplicate protein accession: {accession}")
            target_rows[accession] = values
        elif accession == "[ RT-Cal protein ]":
            calibrant = values

    if set(target_rows) != set(PROTEINS):
        raise ValueError("Missing a directly measured collagen V protein")
    if set(calibrant) != set(sample_columns):
        raise ValueError("Missing RT-Cal protein values needed to report denominator composition")
    if any(total <= 0 for total in totals.values()):
        raise ValueError("A sample has no included peak area")

    abundance: dict[str, dict[str, list[float]]] = {}
    fold_change: dict[str, dict[str, float]] = {}
    for accession, gene in PROTEINS.items():
        groups: dict[str, list[float]] = defaultdict(list)
        for condition in CONDITIONS:
            for biological in BIOLOGICAL_REPLICATES:
                technical_values = []
                for technical in TECHNICAL_REPLICATES:
                    column = f"NC_{condition}_{biological}_{technical}"
                    if column not in target_rows[accession]:
                        raise ValueError(f"Missing {accession} signal in {column}")
                    technical_values.append(target_rows[accession][column] / totals[column])
                groups[condition].append(statistics.mean(technical_values))
        abundance[gene] = dict(groups)
        control_mean = statistics.mean(groups["CONTROL"])
        fold_change[gene] = {
            condition: statistics.mean(values) / control_mean
            for condition, values in groups.items()
        }
    metadata = {
        "included_total_min": min(totals.values()),
        "included_total_max": max(totals.values()),
        "rt_cal_fraction_min": min(calibrant[column] / totals[column] for column in sample_columns),
        "rt_cal_fraction_max": max(calibrant[column] / totals[column] for column in sample_columns),
    }
    return abundance, fold_change, metadata


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("peak_areas", type=Path, help="PXD010747 ProteinPeakareas.csv")
    args = parser.parse_args()
    with args.peak_areas.open(newline="", encoding="utf-8") as source:
        abundance, fold_change, metadata = summarize(source)

    print("Relative included-peak-area fraction by biological culture")
    print("gene\tcondition\tculture_1\tculture_2\tculture_3\tgroup_mean")
    for gene, conditions in abundance.items():
        for condition, values in conditions.items():
            print(f"{gene}\t{condition}\t" + "\t".join(f"{value:.8g}" for value in values)
                  + f"\t{statistics.mean(values):.8g}")
    print("Relative group-mean ratio to untreated control")
    print("gene\tcondition\tratio\tlog2_ratio")
    for gene, conditions in fold_change.items():
        for condition, ratio in conditions.items():
            print(f"{gene}\t{condition}\t{ratio:.6f}\t{math.log2(ratio):+.6f}")
    print("Included peak-area total range\t" + f"{metadata['included_total_min']:.3f}"
          + "\t" + f"{metadata['included_total_max']:.3f}")
    print("RT-Cal fraction of included total range\t"
          + f"{metadata['rt_cal_fraction_min']:.6f}\t{metadata['rt_cal_fraction_max']:.6f}")


if __name__ == "__main__":
    main()
