#!/usr/bin/env python3
"""Summarize directly quantified COL5A1/COL5A2 RNA in GEO GSE282384."""

import argparse
import csv
import gzip
import hashlib
import io
import json
import statistics
import tarfile
import urllib.request
import zipfile
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path


URL = "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE282nnn/GSE282384/suppl/GSE282384_RAW.tar"
PROTEOMICS_URL = "https://static-content.springer.com/esm/art%3A10.1007%2Fs11357-025-01507-x/MediaObjects/11357_2025_1507_MOESM8_ESM.csv"
RUN_TABLES = {
    1: "https://static-content.springer.com/esm/art%3A10.1007%2Fs11357-025-01507-x/MediaObjects/11357_2025_1507_MOESM4_ESM.xlsx",
    2: "https://static-content.springer.com/esm/art%3A10.1007%2Fs11357-025-01507-x/MediaObjects/11357_2025_1507_MOESM5_ESM.xlsx",
    3: "https://static-content.springer.com/esm/art%3A10.1007%2Fs11357-025-01507-x/MediaObjects/11357_2025_1507_MOESM6_ESM.xlsx",
    4: "https://static-content.springer.com/esm/art%3A10.1007%2Fs11357-025-01507-x/MediaObjects/11357_2025_1507_MOESM7_ESM.xlsx",
}
TARGETS = {"ENSG00000130635": "COL5A1", "ENSG00000204262": "COL5A2"}


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def parse_archive(data):
    """Return per-sample Salmon estimates for the two verified Ensembl IDs."""
    rows = []
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:") as archive:
        members = [m for m in archive.getmembers() if m.isfile()]
        if len(members) != 12:
            raise ValueError(f"Expected 12 processed gene-result files, found {len(members)}")
        for member in sorted(members, key=lambda m: m.name):
            condition = classify_filename(member.name)
            stream = archive.extractfile(member)
            if stream is None:
                raise ValueError(f"Unable to read {member.name}")
            text = gzip.decompress(stream.read()).decode("utf-8")
            found = set()
            for row in csv.DictReader(io.StringIO(text), delimiter="\t"):
                gene_id = row["gene_id"]
                if gene_id in TARGETS:
                    if gene_id in found:
                        raise ValueError(f"Duplicate {gene_id} in {member.name}")
                    found.add(gene_id)
                    rows.append({
                        "sample_file": member.name,
                        "substrate": condition[0],
                        "doxorubicin_nM": condition[1],
                        "gene_id": gene_id,
                        "gene_symbol": TARGETS[gene_id],
                        "expected_count": float(row["expected_count"]),
                        "TPM": float(row["TPM"]),
                    })
            if found != set(TARGETS):
                raise ValueError(f"Missing direct target rows in {member.name}: {set(TARGETS)-found}")
    if len(rows) != 24:
        raise ValueError(f"Expected 24 target-sample rows, found {len(rows)}")
    return rows


def classify_filename(name):
    if "_P_100_" in name:
        return ("plastic", 100)
    if "_2KP_100_" in name:
        return ("2_kPa", 100)
    if "_P250_" in name:
        return ("plastic", 250)
    if "_2KP_250_" in name:
        return ("2_kPa", 250)
    raise ValueError(f"Unrecognized sample condition in filename: {name}")


def summarize(rows):
    grouped = {}
    for row in rows:
        key = (row["gene_symbol"], row["substrate"], row["doxorubicin_nM"])
        grouped.setdefault(key, []).append(row)
    output = []
    expected = {(gene, substrate, dose) for gene in TARGETS.values()
                for substrate in ("plastic", "2_kPa") for dose in (100, 250)}
    if set(grouped) != expected or any(len(values) != 3 for values in grouped.values()):
        raise ValueError("Expected three samples per gene, substrate, and dose condition")
    for key in sorted(grouped):
        values = grouped[key]
        output.append({
            "gene_symbol": key[0], "substrate": key[1], "doxorubicin_nM": key[2],
            "n": len(values),
            "expected_count_values": [v["expected_count"] for v in values],
            "mean_expected_count": statistics.mean(v["expected_count"] for v in values),
            "TPM_values": [v["TPM"] for v in values],
            "mean_TPM": statistics.mean(v["TPM"] for v in values),
        })
    return output


def parse_proteomics(data):
    """Extract the published combined MetaVolcano rows for both collagen V genes."""
    reader = csv.DictReader(io.StringIO(data.decode("utf-8")))
    if not {"Proteins", "metap", "metafc", "adjp"}.issubset(reader.fieldnames or []):
        raise ValueError("Unexpected MetaVolcano supplementary table columns")
    rows = {row["Proteins"]: row for row in reader if row["Proteins"] in TARGETS.values()}
    if set(rows) != set(TARGETS.values()):
        raise ValueError(f"Missing direct proteomics targets: {set(TARGETS.values())-set(rows)}")
    return [{
        "gene_symbol": gene,
        "meta_p_value": float(rows[gene]["metap"]),
        "mean_metafc": float(rows[gene]["metafc"]),
        "adjusted_p_value": float(rows[gene]["adjp"]),
    } for gene in sorted(rows)]


