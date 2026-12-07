#!/usr/bin/env python3
"""Summarize fixed-panel dermal compartment data for issue #148.

Reads only the locally cached GEO processed files under the ignored data path.
It does not analyze GSE104318 expression values because GEO metadata conflict
on donor count and replicate units; it records a reproducible stop condition.
"""

from __future__ import annotations

import csv
import gzip
import hashlib
import math
import statistics
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "issue-148-dermal-subtype"
OUTPUT = ROOT / "research" / "outputs" / "issue-148"
PRIVATE_OUTPUT = DATA / "derived"

PANEL = ("COL5A1", "COL5A2", "COL1A1", "COL1A2", "COL3A1", "COL11A1", "COL11A2")
ENTREZ = {
    "COL1A1": "1277",
    "COL1A2": "1278",
    "COL3A1": "1281",
    "COL5A1": "1289",
    "COL5A2": "1290",
    "COL11A1": "1301",
    "COL11A2": "1302",
}
EXPECTED_GSE109822 = {
    "GSM2970492": ("1", "papillary"),
    "GSM2970493": ("1", "reticular"),
    "GSM2970494": ("2", "papillary"),
    "GSM2970495": ("2", "reticular"),
    "GSM2970496": ("3", "papillary"),
    "GSM2970497": ("3", "reticular"),
}


def open_text(path: Path):
    return gzip.open(path, "rt", encoding="utf-8", newline="")


def parse_soft_samples(path: Path) -> list[dict[str, str]]:
    samples: list[dict[str, str]] = []
    current: dict[str, str] | None = None
    with open_text(path) as handle:
        for line in handle:
            line = line.rstrip("\n")
            if line.startswith("^SAMPLE = "):
                if current is not None:
                    samples.append(current)
                current = {"accession": line.split(" = ", 1)[1]}
            elif current is not None and line.startswith("!Sample_"):
                key, _, value = line.partition(" = ")
                key = key.removeprefix("!Sample_")
                value = value.strip('"')
                if key == "characteristics_ch1":
                    current[key] = "; ".join(filter(None, (current.get(key, ""), value)))
                else:
                    current.setdefault(key, value)
        if current is not None:
            samples.append(current)
    return samples


def parse_matrix(path: Path) -> tuple[list[str], dict[str, list[str]]]:
    with open_text(path) as handle:
        rows = csv.reader(handle, delimiter="\t")
        header = None
        values: dict[str, list[str]] = {}
        for row in rows:
            if row and row[0].strip('"') == "ID_REF":
                header = [item.strip('"') for item in row]
                break
        if header is None:
            raise ValueError(f"No ID_REF matrix header in {path}")
        for row in rows:
            if not row or row[0].startswith("!series_matrix_table_end"):
                break
            feature = row[0].strip('"')
            values[feature] = [item.strip('"') for item in row[1:]]
    return header[1:], values


def parse_platform(path: Path) -> dict[str, str]:
    mapping: dict[str, str] = {}
    with open_text(path) as handle:
        in_table = False
        for line in handle:
            line = line.rstrip("\n")
            if line == "ID\tSPOT_ID":
                in_table = True
                continue
            if in_table and line.startswith("^"):
                break
            if in_table:
                fields = line.split("\t")
                if len(fields) >= 2:
                    mapping[fields[0]] = fields[1]
    return mapping


def parse_gse109822(samples: list[dict[str, str]]) -> list[dict[str, str]]:
    relevant = {sample["accession"]: sample for sample in samples if sample["accession"] in EXPECTED_GSE109822}
    if set(relevant) != set(EXPECTED_GSE109822):
        raise ValueError("GSE109822 spatial donor sample set changed")
    output = []
    for accession, (donor, compartment) in EXPECTED_GSE109822.items():
        sample = relevant[accession]
        title = sample.get("title", "")
        characteristics = sample.get("characteristics_ch1", "")
        if f"Donor {donor}" not in title or compartment not in title.lower():
            raise ValueError(f"Unexpected spatial sample title: {accession}: {title}")
        if f"{compartment} dermis" not in characteristics.lower() or f"donor: {donor}" not in characteristics.lower():
            raise ValueError(f"Unexpected spatial tissue/donor metadata: {accession}: {characteristics}")
        output.append({"accession": accession, "donor": donor, "compartment": compartment,
                       "title": title, "characteristics": characteristics,
                       "platform": sample.get("platform_id", "")})
    return output


