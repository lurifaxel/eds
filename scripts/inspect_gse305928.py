#!/usr/bin/env python3
"""Describe COL5A1/2 counts per million in GSE305928, without inference."""
import argparse
import csv
import gzip
import json
from pathlib import Path

PAIRS = (('307', '96492', '96493'), ('3157', '96496', '96497'), ('3159', '96500', '96501'))
GENES = ('COL5A1', 'COL5A2')


def describe(lines):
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
    result = {}
    for gene, counts in genes.items():
        result[gene] = {}
        for label, control, treated in PAIRS:
            a, b = samples.index(control), samples.index(treated)
            if counts[a] == 0:
                raise ValueError('Zero control count')
            result[gene][label] = (counts[b] / totals[b]) / (counts[a] / totals[a])
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('counts', type=Path)
    args = parser.parse_args()
    with gzip.open(args.counts, 'rt', encoding='utf-8', newline='') as file:
        print(json.dumps(describe(file), indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
