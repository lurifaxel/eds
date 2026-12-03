#!/usr/bin/env python3
"""Extract COL5A1/COL5A2 fibroblast eQTL rows from the GENCORD source table."""

import csv
import hashlib
import io
import json
import urllib.request
import zipfile
from datetime import datetime, timezone
from pathlib import Path


URL = "https://cdn.elifesciences.org/articles/00523/elife-00523-data1-v1.zip"
TABLE = "GENCORD2_ASSOCIATIONS/GENCORD2_EQTL_FDR10_F_183"
GENES = {"ENSG00000130635": "COL5A1", "ENSG00000204262": "COL5A2"}


def filter_rows(source):
    reader = csv.DictReader(source, delimiter="\t")
    rows = []
    for row in reader:
        row.pop(None, None)  # Source table lines have a trailing empty column.
        if row["GENE_ID"].split(".")[0] in GENES:
            rows.append(row)
    return rows


def main():
    with urllib.request.urlopen(URL, timeout=60) as response:
        archive = response.read()
    sha256 = hashlib.sha256(archive).hexdigest()
    with zipfile.ZipFile(io.BytesIO(archive)) as zipped:
        rows = filter_rows(io.TextIOWrapper(zipped.open(TABLE), encoding="utf-8"))
    for row in rows:
        row["gene_symbol"] = GENES[row["GENE_ID"].split(".")[0]]
    output = Path("data/gencord-fibroblast-col5-eqtls.json")
    output.write_text(json.dumps(rows, indent=2) + "\n")
    manifest = {
        "retrieved_utc": datetime.now(timezone.utc).isoformat(),
        "source_url": URL,
        "source_sha256": sha256,
        "source_license": "CC BY 3.0",
        "attribution": "Gutierrez-Arcelus et al., eLife 2013;2:e00523",
        "table": TABLE,
        "genome_build": "GRCh37/hg19",
        "gene_annotation": "GENCODE V10",
        "table_scope": "SNP associations with merged-exon expression at 10% FDR in 183 fibroblast samples",
        "filtered_row_count": len(rows),
        "output": str(output),
    }
    output.with_suffix(".manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")


if __name__ == "__main__":
    main()
