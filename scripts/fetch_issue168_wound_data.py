#!/usr/bin/env python3
"""Fetch only public processed per-GSM counts and metadata for issue #168."""

from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
import subprocess
import tempfile
import urllib.request
import zipfile
from pathlib import Path


BASE = "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE241nnn/GSE241132"
SAMPLES = (
    ("GSM7717079", "PWH26D0"), ("GSM7717080", "PWH26D1"),
    ("GSM7717081", "PWH26D7"), ("GSM7717082", "PWH26D30"),
    ("GSM7717083", "PWH27D0"), ("GSM7717084", "PWH27D1"),
    ("GSM7717085", "PWH27D7"), ("GSM7717086", "PWH27D30"),
    ("GSM7717087", "PWH28D0"), ("GSM7717088", "PWH28D1"),
    ("GSM7717089", "PWH28D7"), ("GSM7717090", "PWH28D30"),
)
SMALL_FILES = {
    "GSE241132_family.soft.gz": BASE + "/soft/GSE241132_family.soft.gz",
    "GSE241132_cell_metadata.txt.gz": BASE + "/suppl/GSE241132_cell_metadata.txt.gz",
    "filelist.txt": BASE + "/suppl/filelist.txt",
}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def parse_filelist(text: str) -> dict[str, int]:
    files = {}
    for line in text.splitlines():
        fields = line.split("\t")
        if len(fields) >= 5 and fields[0] == "File" and fields[4] == "ZIP":
            files[fields[1]] = int(fields[3])
    if not files:
        raise ValueError("GEO filelist contains no per-sample ZIP files")
    return files


def fetch(url: str, target: Path, expected_size: int | None = None) -> None:
    if target.exists() and (expected_size is None or target.stat().st_size == expected_size):
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    temp_path = None
    try:
        with tempfile.NamedTemporaryFile(dir=target.parent, prefix=target.name + ".", suffix=".part", delete=False) as tmp:
            temp_path = Path(tmp.name)
            with urllib.request.urlopen(url, timeout=60) as response:
                while True:
                    chunk = response.read(1024 * 1024)
                    if not chunk:
                        break
                    tmp.write(chunk)
        if expected_size is not None and temp_path.stat().st_size != expected_size:
            raise ValueError(f"{target.name}: downloaded size differs from GEO filelist")
        os.replace(temp_path, target)
    finally:
        if temp_path is not None:
            temp_path.unlink(missing_ok=True)


def run(output: Path) -> list[dict[str, object]]:
    repo_root = Path(__file__).resolve().parents[1]
    output = output.resolve()
    relative = output.relative_to(repo_root)
    subprocess.run(["git", "check-ignore", "-q", str(relative)], cwd=repo_root, check=True)
    output.mkdir(parents=True, exist_ok=True)
    for name, url in SMALL_FILES.items():
        fetch(url, output / name)
    filelist = parse_filelist((output / "filelist.txt").read_text())
    files = []
    for gsm, library in SAMPLES:
        name = f"{gsm}_{library}.zip"
        if name not in filelist:
            raise ValueError(f"{name} is absent from the current GEO filelist")
        url = f"https://ftp.ncbi.nlm.nih.gov/geo/samples/{gsm[:7]}nnn/{gsm}/suppl/{name}"
        path = output / "counts" / name
        fetch(url, path, filelist[name])
        with zipfile.ZipFile(path) as archive:
            bad_member = archive.testzip()
        if bad_member:
            raise ValueError(f"{name}: ZIP CRC failed for {bad_member}")
        files.append({"file": str(path.relative_to(output)), "url": url, "bytes": path.stat().st_size, "sha256": sha256_file(path)})
    for name, url in SMALL_FILES.items():
        path = output / name
        if name.endswith(".gz"):
            with gzip.open(path, "rb") as handle:
                handle.read()
        files.append({"file": name, "url": url, "bytes": path.stat().st_size, "sha256": sha256_file(path)})
    manifest = {"accession": "GSE241132", "files": files}
    (output / "download-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    return files


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("data/issue-168-wound-timing"))
    args = parser.parse_args()
    print(json.dumps(run(args.output), indent=2))


if __name__ == "__main__":
    main()
