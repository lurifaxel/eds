#!/usr/bin/env python3
"""Summarize fixed genes in GEO GSE241132 day-0/day-7 fibroblasts."""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
import math
import subprocess
import zipfile
from collections import Counter, defaultdict
from pathlib import Path
from typing import Iterable


PANEL = (
    "COL5A1", "COL5A2", "COL1A1", "COL3A1", "FN1", "POSTN", "DCN", "LUM", "PDGFRA"
)
SAMPLES = (
    ("GSM7717079", "Donor5", "PWH26D0", "Skin"),
    ("GSM7717080", "Donor5", "PWH26D1", "Wound1"),
    ("GSM7717081", "Donor5", "PWH26D7", "Wound7"),
    ("GSM7717082", "Donor5", "PWH26D30", "Wound30"),
    ("GSM7717083", "Donor4", "PWH27D0", "Skin"),
    ("GSM7717084", "Donor4", "PWH27D1", "Wound1"),
    ("GSM7717085", "Donor4", "PWH27D7", "Wound7"),
    ("GSM7717086", "Donor4", "PWH27D30", "Wound30"),
    ("GSM7717087", "Donor3", "PWH28D0", "Skin"),
    ("GSM7717088", "Donor3", "PWH28D1", "Wound1"),
    ("GSM7717089", "Donor3", "PWH28D7", "Wound7"),
    ("GSM7717090", "Donor3", "PWH28D30", "Wound30"),
)
EXPECTED_SIZES = {
    "GSM7717079_PWH26D0.zip": 51_157_062,
    "GSM7717080_PWH26D1.zip": 64_868_661,
    "GSM7717081_PWH26D7.zip": 66_276_766,
    "GSM7717082_PWH26D30.zip": 41_861_347,
    "GSM7717083_PWH27D0.zip": 42_377_414,
    "GSM7717084_PWH27D1.zip": 83_361_013,
    "GSM7717085_PWH27D7.zip": 92_028_725,
    "GSM7717086_PWH27D30.zip": 75_711_938,
    "GSM7717087_PWH28D0.zip": 49_292_125,
    "GSM7717088_PWH28D1.zip": 68_331_389,
    "GSM7717089_PWH28D7.zip": 75_283_055,
    "GSM7717090_PWH28D30.zip": 65_341_983,
}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_output_path(output_dir: Path, repo_root: Path) -> None:
    output_dir = output_dir.resolve()
    repo_root = repo_root.resolve()
    try:
        relative = output_dir.relative_to(repo_root)
    except ValueError:
        return
    result = subprocess.run(
        ["git", "check-ignore", "-q", str(relative)],
        cwd=repo_root,
        check=False,
    )
    if result.returncode != 0:
        raise ValueError("sample-level outputs inside the repository must use an ignored path")


def read_metadata(path: Path) -> dict[str, dict[str, str]]:
    with gzip.open(path, "rt", newline="") as handle:
        rows = csv.DictReader(handle, delimiter="\t")
        required = {"barcode", "orig.ident", "Condition", "Doublet", "newMainCellTypes"}
        if not required.issubset(rows.fieldnames or []):
            raise ValueError(f"metadata missing columns: {sorted(required - set(rows.fieldnames or []))}")
        result: dict[str, dict[str, str]] = {}
        for row in rows:
            barcode = row["barcode"]
            if barcode in result:
                raise ValueError(f"duplicate metadata barcode: {barcode}")
            result[barcode] = row
    return result


def _members(archive: zipfile.ZipFile, library: str) -> tuple[str, str, str]:
    expected = {
        "matrix": f"{library}/{library}_matrix.mtx.gz",
        "features": f"{library}/{library}_features.tsv.gz",
        "barcodes": f"{library}/{library}_barcodes.tsv.gz",
    }
    names = set(archive.namelist())
    missing = [key for key, name in expected.items() if name not in names]
    if missing:
        raise ValueError(f"{library}: missing matrix members {missing}")
    return expected["matrix"], expected["features"], expected["barcodes"]