def parse_run_table(data, experiment):
    """Extract direct collagen V rows from one publisher XLSX MS result table."""
    ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
          "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
          "p": "http://schemas.openxmlformats.org/package/2006/relationships"}
    with zipfile.ZipFile(io.BytesIO(data)) as book:
        workbook = ET.fromstring(book.read("xl/workbook.xml"))
        relationships = ET.fromstring(book.read("xl/_rels/workbook.xml.rels"))
        rels = {item.attrib["Id"]: item.attrib["Target"] for item in relationships}
        shared = []
        if "xl/sharedStrings.xml" in book.namelist():
            root = ET.fromstring(book.read("xl/sharedStrings.xml"))
            shared = ["".join(node.text or "" for node in item.findall(".//m:t", ns))
                      for item in root.findall("m:si", ns)]
        results = []
        for sheet in workbook.findall("m:sheets/m:sheet", ns):
            target = rels[sheet.attrib["{" + ns["r"] + "}id"]]
            target = target if target.startswith("xl/") else "xl/" + target
            root = ET.fromstring(book.read(target))
            table_rows = root.findall(".//m:sheetData/m:row", ns)
            header_index = None
            for index, row in enumerate(table_rows):
                values = [cell_value(cell, shared, ns) for cell in row.findall("m:c", ns)]
                if "Genes" in values and "AVG Log2 Ratio" in values:
                    header_index = index
                    headers = values
                    break
            if header_index is None:
                continue
            for row in table_rows[header_index + 1:]:
                values = [cell_value(cell, shared, ns) for cell in row.findall("m:c", ns)]
                record = dict(zip(headers, values))
                if record.get("Genes") in TARGETS.values():
                    q_key = next((key for key in record if key.casefold() == "qvalue"), None)
                    p_key = next((key for key in record if key.casefold() == "pvalue"), None)
                    results.append({
                        "experiment": experiment,
                        "gene_symbol": record["Genes"],
                        "avg_log2_ratio_plastic_vs_2kPa": float(record["AVG Log2 Ratio"]),
                        "adjusted_p_value": float(record[q_key]) if q_key and record[q_key] else None,
                        "p_value": float(record[p_key]) if p_key and record[p_key] else None,
                        "source_sheet": sheet.attrib["name"],
                    })
        if not results:
            raise ValueError(f"No direct collagen V rows found in MS experiment {experiment} table")
        return results


def cell_value(cell, shared, ns):
    value = cell.find("m:v", ns)
    if value is None:
        return ""
    text = value.text or ""
    if cell.attrib.get("t") == "s":
        return shared[int(text)]
    return text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=Path("data/geo/GSE282384"))
    parser.add_argument("--output", type=Path, default=Path("research/gse282384-collagen-v-audit.json"))
    args = parser.parse_args()
    args.data_dir.mkdir(parents=True, exist_ok=True)
    archive_path = args.data_dir / "GSE282384_RAW.tar"
    if not archive_path.exists():
        temporary = archive_path.with_suffix(".tar.tmp")
        with urllib.request.urlopen(URL, timeout=60) as response, temporary.open("wb") as target:
            while chunk := response.read(1024 * 1024):
                target.write(chunk)
        temporary.replace(archive_path)
    data = archive_path.read_bytes()
    rows = parse_archive(data)
    with urllib.request.urlopen(PROTEOMICS_URL, timeout=60) as response:
        proteomics_data = response.read()
    run_specific = []
    run_hashes = {}
    for experiment, url in RUN_TABLES.items():
        with urllib.request.urlopen(url, timeout=60) as response:
            run_data = response.read()
        run_hashes[str(experiment)] = sha256(run_data)
        run_specific.extend(parse_run_table(run_data, experiment))
    result = {
        "dataset": "GSE282384",
        "source_url": URL,
        "retrieved_utc": datetime.fromtimestamp(archive_path.stat().st_mtime, timezone.utc).isoformat(),
        "archive_bytes": len(data), "archive_sha256": sha256(data),
        "method": "Descriptive Salmon expected counts and TPM; no inferential model or cross-condition test",
        "gene_id_mapping": TARGETS,
        "results": summarize(rows),
        "proteomics": {
            "source_url": PROTEOMICS_URL,
            "supplementary_bytes": len(proteomics_data),
            "supplementary_sha256": sha256(proteomics_data),
            "run_table_sha256": run_hashes,
            "comparison": "Doxorubicin-induced senescent IMR-90 pulmonary fibroblasts on plastic versus 2 kPa; soluble secretome DIA-MS, four experiments combined",
            "meta_method": "MetaFC is the mean of per-experiment log2 fold changes; Fisher-combined P values do not encode direction.",
            "results": parse_proteomics(proteomics_data),
            "run_specific": run_specific,
            "limitations": [
                "Integrated across four heterogeneous experiments with differing instruments, software, sample sizes, normalization, and tests.",
                "COL5A1 changes direction between experiments.",
                "Supplementary files are read in memory and not redistributed.",
            ],
        },
        "limitations": [
            "All GEO RNA-seq samples received doxorubicin; no untreated control is included.",
            "Substrate comparisons must be stratified by doxorubicin dose.",
            "Three libraries per condition do not establish three independent donors.",
            "The experiment uses IMR-90 pulmonary fibroblasts, not genotype-defined cEDS cells.",
            "RNA abundance does not measure secreted, assembled, or functional collagen V.",
        ],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary = args.output.with_suffix(args.output.suffix + ".tmp")
    temporary.write_text(json.dumps(result, indent=2) + "\n")
    temporary.replace(args.output)
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
