#!/usr/bin/env python3
"""Summarize within-line replicate agreement in the GSE320602 count matrix."""

from __future__ import annotations

import argparse
import gzip
import math
import re
from collections import defaultdict
from pathlib import Path
from typing import TextIO

LABEL = re.compile(r"^(Dermal|Oral|Lung)_FB(\d+)_replicate_([12])$")
TARGETS = {"ENSG00000130635_COL5A1", "ENSG00000204262_COL5A2"}


def pearson(left: list[float], right: list[float]) -> float:
    """Return Pearson correlation, rejecting constant vectors."""
    left_mean = sum(left) / len(left)
    right_mean = sum(right) / len(right)
    numerator = sum((x - left_mean) * (y - right_mean) for x, y in zip(left, right))
    left_ss = sum((x - left_mean) ** 2 for x in left)
    right_ss = sum((y - right_mean) ** 2 for y in right)
    if left_ss == 0 or right_ss == 0:
        raise ValueError("Pearson correlation is undefined for a constant vector")
    return numerator / math.sqrt(left_ss * right_ss)


def summarize(source: TextIO, expected_rows: int = 62754) -> tuple[dict[str, float], dict[str, float]]:
    """Return per-line whole-transcript correlations and collagen pair differences."""
    header = next(source).rstrip("\r\n").split("\t")
    if len(header) != 19 or header[0] != "geneID":
        raise ValueError(f"Expected geneID and 18 sample columns; found {len(header) - 1}")

    pairs: dict[tuple[str, str], dict[str, int]] = defaultdict(dict)
    for column, label in enumerate(header[1:]):
        match = LABEL.fullmatch(label)
        if not match:
            raise ValueError(f"Unrecognized sample column: {label}")
        tissue, line, replicate = match.groups()
        pairs[(tissue, line)][replicate] = column
    if len(pairs) != 9 or any(set(pair) != {"1", "2"} for pair in pairs.values()):
        raise ValueError("Expected nine cell lines with replicate 1 and replicate 2")

    library_totals = [0] * 18
    counts_by_sample: list[list[int]] = [[] for _ in range(18)]
    target_values: dict[str, list[int] | None] = {gene: None for gene in TARGETS}
    row_count = 0
    for line in source:
        fields = line.rstrip("\r\n").split("\t")
        if len(fields) != 19:
            raise ValueError(f"Expected 19 fields on row {row_count + 2}; found {len(fields)}")
        gene = fields[0]
        counts = [int(value) for value in fields[1:]]
        if any(value < 0 for value in counts):
            raise ValueError(f"Negative count for {gene}")
        row_count += 1
        for index, count in enumerate(counts):
            library_totals[index] += count
            counts_by_sample[index].append(count)
        if gene in target_values:
            if target_values[gene] is not None:
                raise ValueError(f"Duplicate target row: {gene}")
            target_values[gene] = counts

    if row_count != expected_rows:
        raise ValueError(f"Expected {expected_rows:,} gene rows; found {row_count}")
    if any(total == 0 for total in library_totals):
        raise ValueError("Encountered an empty library")
    if any(counts is None for counts in target_values.values()):
        raise ValueError("Missing a directly measured collagen target row")

    correlations: dict[str, float] = {}
    for (tissue, cell_line), pair in sorted(pairs.items()):
        first, second = pair["1"], pair["2"]
        left = [math.log2(count * 1_000_000 / library_totals[first] + 0.5) for count in counts_by_sample[first]]
        right = [math.log2(count * 1_000_000 / library_totals[second] + 0.5) for count in counts_by_sample[second]]
        correlations[f"{tissue} FB{cell_line}"] = pearson(left, right)

    differences: dict[str, float] = {}
    for gene, counts in target_values.items():
        assert counts is not None
        symbol = gene.rsplit("_", 1)[1]
        for (tissue, cell_line), pair in sorted(pairs.items()):
            first, second = pair["1"], pair["2"]
            first_cpm = counts[first] * 1_000_000 / library_totals[first]
            second_cpm = counts[second] * 1_000_000 / library_totals[second]
            difference = math.log2(second_cpm + 0.5) - math.log2(first_cpm + 0.5)
            differences[f"{symbol} {tissue} FB{cell_line}"] = difference
    return correlations, differences


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("matrix", type=Path, help="GEO supplementary gzipped integer count matrix")
    args = parser.parse_args()
    with gzip.open(args.matrix, "rt", encoding="utf-8") as source:
        correlations, differences = summarize(source)

    print("Within-line Pearson correlations across log2(CPM + 0.5), 62,754 genes")
    for label, value in correlations.items():
        print(f"{label}\t{value:.6f}")
    print("Replicate 2 minus replicate 1: log2(CPM + 0.5)")
    for label, value in differences.items():
        print(f"{label}\t{value:+.6f}")


if __name__ == "__main__":
    main()