def summarize_sample(
    path: Path,
    gsm: str,
    donor: str,
    library: str,
    condition: str,
    metadata: dict[str, dict[str, str]],
) -> tuple[dict[str, object], list[dict[str, object]]]:
    if path.name not in EXPECTED_SIZES or path.stat().st_size != EXPECTED_SIZES[path.name]:
        raise ValueError(f"{path.name}: size does not match official GEO filelist")
    with zipfile.ZipFile(path) as archive:
        bad_member = archive.testzip()
        if bad_member:
            raise ValueError(f"{path.name}: ZIP CRC failed for {bad_member}")
        matrix_name, features_name, barcodes_name = _members(archive, library)
        with archive.open(features_name) as raw, gzip.GzipFile(fileobj=raw) as stream:
            feature_rows = [line.decode("utf-8").rstrip("\r\n").split("\t") for line in stream]
        if not feature_rows or any(len(row) < 2 for row in feature_rows):
            raise ValueError(f"{library}: malformed feature table")
        feature_hits: dict[str, list[int]] = defaultdict(list)
        for index, row in enumerate(feature_rows, start=1):
            if row[1] in PANEL:
                feature_hits[row[1]].append(index)
        if set(feature_hits) != set(PANEL):
            raise ValueError(f"{library}: missing panel genes {sorted(set(PANEL) - set(feature_hits))}")
        if any(len(feature_hits[gene]) != 1 for gene in PANEL):
            raise ValueError(f"{library}: panel feature symbol is not unique")
        target_rows = {indices[0]: gene for gene, indices in feature_hits.items()}

        with archive.open(barcodes_name) as raw, gzip.GzipFile(fileobj=raw) as stream:
            barcodes = [line.decode("utf-8").strip() for line in stream]
        if len(set(barcodes)) != len(barcodes):
            raise ValueError(f"{library}: duplicate matrix barcode")
        sample_rows: list[dict[str, str]] = []
        singlet_columns = set()
        fibroblast_columns = set()
        annotated_columns = set()
        for index, barcode in enumerate(barcodes):
            full_barcode = f"{library}_{barcode}"
            row = metadata.get(full_barcode)
            if row is None:
                # GEO counts are CellRanger-filtered barcodes; published cell metadata
                # covers the smaller QC-retained analysis set described in the paper.
                continue
            if row["orig.ident"] != library or row["Condition"] != condition:
                raise ValueError(f"{library}: annotation identity mismatch for {full_barcode}")
            sample_rows.append(row)
            annotated_columns.add(index + 1)
            if row["Doublet"] == "Singlet":
                singlet_columns.add(index + 1)
                if row["newMainCellTypes"] == "Fibroblast":
                    fibroblast_columns.add(index + 1)
        expected_annotated = sum(row["orig.ident"] == library for row in metadata.values())
        if len(annotated_columns) != expected_annotated:
            raise ValueError(f"{library}: incomplete annotation-to-matrix join")
        if not fibroblast_columns:
            raise ValueError(f"{library}: no source-labeled singlet fibroblasts")

        sums = Counter()
        library_size = 0
        matrix_cells = None
        matrix_features = None
        declared_entries = None
        with archive.open(matrix_name) as raw, gzip.GzipFile(fileobj=raw) as stream:
            header = stream.readline().decode("ascii").strip()
            if header != "%%MatrixMarket matrix coordinate integer general":
                raise ValueError(f"{library}: unexpected MatrixMarket header {header!r}")
            line = stream.readline()
            while line.startswith(b"%"):
                line = stream.readline()
            matrix_features, matrix_cells, declared_entries = map(int, line.split())
            if matrix_features != len(feature_rows) or matrix_cells != len(barcodes):
                raise ValueError(f"{library}: matrix dimensions disagree with feature/barcode tables")
            observed_entries = 0
            for raw_line in stream:
                row_idx, col_idx, value = map(int, raw_line.split())
                observed_entries += 1
                if col_idx in fibroblast_columns:
                    library_size += value
                    gene = target_rows.get(row_idx)
                    if gene is not None:
                        sums[gene] += value
            if observed_entries != declared_entries:
                raise ValueError(f"{library}: matrix entry count mismatch")
        per_gene = []
        for gene in PANEL:
            count = sums[gene]
            per_gene.append({
                "gsm": gsm,
                "donor": donor,
                "library": library,
                "condition": condition,
                "gene": gene,
                "count": count,
                "fibroblast_umi_denominator": library_size,
                "fibroblast_cells": len(fibroblast_columns),
                "cpm": count / library_size * 1_000_000 if library_size else 0.0,
                "count_pseudocount_cpm": (count + 0.5) / library_size * 1_000_000 if library_size else 0.0,
            })
        summary = {
            "gsm": gsm,
            "donor": donor,
            "library": library,
            "condition": condition,
            "total_matrix_cells": len(barcodes),
            "annotated_qc_retained_cells": len(annotated_columns),
            "unannotated_filtered_barcodes_excluded": len(barcodes) - len(annotated_columns),
            "all_singlet_cells": len(singlet_columns),
            "fibroblast_singlet_cells": len(fibroblast_columns),
            "fibroblast_fraction_of_singlets": len(fibroblast_columns) / len(singlet_columns),
            "fibroblast_umi_denominator": library_size,
        }
    return summary, per_gene


