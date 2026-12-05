#!/usr/bin/env python3
"""Select COL5A1/COL5A2 records from the public PXD026645 search archive."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import platform
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path


EXPECTED_SIZE = 2_223_391_428
EXPECTED_SHA1 = "df2bc2ec2392b1912c520543ffe73061c95b155b"
TABLES = {
    "protein_groups": "txt/proteinGroups.txt",
    "peptides": "txt/peptides.txt",
    "evidence": "txt/evidence.txt",
    "matrisome_ibaq": "txt/LFQ_IBAQ_Intensity_Matrisomes_Ilona_20180920_SA.txt",
}
TARGETS = {"COL5A1", "COL5A2"}
csv.field_size_limit(sys.maxsize)


def sha1_file(path: Path) -> str:
    digest = hashlib.sha1()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def gene_tokens(value: str | None) -> set[str]:
    return {token.strip() for token in (value or "").split(";") if token.strip()}


def target_rows(archive: zipfile.ZipFile, member_name: str) -> list[dict[str, str]]:
    rows = []
    with archive.open(member_name) as binary:
        reader = csv.DictReader(io.TextIOWrapper(binary, encoding="utf-8-sig", newline=""), delimiter="\t")
        if not reader.fieldnames or "Gene names" not in reader.fieldnames:
            raise SystemExit(f"Expected a Gene names column in {member_name}")
        for row in reader:
            genes = gene_tokens(row.get("Gene names"))
            if genes & TARGETS:
                rows.append(row)
    return rows


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--file-inventory", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    if args.archive.stat().st_size != EXPECTED_SIZE:
        raise SystemExit(f"Archive size mismatch: {args.archive.stat().st_size}")
    archive_sha1 = sha1_file(args.archive)
    if archive_sha1 != EXPECTED_SHA1:
        raise SystemExit(f"Archive SHA-1 mismatch: {archive_sha1}")

    inventory = json.loads(args.file_inventory.read_text())
    if inventory.get("accession") != "PXD026645":
        raise SystemExit("Unexpected PRIDE inventory accession")
    raw_files = {
        item["fileName"]
        for item in inventory["files"]
        if item.get("category", "").lower().find("raw") >= 0
        or item.get("fileName", "").lower().endswith(".raw")
    }

    with zipfile.ZipFile(args.archive) as archive:
        bad_member = archive.testzip()
        if bad_member:
            raise SystemExit(f"ZIP CRC verification failed for {bad_member}")
        members = [
            {"name": item.filename, "uncompressed_bytes": item.file_size, "compressed_bytes": item.compress_size}
            for item in archive.infolist()
        ]
        selected = {key: target_rows(archive, name) for key, name in TABLES.items()}
        with archive.open("txt/parameters.txt") as binary:
            parameter_text = io.TextIOWrapper(binary, encoding="utf-8-sig").read()
        with archive.open("txt/summary.txt") as binary:
            summary_reader = csv.DictReader(
                io.TextIOWrapper(binary, encoding="utf-8-sig", newline=""), delimiter="\t"
            )
            summary = [
                {"raw_file": row.get("Raw file", ""), "experiment": row.get("Experiment", "")}
                for row in summary_reader
                if row.get("Experiment")
            ]

    summary_raw_files = {row["raw_file"] for row in summary}
    listed_raw_stems = {Path(name).stem.lower() for name in raw_files}
    summary_unlisted = sorted(name for name in summary_raw_files if name.lower() not in listed_raw_stems)
    listed_without_summary = sorted(name for name in raw_files if Path(name).stem.lower() not in {x.lower() for x in summary_raw_files})

    result = {
        "analysis_run_utc": datetime.now(timezone.utc).isoformat(),
        "software": {"python": platform.python_version()},
        "source": {
            "archive": "https://ftp.pride.ebi.ac.uk/pride/data/archive/2021/11/PXD026645/txt.zip",
            "archive_size_bytes": args.archive.stat().st_size,
            "archive_sha1_expected_and_observed": archive_sha1,
            "file_inventory_sha256": hashlib.sha256(args.file_inventory.read_bytes()).hexdigest(),
            "accession": "PXD026645",
            "license": "CC0, per official PRIDE Archive V2 project record",
        },
        "scope": {
            "targets": sorted(TARGETS),
            "selected_tables": TABLES,
            "raw_mass_spectrometry_files_downloaded": False,
            "row_filter": "exact semicolon-delimited gene-name token COL5A1 or COL5A2",
        },
        "archive_members": members,
        "parameters_txt": parameter_text,
        "summary_raw_file_to_experiment": summary,
        "inventory_reconciliation": {
            "summary_raw_file_count": len(summary_raw_files),
            "official_raw_file_inventory_count": len(raw_files),
            "summary_labels_not_in_official_raw_file_inventory": summary_unlisted,
            "official_raw_files_without_matching_summary_label": listed_without_summary,
            "interpretation": "Differences are preserved as metadata discrepancies; no sample identities or donor independence are inferred from names alone.",
        },
        "target_rows": selected,
        "interpretation_limits": [
            "The archive search result tables are not independent biological replicates; sample/run labels require reconciliation with the primary article and PRIDE project record.",
            "PXD026645 is not a cEDS dataset and does not establish trimer assembly, matrix function, or therapeutic benefit.",
            "MaxQuant uniqueness flags are reported as submitted and are not independently revalidated against a complete FASTA database unless that database is available.",
            "Intensities are search-output measurements and must not be interpreted as donor-level effects where biological units are unknown.",
        ],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        "Wrote target output: "
        + ", ".join(f"{name}={len(rows)} rows" for name, rows in selected.items())
        + f"; summary runs={len(summary_raw_files)}; unmatched summary raw labels={len(summary_unlisted)}"
    )


if __name__ == "__main__":
    main()