def parse_gse104318_metadata(samples: list[dict[str, str]]) -> tuple[list[dict[str, str]], list[str]]:
    output = []
    for sample in samples:
        title = sample.get("title", "")
        parts = title.split("_")
        if len(parts) != 3 or not parts[0].startswith("Patient ") or not parts[2].startswith("rep"):
            raise ValueError(f"Unexpected GSE104318 sample title: {title}")
        donor = parts[0].removeprefix("Patient ")
        condition = parts[1]
        replicate = parts[2].removeprefix("rep")
        if condition not in {"single cells", "clusters", "reticular"}:
            raise ValueError(f"Unexpected GSE104318 condition: {title}")
        output.append({"accession": sample["accession"], "donor_label": donor,
                       "condition": condition, "replicate_label": replicate,
                       "title": title, "source": sample.get("source_name_ch1", ""),
                       "growth_protocol": sample.get("growth_protocol_ch1", "")})

    missing = []
    expected = {(str(donor), condition, str(rep))
                for donor in (1, 2, 3)
                for condition in ("single cells", "clusters", "reticular")
                for rep in (1, 2)}
    observed = {(row["donor_label"], row["condition"], row["replicate_label"]) for row in output}
    if len(output) != 17 or len(observed) != len(output):
        raise ValueError("GSE104318 sample count or title uniqueness changed")
    missing = ["Patient 3_single cells_rep1"] if expected - observed == {("3", "single cells", "1")} else []
    if expected - observed != {("3", "single cells", "1")}:
        raise ValueError(f"Unexpected missing GSE104318 sample labels: {sorted(expected - observed)}")
    if not any(row["accession"] == "GSM2795172" and row["condition"] == "clusters" for row in output):
        raise ValueError("GSM2795172 no longer maps to Patient 3 cluster replicate 1")
    if not all("six different donors" in row["growth_protocol"] for row in output):
        raise ValueError("Expected conflicting six-donor growth-protocol text not found")
    return output, missing