def aggregate(per_gene: Iterable[dict[str, object]]) -> list[dict[str, object]]:
    return aggregate_condition(per_gene, "Wound7")


def aggregate_condition(per_gene: Iterable[dict[str, object]], condition: str) -> list[dict[str, object]]:
    rows = list(per_gene)
    by_key = {(str(row["donor"]), str(row["condition"]), str(row["gene"])): row for row in rows}
    outputs = []
    for gene in PANEL:
        ratios = []
        for donor in ("Donor3", "Donor4", "Donor5"):
            base = float(by_key[(donor, "Skin", gene)]["count_pseudocount_cpm"])
            wound = float(by_key[(donor, condition, gene)]["count_pseudocount_cpm"])
            ratios.append((donor, wound / base))
        values = [ratio for _, ratio in ratios]
        outputs.append({
            "gene": gene,
            "contrast": f"{condition}_versus_Skin",
            "paired_donor_count": len(values),
            "geometric_mean_ratio": math.exp(sum(math.log(x) for x in values) / len(values)),
            "minimum_donor_ratio": min(values),
            "maximum_donor_ratio": max(values),
            "donors_increased": sum(x > 1 for x in values),
            "donors_decreased": sum(x < 1 for x in values),
            "donors_equal": sum(x == 1 for x in values),
        })
    return outputs


def run(metadata_path: Path, count_dir: Path, output_dir: Path) -> dict[str, object]:
    repo_root = Path(__file__).resolve().parents[1]
    validate_output_path(output_dir, repo_root)
    metadata = read_metadata(metadata_path)
    sample_summaries = []
    gene_rows = []
    for gsm, donor, library, condition in SAMPLES:
        path = count_dir / f"{gsm}_{library}.zip"
        sample, genes = summarize_sample(path, gsm, donor, library, condition, metadata)
        sample_summaries.append(sample)
        gene_rows.extend(genes)
    aggregate_rows = aggregate(gene_rows)
    secondary_rows = aggregate_condition(gene_rows, "Wound1") + aggregate_condition(gene_rows, "Wound30")
    output_dir.mkdir(parents=True, exist_ok=True)
    with (output_dir / "sample_gene_summaries.tsv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=gene_rows[0].keys(), delimiter="\t")
        writer.writeheader()
        writer.writerows(gene_rows)
    with (output_dir / "sample_cell_summaries.tsv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=sample_summaries[0].keys(), delimiter="\t")
        writer.writeheader()
        writer.writerows(sample_summaries)
    with (output_dir / "aggregate_summary.tsv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=aggregate_rows[0].keys(), delimiter="\t")
        writer.writeheader()
        writer.writerows(aggregate_rows)
    with (output_dir / "secondary_summary.tsv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=secondary_rows[0].keys(), delimiter="\t")
        writer.writeheader()
        writer.writerows(secondary_rows)
    return {"samples": sample_summaries, "primary_aggregate": aggregate_rows, "secondary_aggregates": secondary_rows}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--metadata", type=Path, required=True)
    parser.add_argument("--counts", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = run(args.metadata, args.counts, args.output)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
