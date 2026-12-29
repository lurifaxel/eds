"""Summarize target evidence in the published PXD031766 supplementary tables."""

import argparse
import csv
import hashlib
import json
import re
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from pathlib import Path

NS = {"x": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
TARGETS = ("Col5a1", "Col5a2")
ORGANS = {2: "liver", 3: "peritoneum", 4: "cecum"}


def sha256(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def sheet_rows(archive, number, strings):
    root = ET.fromstring(archive.read(f"xl/worksheets/sheet{number}.xml"))
    for row in root.findall(".//x:row", NS):
        cells = {}
        for cell in row:
            address = cell.get("r", "")
            match = re.fullmatch(r"([A-Z]+)([0-9]+)", address)
            if not match:
                raise ValueError("Invalid cell address")
            value = cell.findtext("x:v", default="", namespaces=NS)
            if cell.get("t") == "s" and value:
                value = strings[int(value)]
            cells[match.group(1)] = value
        yield int(row.get("r")), cells


def audit_tables(path):
    results = {}
    with zipfile.ZipFile(path) as archive:
        root = ET.fromstring(archive.read("xl/sharedStrings.xml"))
        strings = ["".join(item.itertext()) for item in root.findall("x:si", NS)]
        for number, organ in ORGANS.items():
            rows = dict(sheet_rows(archive, number, strings))
            if rows[3].get("L") != "Gene symbol":
                raise ValueError("Unexpected gene column")
            def column_number(name):
                value = 0
                for char in name:
                    value = value * 26 + ord(char) - ord("A") + 1
                return value

            def expanded_headers(header):
                markers = sorted((column_number(col), val)
                                 for col, val in header.items() if val)
                return {
                    col: next((val for pos, val in reversed(markers)
                               if pos <= column_number(col)), None)
                    for col in rows[3]
                }

            modes = expanded_headers(rows[1])
            conditions = expanded_headers(rows[2])
            results[organ] = {}
            for gene in TARGETS:
                hits = [row for index, row in rows.items()
                        if index > 3 and row.get("L") == gene]
                summaries = []
                for row in hits:
                    counts = Counter()
                    for column, value in row.items():
                        if modes.get(column) != "Spectral counts":
                            continue
                        group = conditions.get(column)
                        if group not in ("original", "far", "wound") or value == "":
                            continue
                        counts[(group, "observed")] += 1
                        if float(value) > 0:
                            counts[(group, "positive")] += 1
                    summaries.append({
                        "accession": row.get("A"),
                        "peptide_count": row.get("B"),
                        "unique_peptides": row.get("C"),
                        "anova_q_value": row.get("F"),
                        "spectral_columns": {
                            group: {"observed": counts[(group, "observed")],
                                    "positive": counts[(group, "positive")]}
                            for group in ("original", "far", "wound")
                            if counts[(group, "observed")]
                        },
                    })
                results[organ][gene] = summaries
    return results


def audit_design(path):
    with Path(path).open(newline="") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    groups = Counter((r["characteristics[organism part]"],
                      r["characteristics[sample material]"]) for r in rows)
    return {
        "rows": len(rows),
        "individuals_recorded": sum(r["characteristics[individual]"] != "not available" for r in rows),
        "groups": [{"organ": organ, "material": material, "rows": n}
                   for (organ, material), n in sorted(groups.items())],
    }



def audit_mascot(path, design):
    """Count reported rank-one unique matches without exporting sequences."""
    with Path(design).open(newline="") as stream:
        samples = list(csv.DictReader(stream, delimiter="\t"))
    by_prefix = {}
    for sample in samples:
        filename = sample["comment[data file]"]
        match = re.match(r"(FIA[0-9]+X[0-9]+)", filename)
        if match:
            by_prefix.setdefault(match.group(1), []).append(sample)
    targets = {"O88207": "Col5a1", "Q3U962": "Col5a2", "Q63870": "Col5a2"}
    result = {}
    local = lambda node: node.tag.rsplit("}", 1)[-1]
    for _, node in ET.iterparse(path, events=("end",)):
        if local(node) != "protein":
            continue
        accession = node.get("accession")
        if accession in targets:
            buckets = {}
            for peptide in node:
                if local(peptide) != "peptide":
                    continue
                if peptide.get("rank") != "1" or peptide.get("isunique") != "1":
                    continue
                fields = {local(child): child.text or "" for child in peptide}
                title = fields.get("pep_scan_title", "")
                match = re.search(r"(FIA[0-9]+X[0-9]+)", title)
                mapped = by_prefix.get(match.group(1), []) if match else []
                group = "unmapped"
                if len(mapped) == 1:
                    material = mapped[0]["characteristics[sample material]"]
                    if "original labelling site" in material:
                        group = "original"
                    elif "transferred to the distant wound" in material:
                        group = "far"
                tag = "CAMthiopropanoyl (K)" in fields.get("pep_var_mod", "")
                key = (group, "tagged" if tag else "other")
                bucket = buckets.setdefault(key, {"matches": 0, "sequences": set()})
                bucket["matches"] += 1
                bucket["sequences"].add(fields.get("pep_seq", ""))
            result[accession] = {
                "gene": targets[accession],
                "buckets": [
                    {"group": group, "modification": mod, "matches": val["matches"],
                     "distinct_sequences": len(val["sequences"] - {""})}
                    for (group, mod), val in sorted(buckets.items())
                ],
            }
        node.clear()
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("supplement", type=Path)
    parser.add_argument("design", type=Path)
    parser.add_argument("mascot", type=Path)
    args = parser.parse_args()
    print(json.dumps({
        "supplement_sha256": sha256(args.supplement),
        "design_sha256": sha256(args.design),
        "mascot_sha256": sha256(args.mascot),
        "mascot": audit_mascot(args.mascot, args.design),
        "tables": audit_tables(args.supplement),
        "design": audit_design(args.design),
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
