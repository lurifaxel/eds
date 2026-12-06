#!/usr/bin/env python3
"""Acquire and validate the public GSE246562 metadata and processed count table."""
from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
import pathlib
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data/geo/GSE246562"
GEO_URL = "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE246nnn/GSE246562/soft/GSE246562_family.soft.gz"
COUNTS_URL = "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE246nnn/GSE246562/suppl/GSE246562_All_Probes_Raw_counts.csv.gz"
EXPECTED = {
    "N1_8": ("GSM7871595", "normal", "N1", "soft"),
    "N1_214": ("GSM7871596", "normal", "N1", "stiff"),
    "N2_8": ("GSM7871597", "normal", "N2", "soft"),
    "N2_214": ("GSM7871598", "normal", "N2", "stiff"),
    "N3_8": ("GSM7871599", "normal", "N3", "soft"),
    "N3_214": ("GSM7871600", "normal", "N3", "stiff"),
    "K1_8": ("GSM7871601", "keloid", "K1", "soft"),
    "K1_214": ("GSM7871602", "keloid", "K1", "stiff"),
    "K2_8": ("GSM7871603", "keloid", "K2", "soft"),
    "K2_214": ("GSM7871604", "keloid", "K2", "stiff"),
    "K3_8": ("GSM7871605", "keloid", "K3", "soft"),
    "K3_214": ("GSM7871606", "keloid", "K3", "stiff"),
}
# The source's column order is intentionally explicit, including trailing spaces.
COLUMN_MAP = {
    "N3 214kPa": "N3_214", "N1 214kPa ": "N1_214", "N3 8kPa": "N3_8",
    "N1 8kPa ": "N1_8", "N2 8kPa": "N2_8", "N2 214kPa": "N2_214",
    "K2 8kPa": "K2_8", "K2 214kPa": "K2_214", "K1 8kPa ": "K1_8",
    "K1 214kPa ": "K1_214", "K3 8kPa ": "K3_8", "K3 214kPa ": "K3_214",
}


def sha256(path: pathlib.Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def download(url: str, path: pathlib.Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".part")
    request = urllib.request.Request(url, headers={"User-Agent": "eds-research/1.0"})
    with urllib.request.urlopen(request, timeout=60) as response, temporary.open("wb") as out:
        while chunk := response.read(1024 * 1024):
            out.write(chunk)
    temporary.replace(path)


def parse_soft(path: pathlib.Path) -> dict[str, dict[str, str]]:
    with gzip.open(path, "rt", encoding="utf-8", errors="strict") as source:
        text = source.read()
    records = {}
    for block in text.split("^SAMPLE = ")[1:]:
        lines = block.splitlines()
        accession = lines[0].strip()
        values = {}
        for line in lines[1:]:
            if " = " in line:
                key, value = line.split(" = ", 1)
                values.setdefault(key, []).append(value.strip().strip('"'))
        chars = {v.split(":", 1)[0].strip(): v.split(":", 1)[1].strip()
                 for v in values.get("!Sample_characteristics_ch1", []) if ":" in v}
        records[accession] = {
            "title": values.get("!Sample_title", [""])[0],
            "individual": chars.get("individual", ""),
            "cell_type": chars.get("cell type", ""),
            "treatment": chars.get("treatment", ""),
            "genotype": chars.get("genotype", ""),
        }
    return records


def validate(data_dir: pathlib.Path = DATA_DIR) -> dict:
    soft_path = data_dir / "GSE246562_family.soft.gz"
    count_path = data_dir / "GSE246562_All_Probes_Raw_counts.csv.gz"
    for path in (soft_path, count_path):
        if not path.is_file():
            raise ValueError(f"Missing required input: {path}")
    samples = parse_soft(soft_path)
    with gzip.open(count_path, "rt", encoding="utf-8", newline="") as source:
        reader = csv.DictReader(source)
        headers = reader.fieldnames or []
        if len(headers) != 24 or len(set(headers)) != len(headers):
            raise ValueError("Expected 12 metadata columns and 12 unique sample columns")
        missing = set(COLUMN_MAP) - set(headers)
        if missing:
            raise ValueError(f"Missing expected source columns: {sorted(missing)}")
        seen_ids = set()
        duplicate_ids = set()
        invalid_counts = 0
        row_count = 0
        for row in reader:
            row_count += 1
            gid = row.get("ID", "")
            if not gid:
                raise ValueError("Missing Ensembl gene ID")
            if gid in seen_ids:
                duplicate_ids.add(gid)
            seen_ids.add(gid)
            for col in COLUMN_MAP:
                value = row.get(col, "")
                if not value.isdigit():
                    invalid_counts += 1
        if row_count == 0 or invalid_counts:
            raise ValueError(f"Count table has {row_count} rows and {invalid_counts} invalid cells")
    for col, key in COLUMN_MAP.items():
        accession, group, donor, stiffness = EXPECTED[key]
        if accession not in samples:
            raise ValueError(f"Missing GEO sample {accession}")
        sample = samples[accession]
        expected_type = "normal" if group == "normal" else "keloid"
        expected_pressure = "8 kPa" if stiffness == "soft" else "214 kPa"
        if (sample["cell_type"] != expected_type or
                sample["individual"].lower() != f"donor {donor[1:]}" or
                expected_pressure not in sample["treatment"]):
            raise ValueError(f"GEO metadata mismatch for {accession} / {col}: {sample}")
    return {
        "accession": "GSE246562",
        "source_urls": {"metadata": GEO_URL, "counts": COUNTS_URL},
        "inputs": [{"file": p.name, "bytes": p.stat().st_size, "sha256": sha256(p)}
                   for p in (soft_path, count_path)],
        "sample_count": len(COLUMN_MAP),
        "feature_rows": row_count,
        "unique_ensembl_ids": len(seen_ids),
        "duplicated_ensembl_ids": len(duplicate_ids),
        "count_semantics": "GEO-supplied processed raw gene count table; integer validation passed",
        "sample_columns": {col: {"gsm": EXPECTED[key][0], "group": EXPECTED[key][1],
                                  "donor": EXPECTED[key][2], "stiffness": EXPECTED[key][3]}
                           for col, key in COLUMN_MAP.items()},
        "reuse_license": "No separate reuse license for the GEO supplementary count table was identified; source data are not redistributed.",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--validate-only", action="store_true", help="validate existing local inputs")
    args = parser.parse_args()
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    soft = DATA_DIR / "GSE246562_family.soft.gz"
    counts = DATA_DIR / "GSE246562_All_Probes_Raw_counts.csv.gz"
    if not args.validate_only:
        if not soft.exists():
            download(GEO_URL, soft)
        if not counts.exists():
            download(COUNTS_URL, counts)
    manifest = validate()
    manifest["retrieved_utc"] = __import__("datetime").datetime.now(__import__("datetime").timezone.utc).isoformat()
    (ROOT / "research/gse246562-acquisition.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