def write_tsv(path: Path, fieldnames: list[str], rows: list[dict[str, object]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def analyze_spatial(path: Path) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    with open_text(path) as handle:
        rows = csv.reader(handle)
        header = [value.strip() for value in next(rows)]
        expected_columns = [f"papillary {i}" if compartment == "papillary" else f"reticular {i}"
                            for i in (1, 2, 3) for compartment in ("papillary", "reticular")]
        if header[0] != "gene" or header[1:] != expected_columns:
            raise ValueError(f"Unexpected GSE109822 processed-table columns: {header}")
        values: dict[str, list[float]] = {}
        for row in rows:
            gene = row[0].strip()
            if gene in PANEL:
                if gene in values:
                    raise ValueError(f"Duplicated gene symbol in spatial table: {gene}")
                values[gene] = [float(value) for value in row[1:]]

    if not {"COL5A1", "COL5A2"}.issubset(values):
        raise ValueError("COL5A1/COL5A2 absent from GSE109822 spatial processed table")

    observations: list[dict[str, object]] = []
    summaries: list[dict[str, object]] = []
    for gene in PANEL:
        if gene not in values:
            continue
        ratios = []
        for donor in (1, 2, 3):
            papillary = values[gene][2 * (donor - 1)]
            reticular = values[gene][2 * (donor - 1) + 1]
            ratio = papillary / reticular if reticular > 0 else math.nan
            log2_ratio = math.log2(ratio) if math.isfinite(ratio) and ratio > 0 else math.nan
            ratios.append(ratio)
            observations.append({"dataset": "GSE109822", "gene": gene, "donor": donor,
                                 "papillary_reported_value": papillary,
                                 "reticular_reported_value": reticular,
                                 "papillary_to_reticular_ratio_of_reported_values": ratio,
                                 "log2_ratio_of_reported_values": log2_ratio})
        finite = [value for value in ratios if math.isfinite(value) and value > 0]
        zero_pairs = sum(values[gene][2 * (donor - 1)] == 0
                         or values[gene][2 * (donor - 1) + 1] == 0 for donor in (1, 2, 3))
        summaries.append({"dataset": "GSE109822", "gene": gene, "positive_pairs": len(finite),
                          "pairs_with_zero_reported_value": zero_pairs,
                          "median_ratio_of_positive_reported_values": statistics.median(finite) if finite else math.nan,
                          "minimum_positive_pair_ratio": min(finite) if finite else math.nan,
                          "maximum_positive_pair_ratio": max(finite) if finite else math.nan,
                          "papillary_higher_positive_pairs": sum(value > 1 for value in finite)})
    return observations, summaries


def single_cell_metadata() -> list[dict[str, object]]:
    rows = []
    for filename, sort_group in (("GSE109822_CD90.csv.gz", "CD90+"),
                                 ("GSE109822_CD3145.csv.gz", "CD31-CD45-") ):
        with open_text(DATA / filename) as handle:
            reader = csv.reader(handle)
            header = next(reader)
            genes = {row[0].strip() for row in reader if row}
        cell_count = len(header) - 2
        if cell_count != 92 or not {"COL5A1", "COL5A2"}.issubset(genes):
            raise ValueError(f"Unexpected single-cell matrix structure: {filename}")
        rows.append({"dataset": "GSE109822", "file": filename, "donor_count": 1,
                     "reported_donor": "female, age 64, abdominal skin",
                     "sorted_population": sort_group, "cells": cell_count,
                     "COL5A1_direct_feature": True, "COL5A2_direct_feature": True,
                     "use": "metadata and feasibility only; no donor-level inference"})
    return rows


def input_manifest() -> list[dict[str, object]]:
    rows = []
    for path in sorted(DATA.iterdir()):
        if path.is_file():
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            rows.append({"file": path.name, "bytes": path.stat().st_size, "sha256": digest})
    return rows


def main() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    gse109_samples = parse_soft_samples(DATA / "GSE109822_family.soft.gz")
    gse104_samples = parse_soft_samples(DATA / "GSE104318_family.soft.gz")
    spatial_map = parse_gse109822(gse109_samples)
    array_map, missing = parse_gse104318_metadata(gse104_samples)
    matrix_samples, matrix = parse_matrix(DATA / "GSE104318_series_matrix.txt.gz")
    if len(matrix_samples) != 17 or set(matrix_samples) != {row["accession"] for row in array_map}:
        raise ValueError("GSE104318 matrix columns do not match the 17 GEO sample records")
    platform = parse_platform(DATA / "GPL24052_family.soft.gz")
    feature_rows = []
    for gene, entrez in ENTREZ.items():
        features = [feature for feature, mapped_id in platform.items() if mapped_id == entrez]
        matrix_features = [feature for feature in features if feature in matrix]
        feature_rows.append({"dataset": "GSE104318", "gene": gene, "entrez_gene_id": entrez,
                             "platform_features": len(features), "features_in_processed_matrix": len(matrix_features),
                             "features": ";".join(matrix_features)})
    if any(not row["features_in_processed_matrix"] for row in feature_rows if row["gene"] in ("COL5A1", "COL5A2")):
        raise ValueError("GSE104318 custom CDF lacks direct COL5A1/COL5A2 features")

    observations, summaries = analyze_spatial(DATA / "GSE109822_dermis.csv.gz")
    cells = single_cell_metadata()
    PRIVATE_OUTPUT.mkdir(parents=True, exist_ok=True)
    write_tsv(OUTPUT / "GSE109822-sample-map.tsv",
              ["accession", "donor", "compartment", "title", "characteristics", "platform"], spatial_map)
    write_tsv(OUTPUT / "GSE104318-sample-map.tsv",
              ["accession", "donor_label", "condition", "replicate_label", "title", "source", "growth_protocol"], array_map)
    write_tsv(OUTPUT / "GSE104318-target-feature-map.tsv",
              ["dataset", "gene", "entrez_gene_id", "platform_features", "features_in_processed_matrix", "features"], feature_rows)
    write_tsv(PRIVATE_OUTPUT / "GSE109822-donor-values.tsv",
              ["dataset", "gene", "donor", "papillary_reported_value", "reticular_reported_value",
               "papillary_to_reticular_ratio_of_reported_values", "log2_ratio_of_reported_values"], observations)
    write_tsv(OUTPUT / "GSE109822-gene-summary.tsv",
              ["dataset", "gene", "positive_pairs", "pairs_with_zero_reported_value",
               "median_ratio_of_positive_reported_values", "papillary_higher_positive_pairs"],
              [{key: value for key, value in row.items()
                if key not in {"minimum_positive_pair_ratio", "maximum_positive_pair_ratio"}}
               for row in summaries])
    write_tsv(OUTPUT / "GSE109822-single-cell-metadata.tsv",
              ["dataset", "file", "donor_count", "reported_donor", "sorted_population", "cells",
               "COL5A1_direct_feature", "COL5A2_direct_feature", "use"], cells)
    write_tsv(OUTPUT / "input-manifest.tsv", ["file", "bytes", "sha256"], input_manifest())
    (OUTPUT / "GSE104318-stop.txt").write_text(
        "STOP: No GSE104318 target-expression contrast was calculated. GEO's series design says three patients and duplicated samples, while every sample's growth-protocol field refers to six donors. The expected Patient 3 single-cells replicate 1 is absent; GSM2795172 is Patient 3 clusters replicate 1. Donor and replicate provenance cannot be reconciled from the deposit. Direct platform target features are catalogued separately.\n",
        encoding="utf-8")
    print(f"GSE109822: {len(spatial_map)} matched spatial samples; {len(observations)} fixed-panel donor observations")
    print(f"GSE104318: {len(array_map)} sample records; missing={missing}; direct COL5A1/COL5A2 features verified; expression contrast stopped")
    print(f"Outputs: {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
