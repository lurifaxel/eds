#!/usr/bin/env python3
"""Fetch target-gene SuSiE credible sets from the public GENCORD release."""

import csv
import gzip
import hashlib
import io
import json
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


URL = "https://ftp.ebi.ac.uk/pub/databases/spot/eQTL/susie/QTS000012/QTD000100/QTD000100.credible_sets.tsv.gz"
GENES = {"ENSG00000130635": "COL5A1", "ENSG00000204262": "COL5A2"}


def filter_rows(source):
    rows = csv.DictReader(source, delimiter="\t")
    return [row for row in rows if row.get("gene_id", "").split(".")[0] in GENES]


def main():
    raw_path = Path("data/raw/eQTL-Catalogue-QTD000100-credible-sets.tsv.gz")
    raw_path.parent.mkdir(parents=True, exist_ok=True)
    if raw_path.exists():
        compressed = raw_path.read_bytes()
    else:
        with urllib.request.urlopen(URL, timeout=60) as response:
            compressed = response.read()
        raw_path.write_bytes(compressed)
    sha256 = hashlib.sha256(compressed).hexdigest()
    with gzip.GzipFile(fileobj=io.BytesIO(compressed), mode="rb") as stream:
        targets = filter_rows(io.TextIOWrapper(stream, encoding="utf-8"))
    output = Path("data/gencord-QTD000100-credible-sets.json")
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(targets, indent=2) + "\n")
    manifest = {
        "retrieved_utc": datetime.now(timezone.utc).isoformat(),
        "source_url": URL,
        "source_sha256": sha256,
        "source_license": "CC BY 4.0",
        "dataset": "QTS000012/QTD000100, GENCORD fibroblast gene expression, release 7",
        "genes": GENES,
        "filtered_row_count": len(targets),
        "output": str(output),
        "cached_source": str(raw_path),
    }
    output.with_suffix(".manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")


if __name__ == "__main__":
    main()
