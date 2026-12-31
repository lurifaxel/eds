"""Audit the published GSE289489 supplement without treating group summaries as replicates."""
import argparse
import hashlib
import json
import re
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
REL = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
SHA256 = "bad2b89cd9a722006dc4a5662b0e3231ed01be01ee79fef060386ce48963cda7"


def rows(archive, target, strings):
    with archive.open(target) as stream:
        for _, row in ET.iterparse(stream, events=("end",)):
            if row.tag != NS + "row":
                continue
            result = {}
            for cell in row:
                address = cell.attrib.get("r", "")
                column = re.match(r"[A-Z]+", address)
                value = cell.findtext(NS + "v", "")
                if cell.attrib.get("t") == "s" and value:
                    value = strings[int(value)]
                if column:
                    result[column.group()] = value
            yield result
            row.clear()


def audit(path):
    with path.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != SHA256:
            raise ValueError("Unexpected supplement checksum")
    output = {}
    with zipfile.ZipFile(path) as archive:
        strings = [
            "".join(t.text or "" for t in entry.iter(NS + "t"))
            for entry in ET.fromstring(archive.read("xl/sharedStrings.xml"))
        ]
        relations = {
            entry.attrib["Id"]: entry.attrib["Target"]
            for entry in ET.fromstring(archive.read("xl/_rels/workbook.xml.rels"))
        }
        workbook = ET.fromstring(archive.read("xl/workbook.xml"))
        for sheet in workbook.find(NS + "sheets"):
            name = sheet.attrib["name"]
            if not any(key in name for key in ("S2A", "S2B", "S2C", "S2D", "S6B")):
                continue
            target = relations[sheet.attrib[REL]].lstrip("/")
            target = target if target.startswith("xl/") else "xl/" + target
            iterator = rows(archive, target, strings)
            header = next(iterator)
            matches = []
            nearby = []
            for row in iterator:
                if any(value == "COL5A1" or "ENST00000371820" in value for value in row.values()):
                    matches.append({header.get(k, k): v for k, v in row.items()})
                if "S6B" in name:
                    named = {header.get(k, k): v for k, v in row.items()}
                    endpoints = [named.get(k, "") for k in ("Start", "End", "junction_start", "junction_end")]
                    boundaries = (134825904, 134830108, 134830176, 134834971)
                    if any(str(b + offset) in endpoints for b in boundaries for offset in range(-2, 3)):
                        nearby.append(named)
            output[name] = {"columns": list(header.values()), "target_rows": matches, "boundary_rows": nearby}
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("supplement", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.write_text(json.dumps(audit(args.supplement), indent=2))
