#!/usr/bin/env python3
"""Fetch only the small processed files permitted for issue #169."""

from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen

API_URL = "https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD052154"
FTP_BASE = "https://ftp.pride.ebi.ac.uk/pride/data/archive/2024/10/PXD052154/"
ALLOWED_FILES = (
    "Combined_raw_data_matrix.xlsx.xlsx",
    "PXD052154_community_annotated.sdrf.tsv",
    "checksum.txt",
)


def fetch(url: str) -> bytes:
    with urlopen(url, timeout=60) as response:
        if response.status != 200:
            raise RuntimeError(f"Unexpected HTTP status {response.status}: {url}")
        return response.read()


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("data/issue-169-human-wound-proteomics"),
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    project = json.loads(fetch(API_URL))
    license_name = project.get("license")
    if license_name != "Creative Commons Public Domain (CC0)":
        raise RuntimeError(f"Unexpected project license: {license_name!r}")

    entries = {}
    for name in ALLOWED_FILES:
        content = fetch(FTP_BASE + name)
        destination = args.output_dir / name
        destination.write_bytes(content)
        entries[name] = {
            "url": FTP_BASE + name,
            "bytes": len(content),
            "sha256": sha256(content),
        }

    manifest = {
        "accessed_utc": datetime.now(timezone.utc).isoformat(),
        "project_api": API_URL,
        "project_accession": project.get("accession"),
        "title": project.get("title", "").strip(),
        "license": license_name,
        "files": entries,
    }
    (args.output_dir / "acquisition-manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n"
    )
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
