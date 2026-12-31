"""Export documented hashtag counts only for a local donor feasibility check."""

import argparse
import gzip
import json
import re
from pathlib import Path

from scripts.audit_gse153929_metadata import soft_fields


def documented_mapping(description, features):
    pairs = re.findall(r"Patient (\d)( \(technical replicate\))?: (TotalSeq-B-\d+) (HumanHashTag\d+)", description)
    if len(pairs) != 4:
        raise ValueError("Unexpected documented hashtag mapping")
    mapping = []
    for donor, replicate, identifier, tag in pairs:
        hits = [i for i, row in enumerate(features, 1)
                if row[0] == identifier and row[1].startswith(tag + "--") and row[2] == "Antibody Capture"]
        if len(hits) != 1:
            raise ValueError("Hashtag identifier is not unique")
        mapping.append({"row": hits[0], "donor": int(donor), "technical": bool(replicate), "tag": tag})
    indices = re.search(r"lookup indices of (\d+,\s*\d+,\s*\d+,\s*(?:and\s*)?\d+)", description)
    if not indices:
        raise ValueError("Missing reported lookup indices")
    reported = list(map(int, re.findall(r"\d+", indices.group(1))))
    if len(reported) != len(mapping):
        raise ValueError("Unexpected lookup index count")
    for item, index in zip(mapping, reported):
        item["reported_row"] = index
    return mapping


def export(directory):
    fields = soft_fields(directory / "human-pool.txt")
    description = " ".join(fields["Sample_data_processing"])
    with gzip.open(directory / "GSM4658494_human_features.tsv.gz", "rt") as stream:
        features = [line.rstrip("\n").split("\t") for line in stream]
    mapping = documented_mapping(description, features)
    by_row = {item["row"]: j + 1 for j, item in enumerate(mapping)}
    with gzip.open(directory / "GSM4658494_human_barcodes.tsv.gz", "rt") as stream:
        columns = sum(1 for _ in stream)
    with gzip.open(directory / "GSM4658494_human_matrix.mtx.gz", "rb") as source:
        if source.readline().strip() != b"%%MatrixMarket matrix coordinate integer general":
            raise ValueError("Unexpected matrix format")
        line = source.readline()
        while line.startswith(b"%"):
            line = source.readline()
        rows, ncols, _ = map(int, line.split())
        if rows != len(features) or ncols != columns:
            raise ValueError("Inconsistent matrix dimensions")
        with (directory / "hto-counts.tsv").open("w") as out:
            for line in source:
                row, sep, remainder = line.partition(b" ")
                if not sep:
                    raise ValueError("Invalid matrix entry")
                index = int(row)
                if index not in by_row:
                    continue
                column, value = map(int, remainder.split())
                if not 1 <= column <= columns or value < 1:
                    raise ValueError("Invalid hashtag entry")
                out.write(f"{by_row[index]}\t{column}\t{value}\n")
    (directory / "hto-mapping.json").write_text(json.dumps({"columns": columns, "tags": mapping}, indent=2))
    with (directory / "hto-mapping.tsv").open("w") as out:
        for item in mapping:
            out.write(f'{item["donor"]}\t{int(item["technical"])}\n')
    (directory / "hto-columns.txt").write_text(str(columns) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    export(parser.parse_args().directory)
