"""Inspect metadata only for the GSE153929 donor-mapping feasibility gate."""

import argparse
import gzip
import hashlib
import json
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path


def soft_fields(path):
    fields = {}
    for line in Path(path).read_text().splitlines():
        if line.startswith("!") and " = " in line:
            key, value = line[1:].split(" = ", 1)
            fields.setdefault(key, []).append(value)
    return fields


def workbook_sheets(path):
    with zipfile.ZipFile(path) as archive:
        root = ET.fromstring(archive.read("xl/workbook.xml"))
    return [node.get("name") for node in root.iter() if node.tag.endswith("}sheet")]


def file_inventory(path):
    files = []
    for line in Path(path).read_text().splitlines()[1:]:
        parts = line.split("\t")
        if len(parts) == 5 and parts[0] == "File":
            files.append(parts[1])
    return files


def checksum(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def hto_inventory(features_path, barcodes_path, matrix_path):
    """Count hashtag entries only. Never parse values for expression rows."""
    tags = {}
    with gzip.open(features_path, "rt") as stream:
        for index, line in enumerate(stream, 1):
            fields = line.rstrip("\n").split("\t")
            if len(fields) != 3:
                raise ValueError("Unexpected feature format")
            if fields[2] == "Antibody Capture":
                for species in ("Human", "Mouse"):
                    if fields[1].startswith(species + "HashTag"):
                        tags[index] = species
                        break
        feature_count = index if tags else 0
    with gzip.open(barcodes_path, "rt") as stream:
        barcode_count = sum(1 for _ in stream)
    entries = {"Human": 0, "Mouse": 0}
    observed = set()
    with gzip.open(matrix_path, "rb") as stream:
        if stream.readline().strip() != b"%%MatrixMarket matrix coordinate integer general":
            raise ValueError("Unexpected matrix format")
        line = stream.readline()
        while line.startswith(b"%"):
            line = stream.readline()
        rows, columns, _ = map(int, line.split())
        if (rows, columns) != (feature_count, barcode_count):
            raise ValueError("Matrix dimensions do not match metadata")
        for line in stream:
            row, separator, remainder = line.partition(b" ")
            if not separator:
                raise ValueError("Unexpected matrix entry")
            index = int(row)
            if index not in tags:
                continue
            column, value = map(int, remainder.split())
            if not 1 <= column <= columns or value < 1:
                raise ValueError("Unexpected hashtag entry")
            entries[tags[index]] += 1
            observed.add(index)
    return {
        "features": feature_count,
        "barcodes": barcode_count,
        "tag_features": {species: list(tags.values()).count(species) for species in entries},
        "tag_features_with_entries": {
            species: sum(tags[index] == species for index in observed) for species in entries
        },
        "nonzero_tag_entries": entries,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    base = args.directory
    series = soft_fields(base / "series.txt")
    pool = soft_fields(base / "human-pool.txt")
    files = file_inventory(base / "filelist.txt")
    result = {
        "series": series.get("Series_geo_accession", []),
        "sample_accessions": series.get("Series_sample_id", []),
        "pool_accession": pool.get("Sample_geo_accession", []),
        "pool_title": pool.get("Sample_title", []),
        "inventory_file_types": sorted({name.rsplit("_", 1)[-1] for name in files}),
        "human_inventory_files": sum("human" in name.lower() for name in files),
        "source_data_sheets": workbook_sheets(base / "supp6.xlsx"),
        "hashtag_inventory": hto_inventory(
            base / "GSM4658494_human_features.tsv.gz",
            base / "GSM4658494_human_barcodes.tsv.gz",
            base / "GSM4658494_human_matrix.mtx.gz",
        ),
        "sha256": {name: checksum(base / name) for name in (
            "series.txt", "human-pool.txt", "filelist.txt", "supp6.xlsx"
        )},
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
