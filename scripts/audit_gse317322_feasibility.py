#!/usr/bin/env python3
"""Verify GSE317322 sample mapping and whether its matrix supports DESeq2."""

import csv
import gzip
import hashlib
import json
import sys
from pathlib import Path


COUNTS = Path("data/geo/GSE317322/GSE317322_rsem.merged.gene_counts.annot.tsv.gz")
SOFT = Path("data/geo/GSE317322/GSE317322_family.soft.gz")
OUTPUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("research/gse317322-feasibility.json")
EXPECTED = {
    COUNTS.name: "1858c47e5e6bbf8f8a2505a14673bb68f203a2b2a0dca9a7e5e143f9e443f5db",
    SOFT.name: "db63832cefb4d5e8bdc4b20c0595ff1ab555468543941e5ca9d50c72b3b4e49b",
}
TARGETS = {"COL5A1": "ENSG00000130635", "COL5A2": "ENSG00000204262"}


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def parse_soft(path):
    with gzip.open(path, "rt", encoding="utf-8") as stream:
        lines = stream.read().splitlines()
    samples = []
    current = None
    for line in lines:
        if line.startswith("^SAMPLE = "):
            if current:
                samples.append(current)
            current = {"gsm": line.split(" = ", 1)[1], "characteristics": []}
        elif current and line.startswith("!Sample_title = "):
            current["title"] = line.split(" = ", 1)[1]
        elif current and line.startswith("!Sample_description = Library name: "):
            current["library"] = line.split("Library name: ", 1)[1]
        elif current and line.startswith("!Sample_characteristics_ch1 = "):
            current["characteristics"].append(line.split(" = ", 1)[1])
        elif current and line.startswith("!Sample_data_processing = Supplementary files format and content: "):
            current["quantification"] = line.split("content: ", 1)[1]
    if current:
        samples.append(current)
    return samples


for path in (COUNTS, SOFT):
    observed = sha256(path)
    if observed != EXPECTED[path.name]:
        raise SystemExit(f"Unexpected SHA-256 for {path.name}: {observed}")

sample_rows = parse_soft(SOFT)
sample_map = []
for sample in sample_rows:
    values = {item.split(": ", 1)[0]: item.split(": ", 1)[1]
              for item in sample["characteristics"] if ": " in item}
    treatment = values.get("treatment")
    if treatment not in {"TGFβ1", "TGFβ1+II559", "Control"}:
        raise SystemExit(f"Unexpected treatment metadata: {sample}")
    sample_map.append({
        "gsm": sample["gsm"],
        "title": sample["title"],
        "library": sample["library"],
        "cell_line": values.get("cell line"),
        "cell_type": values.get("cell type"),
        "treatment": treatment,
        "batch": values.get("batch"),
        "quantification": sample.get("quantification"),
    })

with gzip.open(COUNTS, "rt", encoding="utf-8", newline="") as stream:
    reader = csv.DictReader(stream, delimiter="\t")
    fields = reader.fieldnames
    sample_columns = fields[5:]
    if len(sample_columns) != 9 or len(set(sample_columns)) != 9:
        raise SystemExit("Expected nine unique RSEM library columns")
    by_library = {row["library"]: row for row in sample_map}
    if set(sample_columns) != set(by_library):
        raise SystemExit("Count columns do not match GEO library names")
    if len(sample_map) != 9 or any(row["cell_line"] != "KS25" for row in sample_map):
        raise SystemExit("Expected nine samples from cell line KS25")
    if any(row["batch"] != "All batch are same" for row in sample_map):
        raise SystemExit("Unexpected batch metadata")
    group_counts = {group: sum(row["treatment"] == group for row in sample_map)
                    for group in ("Control", "TGFβ1", "TGFβ1+II559")}
    if group_counts != {"Control": 3, "TGFβ1": 3, "TGFβ1+II559": 3}:
        raise SystemExit(f"Unexpected group counts: {group_counts}")
    targets = {}
    row_count = 0
    value_count = 0
    noninteger_count = 0
    for row in reader:
        row_count += 1
        for column in sample_columns:
            value = float(row[column])
            if value < 0:
                raise SystemExit("Negative value found in gene count matrix")
            value_count += 1
            noninteger_count += not value.is_integer()
        gene = row.get("external_gene_name")
        if gene in TARGETS:
            if row.get("gene_id") != TARGETS[gene] or gene in targets:
                raise SystemExit(f"Unexpected or duplicate target row: {gene}")
            targets[gene] = {"gene_id": row["gene_id"],
                             **{column: float(row[column]) for column in sample_columns}}
    if targets.keys() != TARGETS.keys():
        raise SystemExit("Direct COL5A1 and COL5A2 rows are required")

result = {
    "dataset": "GSE317322",
    "counts_sha256": EXPECTED[COUNTS.name],
    "soft_sha256": EXPECTED[SOFT.name],
    "sample_count": len(sample_map),
    "group_counts": group_counts,
    "sample_map": sample_map,
    "gene_row_count": row_count,
    "matrix_value_count": value_count,
    "noninteger_estimated_count_values": noninteger_count,
    "targets": targets,
    "inferential_status": "not_run",
    "reason": "RSEM gene-level estimates are fractional; transcript-level estimates and effective lengths are absent from the public processed file.",
}
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Verified {row_count} gene rows and {len(sample_map)} samples; "
      f"{noninteger_count} of {value_count} count estimates are fractional.")
