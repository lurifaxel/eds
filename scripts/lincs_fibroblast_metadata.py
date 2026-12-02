#!/usr/bin/env python3
"""Stream LINCS 2020 signature metadata and summarize selected fibroblast cells."""
import collections
import csv
import hashlib
import json
from urllib.request import urlopen

URL = 'https://s3.amazonaws.com/macchiato.clue.io/builds/LINCS2020/siginfo_beta.txt'
CELLS = ('1HAE', 'WI38', 'HFL1', 'IMR90')
FIELDS = ('pert_itime', 'pert_idose', 'is_hiq', 'qc_pass', 'nsample', 'is_exemplar_sig')


def summarize(lines):
    stats = {cell: {'types': collections.Counter(), 'pert_ids': set(), 'doses': collections.defaultdict(set),
                    **{field: collections.Counter() for field in FIELDS}} for cell in CELLS}
    total = 0
    for row in csv.DictReader(lines, delimiter='\t'):
        total += 1
        cell = row['cell_iname']
        if cell not in stats:
            continue
        result = stats[cell]
        result['types'][row['pert_type']] += 1
        if row['pert_type'] == 'trt_cp':
            result['pert_ids'].add(row['pert_id'])
            result['doses'][row['pert_id']].add(row['pert_idose'])
            for field in FIELDS:
                result[field][row[field]] += 1
    for result in stats.values():
        result['unique_pert_ids'] = len(result.pop('pert_ids'))
        result['dose_counts_per_perturbagen'] = collections.Counter(
            len(doses) for doses in result.pop('doses').values())
    return total, stats


def main():
    digest = hashlib.sha256()
    size = 0
    with urlopen(URL, timeout=120) as response:
        def decoded_lines():
            nonlocal size
            for line in response:
                digest.update(line)
                size += len(line)
                yield line.decode('utf-8')
        total, stats = summarize(decoded_lines())
    print(json.dumps({'url': URL, 'bytes': size, 'sha256': digest.hexdigest(),
                      'signature_rows': total, 'cells': stats}, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
