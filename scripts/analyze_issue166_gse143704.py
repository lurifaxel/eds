#!/usr/bin/env python3
"""Summarize a fixed collagen V/CALCR panel in GSE143704 MuSC labels.

Targets were fixed before target-count inspection: CALCR, COL5A1, COL5A2.
PAX7, MYF5, and DLK1 define context in the source's labels and are not targets.
This analysis is descriptive. Donors, not cells, are the replication units.
"""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
import statistics
from collections import defaultdict
from pathlib import Path


TARGETS = ("CALCR", "COL5A1", "COL5A2")
STATES = (
    "PAX7+ DLK1+ MuSCs and progenitors",
    "PAX7low MYF5+ MuSCs and progenitors",
)
SOURCES = {
    "series": "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE143704",
    "raw": "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE143nnn/GSE143704/suppl/GSE143704_DeMicheli_HumanMuscleAtlas_rawdata.txt.gz",
    "metadata": "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE143nnn/GSE143704/suppl/GSE143704_DeMicheli_HumanMuscleAtlas_metadata.txt.gz",
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def read_metadata(path: Path) -> dict[str, tuple[str, str, int]]:
    """Return cell ID -> (donor, annotation, library UMIs)."""
    with gzip.open(path, "rt", newline="") as handle:
        reader = csv.reader(handle, delimiter="\t")
        header = next(reader)
        if header[0] != "" or header[1:7] != [
            "sampleID",
            "nFeature_RNA",
            "nCount_RNA",
            "percent_mito",
            "cell_annotation",
            "10x_chemistry",
        ]:
            raise ValueError("Unexpected GEO cell-metadata columns")
        metadata: dict[str, tuple[str, str, int]] = {}
        for row in reader:
            if not row or not row[0]:
                continue
            if len(row) < 6:
                raise ValueError(f"Short metadata row for cell {row[0]}")
            cell_id = row[0]
            if cell_id in metadata:
                raise ValueError(f"Duplicate metadata cell ID: {cell_id}")
            metadata[cell_id] = (row[1], row[5], int(row[3]))
    return metadata


def read_target_counts(
    path: Path, metadata: dict[str, tuple[str, str, int]]
) -> dict[str, dict[str, int]]:
    """Read only the fixed targets from the genes-by-cell gzip matrix."""
    with gzip.open(path, "rt", newline="") as handle:
        header = handle.readline().rstrip("\r\n").split("\t")
        if not header or header[0] != "":
            raise ValueError("Unexpected GEO raw-matrix header")
        cell_ids = header[1:]
        if len(cell_ids) != len(set(cell_ids)):
            raise ValueError("Duplicate cell IDs in raw matrix")
        if set(cell_ids) != set(metadata):
            raise ValueError(
                "Raw-matrix columns do not match metadata cell IDs "
                f"(raw={len(cell_ids)}, metadata={len(metadata)})"
            )

        target_counts: dict[str, dict[str, int]] = {}
        for line in handle:
            gene, separator, values = line.partition("\t")
            if gene not in TARGETS:
                continue
            if not separator:
                raise ValueError(f"Missing counts for {gene}")
            if gene in target_counts:
                raise ValueError(f"Duplicate matrix row for target {gene}")
            counts = values.rstrip("\r\n").split("\t")
            if len(counts) != len(cell_ids):
                raise ValueError(f"Wrong number of counts for {gene}")
            target_counts[gene] = dict(zip(cell_ids, map(int, counts)))

    missing = set(TARGETS) - set(target_counts)
    if missing:
        raise ValueError(f"Target genes missing from matrix: {sorted(missing)}")
    return target_counts


def summarize(metadata_path: Path, raw_path: Path, output_dir: Path) -> tuple[Path, Path]:
    metadata = read_metadata(metadata_path)
    counts = read_target_counts(raw_path, metadata)

    grouped: dict[tuple[str, str], dict[str, int]] = defaultdict(
        lambda: {"cells": 0, "umis": 0, **{gene: 0 for gene in TARGETS}, **{f"{gene}_detected": 0 for gene in TARGETS}}
    )
    for cell_id, (donor, state, total_umis) in metadata.items():
        if state not in STATES:
            continue
        row = grouped[(state, donor)]
        row["cells"] += 1
        row["umis"] += total_umis
        for gene in TARGETS:
            value = counts[gene][cell_id]
            row[gene] += value
            row[f"{gene}_detected"] += value > 0

    output_dir.mkdir(parents=True, exist_ok=True)
    per_donor_path = output_dir / "donor_state_summary.tsv"
    summary_path = output_dir / "state_summary.tsv"
    manifest_path = output_dir / "input_manifest.json"

    fieldnames = ["state", "donor", "n_cells", "total_umis"]
    for gene in TARGETS:
        fieldnames.extend([f"{gene}_counts", f"{gene}_detected_cells", f"{gene}_detection_fraction", f"{gene}_CPM"])
    with per_donor_path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        for (state, donor), row in sorted(grouped.items()):
            if row["umis"] <= 0:
                raise ValueError(f"Nonpositive total UMI denominator for {donor}, {state}")
            result = {
                "state": state,
                "donor": donor,
                "n_cells": row["cells"],
                "total_umis": row["umis"],
            }
            for gene in TARGETS:
                detected = row[f"{gene}_detected"]
                result[f"{gene}_counts"] = row[gene]
                result[f"{gene}_detected_cells"] = detected
                result[f"{gene}_detection_fraction"] = detected / row["cells"]
                result[f"{gene}_CPM"] = row[gene] / row["umis"] * 1_000_000
            writer.writerow(result)

    donor_rows: dict[str, list[dict[str, str]]] = defaultdict(list)
    with per_donor_path.open(newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            donor_rows[row["state"]].append(row)

    summary_fields = ["state", "donors_with_cells", "cells_total", "median_cells_per_donor"]
    for gene in TARGETS:
        summary_fields.extend(
            [
                f"{gene}_donors_detected",
                f"{gene}_median_donor_detection_fraction",
                f"{gene}_detection_fraction_range",
                f"{gene}_median_donor_CPM",
                f"{gene}_donor_CPM_range",
            ]
        )
    with summary_path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=summary_fields, delimiter="\t")
        writer.writeheader()
        for state in STATES:
            rows = donor_rows.get(state, [])
            if not rows:
                continue
            result: dict[str, object] = {
                "state": state,
                "donors_with_cells": len(rows),
                "cells_total": sum(int(row["n_cells"]) for row in rows),
                "median_cells_per_donor": statistics.median(int(row["n_cells"]) for row in rows),
            }
            for gene in TARGETS:
                fractions = [float(row[f"{gene}_detection_fraction"]) for row in rows]
                cpms = [float(row[f"{gene}_CPM"]) for row in rows]
                detected_donors = sum(int(row[f"{gene}_detected_cells"]) > 0 for row in rows)
                result[f"{gene}_donors_detected"] = detected_donors
                result[f"{gene}_median_donor_detection_fraction"] = statistics.median(fractions)
                result[f"{gene}_detection_fraction_range"] = f"{min(fractions):.6g}-{max(fractions):.6g}"
                result[f"{gene}_median_donor_CPM"] = statistics.median(cpms)
                result[f"{gene}_donor_CPM_range"] = f"{min(cpms):.6g}-{max(cpms):.6g}"
            writer.writerow(result)

    manifest = {
        "accession": "GSE143704",
        "accessed": "2026-12-11",
        "sources": SOURCES,
        "files": {
            "metadata": {"path": metadata_path.name, "bytes": metadata_path.stat().st_size, "sha256": sha256(metadata_path)},
            "raw_counts": {"path": raw_path.name, "bytes": raw_path.stat().st_size, "sha256": sha256(raw_path)},
        },
        "target_genes_prespecified": list(TARGETS),
        "state_labels_from_source_metadata": list(STATES),
        "method": "Per-donor/state raw count sums divided by summed source nCount_RNA; donor-level summaries are descriptive; no p-values.",
        "cell_count": len(metadata),
        "raw_matrix_cell_columns": len(metadata),
        "analysis_unit": "donor",
        "outputs": [per_donor_path.name, summary_path.name],
        "note": "Outputs are local-only and must remain under ignored data/.",
    }
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
    return per_donor_path, summary_path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("metadata", type=Path)
    parser.add_argument("raw_counts", type=Path)
    parser.add_argument("output_dir", type=Path)
    args = parser.parse_args()
    per_donor, summary = summarize(args.metadata, args.raw_counts, args.output_dir)
    print(f"Wrote local-only donor summary: {per_donor}")
    print(f"Wrote local-only state summary: {summary}")


if __name__ == "__main__":
    main()
