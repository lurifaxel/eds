#!/usr/bin/env python3
"""Describe COL5A1/2 counts per million in GSE305928, without inference."""
import argparse
import csv
import gzip
import json
from pathlib import Path

PAIRS = (
    ('307', '96492', '96493', '96494', '96495'),
    ('3157', '96496', '96497', '96498', '96499'),
    ('3159', '96500', '96501', '96502', '96503'),
)
GENES = ('COL5A1', 'COL5A2')


def read_counts(lines):
    reader = csv.reader(lines, delimiter='\t')
    samples = next(reader)
    if len(samples) != len(set(samples)):
        raise ValueError('Duplicate sample columns')
    totals = [0] * len(samples)
    genes = {}
    for row in reader:
        if len(row) != len(samples) + 1:
            raise ValueError('Unexpected count row length')
        if row[0].startswith('__'):
            continue
        counts = [int(value) for value in row[1:]]
        if any(value < 0 for value in counts):
            raise ValueError('Negative counts')
        totals = [a + b for a, b in zip(totals, counts)]
        if row[0] in GENES:
            if row[0] in genes:
                raise ValueError('Duplicate target gene')
            genes[row[0]] = counts
    if set(genes) != set(GENES) or not all(totals):
        raise ValueError('Missing target genes or empty sample')
    return samples, totals, genes


def describe(lines):
    """Return LatA-to-control CPM ratios for backward-compatible checks."""
    samples, totals, genes = read_counts(lines)
    result = {}
    for gene, counts in genes.items():
        result[gene] = {}
        for label, control, treated, _, _ in PAIRS:
            a, b = samples.index(control), samples.index(treated)
            if counts[a] == 0:
                raise ValueError('Zero control count')
            result[gene][label] = (counts[b] / totals[b]) / (counts[a] / totals[a])
    return result


def describe_conditions(lines):
    """Return within-label CPM and ratios, retaining GEO's recovery labels."""
    samples, totals, genes = read_counts(lines)
    result = {}
    for gene, counts in genes.items():
        result[gene] = {}
        for label, control, treated, recovery_2h, recovery_8h in PAIRS:
            indexes = {"DMSO": control, "LatA_24h": treated,
                       "GEO_rec2h_label": recovery_2h,
                       "GEO_rec8h_label": recovery_8h}
            cpm = {condition: counts[samples.index(sample)] / totals[samples.index(sample)] * 1_000_000
                   for condition, sample in indexes.items()}
            if cpm["DMSO"] == 0:
                raise ValueError('Zero control count')
            result[gene][label] = {
                "cpm": cpm,
                "ratio_to_DMSO": {condition: value / cpm["DMSO"]
                                  for condition, value in cpm.items()
                                  if condition != "DMSO"},
            }
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('counts', type=Path)
    args = parser.parse_args()
    with gzip.open(args.counts, 'rt', encoding='utf-8', newline='') as file:
        lines = file.readlines()
        print(json.dumps({"LatA_vs_DMSO": describe(lines),
                          "conditions": describe_conditions(lines)},
                         indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
