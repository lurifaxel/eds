#!/usr/bin/env python3
"""Summarize mouse Col5a1/Col5a2 CPM in the GSE264169 day-14 wound arms."""

import argparse
import csv
import gzip
import hashlib
import json
import statistics
from pathlib import Path

COUNT_SHA256 = "e9ef856d2c282011834f04e94e7b35b62d77b7f1d25279e7b59e184dae10cd5c"
SAMPLE_SOFT_SHA256 = "053ab3dab0615f9ec4d515027c5c1e4b320135e4c531ee791ba0e8408fd8b4b6"
GROUPS = {
    "WT vehicle": {
        "3953-WT1", "3959-WT2", "4193-WT3", "4194-WT1",
    },
    "Col5a1 CKO vehicle": {
        "3617plusCKO", "4192plusCKO", "4223plusCKO", "4222plusCKO",
    },
    "Col5a1 CKO cilengitide": {
        "3960plusCKO_cil", "4220plusCKO_cil", "4221plusCKO_cil",
        "9257plusCKO_cil",
    },
}
TARGETS = ("Col5a1", "Col5a2")


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def parse_geo_samples(path):
    samples = {}
    text = path.read_text(encoding="utf-8")
    for block in text.split("^SAMPLE = ")[1:]:
        lines = block.splitlines()
        gsm = lines[0].strip()
        fields = {}
        for line in lines:
            if line.startswith("!Sample_title = "):
                fields["title"] = line.split(" = ", 1)[1]
            elif line.startswith("!Sample_characteristics_ch1 = "):
                key, value = line.split(" = ", 1)[1].split(": ", 1)
                fields[key.lower()] = value
        if "title" in fields:
            fields["gsm"] = gsm
            if fields["title"] in samples:
                raise ValueError(f"duplicate GEO sample title: {fields['title']}")
            samples[fields["title"]] = fields
    return samples


def load_counts(path):
    with gzip.open(path, "rt", encoding="utf-8", newline="") as stream:
        rows = csv.reader(stream, delimiter="\t")
        header = next(rows)
        genes = {}
        libraries = [0] * (len(header) - 1)
        for row in rows:
            if not row or not row[0]:
                continue
            gene = row[0]
            if gene in genes:
                raise ValueError(f"duplicate gene symbol: {gene}")
            values = [int(value) for value in row[1:]]
            if len(values) != len(libraries):
                raise ValueError(f"inconsistent count width for {gene}")
            if any(value < 0 for value in values):
                raise ValueError(f"negative count for {gene}")
            genes[gene] = values
            libraries = [total + value for total, value in zip(libraries, values)]
    return header[1:], genes, libraries


def summarize(counts_path, samples_path):
    observed_hash = sha256(counts_path)
    if observed_hash != COUNT_SHA256:
        raise ValueError(f"unexpected count-file checksum: {observed_hash}")
    observed_sample_hash = sha256(samples_path)
    if observed_sample_hash != SAMPLE_SOFT_SHA256:
        raise ValueError(f"unexpected GEO sample-file checksum: {observed_sample_hash}")

    columns, genes, libraries = load_counts(counts_path)
    samples = parse_geo_samples(samples_path)
    if len(columns) != 12 or len(set(columns)) != 12:
        raise ValueError("expected 12 unique count columns")
    if set(columns) != set().union(*GROUPS.values()):
        raise ValueError("count-column set differs from prespecified arms")
    if any(column not in samples for column in columns):
        raise ValueError("count column lacks an exact GEO sample-title match")
    mapped_samples = [samples[column] for column in columns]
    if len({sample["gsm"] for sample in mapped_samples}) != len(columns):
        raise ValueError("count columns do not map one-to-one to GEO samples")
    for group, group_columns in GROUPS.items():
        for column in group_columns:
            metadata = samples[column]
            genotype = metadata.get("genotype", "").lower()
            treatment = metadata.get("treatment", "").lower()
            if group == "WT vehicle":
                valid = genotype == "wt" and "vehicle" in treatment
            elif group == "Col5a1 CKO vehicle":
                valid = "col5a1 cko" in genotype and "vehicle" in treatment
            else:
                valid = "col5a1 cko" in genotype and "cilengit" in treatment
            if not valid:
                raise ValueError(f"metadata conflicts with {group}: {column}")
    if len(genes) != 22831:
        raise ValueError(f"unexpected gene-row count: {len(genes)}")
    if any(target not in genes for target in TARGETS):
        raise ValueError("a prespecified target gene is missing")
    if any(total <= 0 for total in libraries):
        raise ValueError("nonpositive library total")

    group_values = {target: {} for target in TARGETS}
    for group, group_columns in GROUPS.items():
        for target in TARGETS:
            values = [
                genes[target][columns.index(column)] / libraries[columns.index(column)] * 1_000_000
                for column in sorted(group_columns)
            ]
            group_values[target][group] = values

    summaries = {}
    for target in TARGETS:
        summaries[target] = {}
        for group, values in group_values[target].items():
            summaries[target][group] = {
                "n": len(values),
                "mean_cpm": statistics.mean(values),
                "median_cpm": statistics.median(values),
                "min_cpm": min(values),
                "max_cpm": max(values),
            }
        vehicle_mean = summaries[target]["Col5a1 CKO vehicle"]["mean_cpm"]
        cil_mean = summaries[target]["Col5a1 CKO cilengitide"]["mean_cpm"]
        summaries[target]["cil_vs_vehicle_mean_cpm_ratio"] = cil_mean / vehicle_mean

    return {
        "accession": "GSE264169",
        "organism": "Mus musculus",
        "tissue": "bulk wounded skin",
        "genotype": "Col1a2-lineage conditional Col5a1 knockout for CKO groups",
        "timepoint": "day 14, assigned from the primary paper and study design",
        "count_file_sha256": observed_hash,
        "geo_sample_soft_sha256": observed_sample_hash,
        "count_columns": len(columns),
        "gene_rows": len(genes),
        "normalization": "CPM using the sum of the 22,831 supplied gene rows per sample",
        "sample_mapping": [
            {
                "count_column": column,
                "gsm": samples[column]["gsm"],
                "group": next(group for group, members in GROUPS.items() if column in members),
                "geo_characteristics": {
                    key: value for key, value in samples[column].items()
                    if key not in {"title", "gsm"}
                },
            }
            for column in columns
        ],
        "groups": summaries,
        "interpretation": "Descriptive only; no inferential test or causal treatment estimate.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--counts",
        type=Path,
        default=Path("data/geo/GSE264169-mapping/GSE264169_cil_rnaseq2.txt.gz"),
    )
    parser.add_argument(
        "--samples-soft",
        type=Path,
        default=Path("data/geo/GSE264169-mapping/GSE264169_gsm.soft"),
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("research/gse264169-cilengitide-target-cpm.json"),
    )
    args = parser.parse_args()
    result = summarize(args.counts, args.samples_soft)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote descriptive target summary to {args.output}")


if __name__ == "__main__":
    main()
