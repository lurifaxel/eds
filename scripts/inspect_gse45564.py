#!/usr/bin/env python3
"""Describe two directly measured GSE45564 transcript clusters."""
import argparse
import csv
import gzip
import hashlib
import json
import math
import statistics
from pathlib import Path

TARGETS = {'8159142': 'COL5A1', '8057620': 'COL5A2'}
CONTROL = ('GSM1109793', 'GSM1109794', 'GSM1109795')
TREATED = ('GSM1109796', 'GSM1109797', 'GSM1109798')


def table(lines, marker):
    for line in lines:
        if line.strip() == marker:
            return csv.DictReader(lines, delimiter='\t')
    raise ValueError(f'Missing table marker: {marker}')


def describe(matrix, annotations):
    mappings = {}
    for row in table(annotations, '!platform_table_begin'):
        probe = row['ID']
        if probe in TARGETS:
            if probe in mappings:
                raise ValueError('Duplicate target annotation')
            mappings[probe] = row['Gene symbol']
    if mappings != TARGETS:
        raise ValueError('Missing or changed target annotations')

    reader = table(matrix, '!series_matrix_table_begin')
    columns = reader.fieldnames
    if not columns or len(columns) != 7 or set(columns) != {'ID_REF', *CONTROL, *TREATED}:
        raise ValueError('Unexpected sample columns')
    results = {}
    for row in reader:
        probe = row['ID_REF']
        if probe not in TARGETS:
            continue
        gene = TARGETS[probe]
        if gene in results:
            raise ValueError('Duplicate target row')
        groups = [[float(row[sample]) for sample in samples] for samples in (CONTROL, TREATED)]
        if not all(math.isfinite(value) for group in groups for value in group):
            raise ValueError('Non-finite signal')
        means = [statistics.mean(group) for group in groups]
        delta = means[1] - means[0]
        results[gene] = {
            'probe': probe,
            'control_log2': groups[0],
            'treated_log2': groups[1],
            'control_mean_log2': means[0],
            'treated_mean_log2': means[1],
            'control_sd_log2': statistics.stdev(groups[0]),
            'treated_sd_log2': statistics.stdev(groups[1]),
            'mean_difference_log2': delta,
            'ratio_of_geometric_means': 2 ** delta,
        }
    if set(results) != set(TARGETS.values()):
        raise ValueError('Missing target rows')
    return results


def sha256(path):
    digest = hashlib.sha256()
    with path.open('rb') as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b''):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('matrix', type=Path)
    parser.add_argument('annotation', type=Path)
    args = parser.parse_args()
    with gzip.open(args.matrix, 'rt', encoding='utf-8', newline='') as matrix, \
            gzip.open(args.annotation, 'rt', encoding='utf-8', newline='') as annotations:
        results = describe(matrix, annotations)
    print(json.dumps({'matrix_sha256': sha256(args.matrix),
                      'annotation_sha256': sha256(args.annotation),
                      'control_samples': CONTROL, 'treated_samples': TREATED,
                      'results': results}, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
