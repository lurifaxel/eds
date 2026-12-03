#!/usr/bin/env python3
"""Extract collagen V N-terminomics records from PXD022179 workbooks."""

from __future__ import annotations

import argparse
import hashlib
import json
import posixpath
import re
import shutil
import subprocess
import tempfile
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from datetime import datetime, timezone
from pathlib import Path


PROJECT_URL = "https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD022179"
FILES_URL = PROJECT_URL + "/files"
WORKBOOKS = (
    "CLIPPER_ExpA_L1-L4.xls",
    "CLIPPER_ExpB_L1-L4.xls",
    "CLIPPER_ExpC_L1-L4.xls",
)
FOCUS_SYMBOLS = {"CO5A1_MOUSE", "CO5A2_MOUSE"}
NS = {
    "m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "p": "http://schemas.openxmlformats.org/package/2006/relationships",
}


def get_json(url: str) -> object:
    request = urllib.request.Request(url, headers={"User-Agent": "eds-research/1.0"})
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.load(response)


def read_sheet_rows(path: Path, sheet_name: str) -> list[dict[str, str]]:
    with zipfile.ZipFile(path) as workbook:
        root = ET.fromstring(workbook.read("xl/workbook.xml"))
        rels = ET.fromstring(workbook.read("xl/_rels/workbook.xml.rels"))
        targets = {item.attrib["Id"]: item.attrib["Target"] for item in rels}
        sheet = next(
            item for item in root.findall("m:sheets/m:sheet", NS)
            if item.attrib["name"] == sheet_name
        )
        target = targets[sheet.attrib[f"{{{NS['r']}}}id"]]
        sheet_path = target.lstrip("/")
        if not sheet_path.startswith("xl/"):
            sheet_path = posixpath.normpath(posixpath.join("xl", sheet_path))
        xml = ET.fromstring(workbook.read(sheet_path))

        shared_strings: list[str] = []
        if "xl/sharedStrings.xml" in workbook.namelist():
            strings = ET.fromstring(workbook.read("xl/sharedStrings.xml"))
            shared_strings = [
                "".join(node.text or "" for node in item.findall(".//m:t", NS))
                for item in strings.findall("m:si", NS)
            ]

        raw_rows: list[list[str]] = []
        for row in xml.findall(".//m:sheetData/m:row", NS):
            cells: dict[int, str] = {}
            for cell in row.findall("m:c", NS):
                reference = re.match(r"([A-Z]+)", cell.attrib["r"])
                if reference is None:
                    raise ValueError(f"Invalid worksheet cell reference: {cell.attrib['r']!r}")
                column = 0
                for letter in reference.group(1):
                    column = column * 26 + ord(letter) - ord("A") + 1
                value = cell.find("m:v", NS)
                text = value.text if value is not None and value.text else ""
                if cell.attrib.get("t") == "s" and text:
                    text = shared_strings[int(text)]
                elif cell.attrib.get("t") == "inlineStr":
                    text = "".join(
                        node.text or "" for node in cell.findall(".//m:t", NS)
                    )
                cells[column - 1] = text
            width = max(cells, default=-1) + 1
            raw_rows.append([cells.get(column, "") for column in range(width)])

    header_index = next(
        index for index, row in enumerate(raw_rows) if "Symbol" in row
    )
    header = raw_rows[header_index]
    required = {"Symbol", "Accession", "peptide", "Cleavage_site", "nterm_rat_1", "substr_p_1", "qcf_1"}
    missing = required.difference(header)
    if missing:
        raise ValueError(f"Worksheet is missing expected columns: {sorted(missing)}")
    result = []
    for row in raw_rows[header_index + 1 :]:
        padded = row + [""] * (len(header) - len(row))
        result.append(dict(zip(header, padded)))
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("research/pxd022179-processing-audit.json"),
    )
    args = parser.parse_args()

    project = get_json(PROJECT_URL)
    if "CC0" not in project.get("license", ""):
        raise ValueError(f"Expected CC0 access terms, received {project.get('license')!r}")
    project_description = project.get("projectDescription", "")
    expected_labels = (
        "114 - WT",
        "115 - ADAMTS2-KO",
        "116 - ADAMTS14-KO",
        "117 - ADAMTS2TS14-double KO",
    )
    if not all(label in project_description for label in expected_labels):
        raise ValueError("PRIDE label mapping changed; inspect it before extraction")

    listed_files = {item["fileName"]: item for item in get_json(FILES_URL)}
    missing = [name for name in WORKBOOKS if name not in listed_files]
    if missing:
        raise ValueError(f"PRIDE no longer lists expected files: {missing}")

    soffice = shutil.which("soffice")
    if not soffice:
        raise RuntimeError("LibreOffice soffice is required to convert the XLS files")
    version = subprocess.run(
        [soffice, "--version"], check=True, capture_output=True, text=True
    ).stdout.strip()

    file_records = []
    target_records = []
    with tempfile.TemporaryDirectory(prefix="eds-pxd022179-") as temporary:
        work = Path(temporary)
        xls_files = []
        for name in WORKBOOKS:
            metadata = listed_files[name]
            ftp_url = next(
                location["value"]
                for location in metadata["publicFileLocations"]
                if location.get("value", "").startswith("ftp://")
            )
            url = ftp_url.replace("ftp://ftp.pride.ebi.ac.uk", "https://ftp.pride.ebi.ac.uk")
            request = urllib.request.Request(
                url, headers={"User-Agent": "eds-research/1.0"}
            )
            path = work / name
            with urllib.request.urlopen(request, timeout=120) as response:
                path.write_bytes(response.read())
            sha1 = hashlib.sha1(path.read_bytes()).hexdigest()
            sha256 = hashlib.sha256(path.read_bytes()).hexdigest()
            if sha1 != metadata["checksum"]:
                raise ValueError(f"PRIDE SHA-1 mismatch for {name}")
            file_records.append(
                {
                    "filename": name,
                    "url": url,
                    "bytes": path.stat().st_size,
                    "pride_sha1": sha1,
                    "sha256": sha256,
                    "sheet": "Full-list",
                }
            )
            xls_files.append(path)

        converted = subprocess.run(
            [
                soffice,
                "--headless",
                "--convert-to",
                "xlsx",
                "--outdir",
                str(work),
                *(str(path) for path in xls_files),
            ],
            check=True,
            capture_output=True,
            text=True,
        )

        for name in WORKBOOKS:
            workbook_path = work / name.replace(".xls", ".xlsx")
            rows = read_sheet_rows(workbook_path, "Full-list")
            if rows != read_sheet_rows(workbook_path, "Feuil1"):
                raise ValueError(f"Worksheet copies differ in {name}")
            focus = [row for row in rows if row.get("Symbol") in FOCUS_SYMBOLS]
            for row in focus:
                target_records.append(
                    {
                        "file": name,
                        "gene": row["Symbol"],
                        "accession": row["Accession"],
                        "peptide": row["peptide"],
                        "cleavage_site": row["Cleavage_site"],
                        "nterm_ratio_l1_l4": row["nterm_rat_1"],
                        "substrate_p": row["substr_p_1"],
                        "quality_control_factor": row["qcf_1"],
                    }
                )

    payload = {
        "dataset": "PXD022179",
        "title": project["title"],
        "retrieved_utc": datetime.now(timezone.utc).isoformat(),
        "api_urls": {"project": PROJECT_URL, "files": FILES_URL},
        "license": project["license"],
        "label_mapping": {
            "L1": "114 WT",
            "L2": "115 ADAMTS2-KO",
            "L3": "116 ADAMTS14-KO",
            "L4": "117 ADAMTS2/ADAMTS14 double KO",
        },
        "workbooks": file_records,
        "processing": {
            "software": version,
            "command": "soffice --headless --convert-to xlsx",
            "worksheet": "Full-list",
            "fields": [
                "gene",
                "peptide",
                "cleavage_site",
                "nterm_ratio_l1_l4",
                "substrate_p",
                "quality_control_factor",
            ],
            "interpretation": "Extracted reported N-terminomics ratios; no inferential statistics or candidate ranking performed.",
        },
        "records": target_records,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(target_records)} COL5A1/COL5A2 records to {args.output}")


if __name__ == "__main__":
    main()
