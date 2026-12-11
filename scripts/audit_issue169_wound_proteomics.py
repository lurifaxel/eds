#!/usr/bin/env python3
"""Audit metadata and protein accessions without calculating abundance effects."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
PROTEINS = {
    "COL5A1": "P20908",
    "COL5A2": "P05997",
    "COL1A1": "P02452",
    "COL1A2": "P08123",
    "COL3A1": "P02461",
}
DAY_PATTERN = re.compile(r"Day(\d+)\s*$", re.IGNORECASE)


def read_cell(cell: ET.Element, shared_strings: list[str]) -> str:
    value = cell.find("m:v", NS)
    if value is None or value.text is None:
        return ""
    if cell.attrib.get("t") == "s":
        return shared_strings[int(value.text)]
    return value.text


def workbook_metadata(path: Path) -> tuple[list[str], set[str], int]:
    with zipfile.ZipFile(path) as workbook:
        shared_root = ET.fromstring(workbook.read("xl/sharedStrings.xml"))
        shared = [
            "".join(node.text or "" for node in item.iter(f"{{{NS['m']}}}t"))
            for item in shared_root
        ]
        sheet_root = ET.fromstring(workbook.read("xl/worksheets/sheet1.xml"))
        rows = sheet_root.findall(".//m:sheetData/m:row", NS)
        header_row = next(row for row in rows if row.attrib.get("r") == "1")
        headers = [read_cell(cell, shared) for cell in list(header_row)]
        accessions = {
            read_cell(row.find("m:c", NS), shared)
            for row in rows
            if row.attrib.get("r") != "1" and row.find("m:c", NS) is not None
        }
        return headers, accessions, len(rows) - 1


def parse_channel_header(header: str) -> tuple[str, str, str] | None:
    """Return batch, donor/control, and day from one workbook heading."""
    parts = [part.strip() for part in header.split(",")]
    if len(parts) < 3 or not parts[0].startswith("F"):
        return None
    if "control" in header.lower() and "pooled" in header.lower():
        return parts[0], "pooled_control", "control"
    day_match = DAY_PATTERN.search(parts[-1])
    donor_match = re.search(r"\bP\d+\b", ",".join(parts[2:]))
    if not day_match or not donor_match:
        return None
    return parts[0], donor_match.group(0), day_match.group(1)


def workbook_sha1_matches(content: bytes, expected_sha1: str | None) -> bool:
    return bool(
        expected_sha1
        and re.fullmatch(r"[0-9a-fA-F]{40}", expected_sha1)
        and hashlib.sha1(content).hexdigest() == expected_sha1.lower()
    )


def audit(workbook_path: Path, sdrf_path: Path, checksum_path: Path) -> dict:
    headers, accessions, protein_rows = workbook_metadata(workbook_path)
    channels = [parse_channel_header(header) for header in headers[1:]]
    if any(channel is None for channel in channels):
        raise ValueError("Workbook contains an unrecognized sample heading")
    parsed = [channel for channel in channels if channel is not None]
    channel_counts = Counter(channel[2] for channel in parsed)
    batch_counts = Counter(channel[0] for channel in parsed)
    controls = sum(channel[2] == "control" for channel in parsed)
    donor_counts: dict[str, Counter[str]] = defaultdict(Counter)
    for _, donor, day in parsed:
        if donor != "pooled_control":
            donor_counts[donor][day] += 1
    complete_donors = sum(
        len(counts) == 3 and all(value == 1 for value in counts.values())
        for counts in donor_counts.values()
    )

    with sdrf_path.open(encoding="utf-8", newline="") as handle:
        sdrf_rows = list(csv.DictReader(handle, delimiter="\t"))
    workbook_bytes = workbook_path.read_bytes()
    sha1 = hashlib.sha1(workbook_bytes).hexdigest()
    checksum_text = checksum_path.read_text(encoding="utf-8", errors="replace")
    expected_sha1 = None
    workbook_name = workbook_path.name
    for line in checksum_text.splitlines():
        if workbook_name in line:
            expected_sha1 = line.split()[-1].lower()
    unique_samples = {row.get("source name", "") for row in sdrf_rows}
    unique_files = {row.get("comment[data file]", "") for row in sdrf_rows}
    annotation_tools = {
        row.get("comment[sdrf annotation tool]", "") for row in sdrf_rows
    }

    return {
        "audit_date": date.today().isoformat(),
        "workbook_bytes": workbook_path.stat().st_size,
        "workbook_sha256": hashlib.sha256(workbook_path.read_bytes()).hexdigest(),
        "workbook_sha1": sha1,
        "checksum_file_sha1_for_workbook": expected_sha1,
        "workbook_sha1_matches_checksum": workbook_sha1_matches(
            workbook_bytes, expected_sha1
        ),
        "workbook_sheet_count": 1,
        "workbook_measurement_rows": protein_rows,
        "workbook_channel_count": len(parsed),
        "workbook_pooled_control_channels": controls,
        "workbook_biological_channels": len(parsed) - controls,
        "workbook_channels_by_labelled_day": dict(sorted(channel_counts.items())),
        "workbook_channels_by_plex": dict(sorted(batch_counts.items())),
        "workbook_donors_with_complete_three_label_sets": complete_donors,
        "workbook_distinct_donor_labels": len(donor_counts),
        "prespecified_accession_rows_present": {
            gene: accession in accessions for gene, accession in PROTEINS.items()
        },
        "sdrf_rows": len(sdrf_rows),
        "sdrf_source_names": len(unique_samples),
        "sdrf_raw_file_names": len(unique_files),
        "sdrf_annotation_tool_labels": sorted(annotation_tools),
        "effects_calculated": False,
        "reason_effects_not_calculated": (
            "Workbook stage labels cannot be authoritatively reconciled with "
            "the publication's D0/D1/D7 labels. The sample scale and peptide-level "
            "protein-group evidence are also unavailable in these files."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", type=Path, default=Path("data/issue-169-human-wound-proteomics"))
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    result = audit(
        args.data_dir / "Combined_raw_data_matrix.xlsx.xlsx",
        args.data_dir / "PXD052154_community_annotated.sdrf.tsv",
        args.data_dir / "checksum.txt",
    )
    output = args.output or args.data_dir / "audit.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
