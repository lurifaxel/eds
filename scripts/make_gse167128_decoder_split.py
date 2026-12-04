#!/usr/bin/env python3
"""Create a deterministic, intervention-grouped split before decoder fitting."""

import argparse
import csv
import hashlib
import random
from collections import defaultdict
from pathlib import Path

SEED = 20261204
SPLITS = ("train", "validation", "test")


def build_split(rows, seed=SEED, source_manifest_sha256=""):
    groups = defaultdict(list)
    for row in rows:
        if row["cellType"] != "GM00942" or row["condition"] == "DMSOonly-control":
            continue
        if row["read_qualified"] != "TRUE":
            continue
        groups[(row["experiment"], row["condition"])].append(row)

    eligible = {key: values for key, values in groups.items() if len(values) >= 2}
    if not eligible:
        raise ValueError("No eligible fibroblast treatment groups found")

    components = {}
    for key, values in eligible.items():
        row = values[0]
        ids = [row.get("Catalog.No.", "").strip()]
        ids.extend((row.get("Catalog.No._drug1", "").strip(), row.get("Catalog.No._drug2", "").strip()))
        ids = {x for x in ids if x}
        if not ids:
            raise ValueError(f"No compound identifiers for {key}")
        components[key] = ids

    owner = {}
    for key, ids in components.items():
        for compound in ids:
            if compound in owner and owner[compound] != key:
                raise ValueError(f"Compound {compound} crosses intervention groups")
            owner[compound] = key

    by_run = defaultdict(list)
    for key in eligible:
        by_run[key[0]].append(key)

    assignments = {}
    rng = random.Random(seed)
    for run in sorted(by_run):
        keys = sorted(by_run[run])
        rng.shuffle(keys)
        n_train = int(len(keys) * 0.70)
        n_validation = int(len(keys) * 0.15)
        for key in keys[:n_train]:
            assignments[key] = "train"
        for key in keys[n_train:n_train + n_validation]:
            assignments[key] = "validation"
        for key in keys[n_train + n_validation:]:
            assignments[key] = "test"

    output = []
    for key in sorted(eligible):
        for row in sorted(eligible[key], key=lambda x: x["sampleID_demultiplexed"]):
            output.append({
                "sample_id": row["sampleID_demultiplexed"],
                "run": key[0],
                "condition": key[1],
                "split": assignments[key],
                "compound_ids": ";".join(sorted(components[key])),
                "qualified_replicates": len(eligible[key]),
                "seed": seed,
                "source_manifest_sha256": source_manifest_sha256,
            })
    return output


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("manifest", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    source_hash = hashlib.sha256(args.manifest.read_bytes()).hexdigest()
    with args.manifest.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    split = build_split(rows, source_manifest_sha256=source_hash)
    fields = ["sample_id", "run", "condition", "split", "compound_ids", "qualified_replicates", "seed", "source_manifest_sha256"]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(split)
    print(f"source_sha256={source_hash}")
    print(f"samples={len(split)} conditions={len({(r['run'], r['condition']) for r in split})}")
    print("condition_split_counts=" + str({s: len({(r['run'],r['condition']) for r in split if r['split']==s}) for s in SPLITS}))


if __name__ == "__main__":
    main()
