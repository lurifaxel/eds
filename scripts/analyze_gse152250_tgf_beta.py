#!/usr/bin/env python3
"""Summarize selected FPKM values from GEO series GSE152250."""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import io
import json
import platform
import re
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from statistics import median


SERIES = "GSE152250"
SERIES_URL = "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE152250&targ=self&form=text&view=full"
SAMPLES_URL = "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE152250&targ=gsm&form=text&view=full"
MATRIX_URL = "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE152nnn/GSE152250/suppl/GSE152250_Fibroblasts_FPKM.txt.gz"
GENES = {
    "COL5A1": "ENSG00000130635",
    "COL5A2": "ENSG00000204262",
    "COL1A1": "ENSG00000108821",
    "COL1A2": "ENSG00000164692",
    "FN1": "ENSG00000115414",
    "ACTA2": "ENSG00000107796",
    "SERPINE1": "ENSG00000106366",
    "CCN2": "ENSG00000118523",
}
TITLE = re.compile(r"^(cardiac|lung) (6|24|48)h (CTRL|TGFb1) ([1-3])$", re.IGNORECASE)


def download(url: str) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": "eds-research/1.0"})
    with urllib.request.urlopen(request, timeout=120) as response:
        return response.read()


def sample_records(soft: str) -> list[dict[str, str]]:
    records = []
    for block in soft.split("^SAMPLE = ")[1:]:
        accession = block.splitlines()[0].strip()
        fields: dict[str, list[str]] = {}
        for line in block.splitlines()[1:]:
            if not line.startswith("!Sample_"):
                continue
            key, _, value = line.partition(" = ")
            fields.setdefault(key.removeprefix("!Sample_"), []).append(value)
        title = fields.get("title", [""])[0]
        match = TITLE.fullmatch(title)
        if not match:
            continue
        characteristics = fields.get("characteristics_ch1", [])
        if "cell type: Fibroblast" not in characteristics:
            raise ValueError(f"Unexpected cell type for {accession}")
        description = fields.get("description", [])
        barcode = next((value for value in description if value.startswith("US-")), None)
        if barcode is None:
            raise ValueError(f"Missing expression-matrix barcode for {accession}")
        records.append(
            {
                "accession": accession,
                "title": title,
                "barcode": barcode,
                "cell_type": match.group(1).lower(),
                "time_hours": int(match.group(2)),
                "treatment": "CTRL" if match.group(3).upper() == "CTRL" else "TGFb1",
                "replicate": int(match.group(4)),
                "characteristics": characteristics,
            }
        )
    return records


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path,
        default=Path("research/gse152250-tgf-beta-summary.json"),
    )
    args = parser.parse_args()

    series_bytes = download(SERIES_URL)
    sample_bytes = download(SAMPLES_URL)
    matrix_gzip = download(MATRIX_URL)
    series = series_bytes.decode("utf-8", "replace")
    matrix = gzip.decompress(matrix_gzip).decode("utf-8", "replace")
    if "!Series_geo_accession = GSE152250" not in series:
        raise ValueError("GEO response does not describe GSE152250")
    if "GSE152250_Fibroblasts_FPKM.txt.gz" not in series:
        raise ValueError("Expected fibroblast FPKM matrix is no longer listed by GEO")

    samples = sample_records(sample_bytes.decode("utf-8", "replace"))
    counts = Counter((s["cell_type"], s["time_hours"], s["treatment"]) for s in samples)
    expected = {
        (cell, time, treatment): 3
        for cell in ("cardiac", "lung")
        for time in (6, 24, 48)
        for treatment in ("CTRL", "TGFb1")
    }
    if counts != expected or len(samples) != 36:
        raise ValueError(f"Unexpected fibroblast sample design: {counts}")

    reader = csv.reader(io.StringIO(matrix), delimiter="\t")
    header = next(reader)
    columns = {barcode: index for index, barcode in enumerate(header[1:], start=1)}
    if len(columns) != len(header) - 1:
        raise ValueError("Expression matrix has duplicate sample columns")
    if any(sample["barcode"] not in columns for sample in samples):
        raise ValueError("GEO sample metadata barcode is absent from the matrix")

    wanted = {gene_id: symbol for symbol, gene_id in GENES.items()}
    values: dict[str, list[str]] = {}
    for row in reader:
        if row and row[0] in wanted:
            symbol = wanted[row[0]]
            if symbol in values:
                raise ValueError(f"Duplicate matrix row for {symbol}")
            values[symbol] = row
    if set(values) != set(GENES):
        raise ValueError(f"Missing expected gene rows: {set(GENES) - set(values)}")

    summaries = []
    for cell in ("cardiac", "lung"):
        for time in (6, 24, 48):
            group = [
                sample for sample in samples
                if sample["cell_type"] == cell and sample["time_hours"] == time
            ]
            control = sorted((s for s in group if s["treatment"] == "CTRL"), key=lambda s: s["replicate"])
            treated = sorted((s for s in group if s["treatment"] == "TGFb1"), key=lambda s: s["replicate"])
            for symbol, row in values.items():
                control_values = [float(row[columns[s["barcode"]]]) for s in control]
                treated_values = [float(row[columns[s["barcode"]]]) for s in treated]
                control_median = median(control_values)
                treated_median = median(treated_values)
                summaries.append(
                    {
                        "cell_type": cell,
                        "time_hours": time,
                        "gene": symbol,
                        "control_samples": [s["accession"] for s in control],
                        "control_median_fpkm": control_median,
                        "tgfb1_samples": [s["accession"] for s in treated],
                        "tgfb1_median_fpkm": treated_median,
                        "ratio_of_medians": (
                            treated_median / control_median if control_median else None
                        ),
                    }
                )

    payload = {
        "dataset": SERIES,
        "retrieved_utc": datetime.now(timezone.utc).isoformat(),
        "title": "Metabolic dysfunction is integral to TGFb signaling and tissue fibrosis",
        "source_urls": {"series": SERIES_URL, "samples": SAMPLES_URL, "matrix": MATRIX_URL},
        "terms": "GEO did not declare a separate reuse license; raw source files are not committed.",
        "input_files": {
            name: {"sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}
            for name, data in (
                ("series_soft", series_bytes),
                ("sample_soft", sample_bytes),
                ("fibroblast_fpkm_gzip", matrix_gzip),
            )
        },
        "sample_design": {
            "cell_types": ["cardiac fibroblast", "lung fibroblast"],
            "times_hours": [6, 24, 48],
            "groups_per_cell_time": {"control": 3, "TGFb1": 3},
            "samples": samples,
        },
        "gene_mapping": {
            "annotation": "Ensembl stable IDs, verified using Ensembl REST symbol cross-references on retrieval date",
            "endpoint": "https://rest.ensembl.org/xrefs/symbol/homo_sapiens/{symbol}?content-type=application/json",
            "matrix_annotation": "Ensembl R82 per GEO sample records",
            "genes": GENES,
        },
        "processing": {
            "software": f"Python {platform.python_version()} standard library",
            "measure": "GEO-provided FPKM",
            "summary": "Replicate values and ratios of group medians; descriptive only",
            "inference": "No differential-expression model, p-values, or functional outcome estimates",
        },
        "records": summaries,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(summaries)} descriptive gene-by-condition records to {args.output}")


if __name__ == "__main__":
    main()
