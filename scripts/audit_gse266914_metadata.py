#!/usr/bin/env python3
"""Audit GSE266914 sample/count provenance and stop when contrasts cannot be mapped."""
import argparse
import csv
import datetime
import gzip
import hashlib
import io
import json
import re
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

GEO = "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi"
SERIES = "GSE266914"
COUNT_URL = ("https://ftp.ncbi.nlm.nih.gov/geo/series/GSE266nnn/GSE266914/suppl/"
             "GSE266914_gene_expected_count.annot_WTKOonly.txt.gz")
EXPECTED_SAMPLES = ("GSM8256429", "GSM8256430", "GSM8256431", "GSM8256432")
PANEL = ("Itgb1", "Mmp14", "Col5a1", "Col5a2", "Col1a1", "Col1a2",
         "Tgfb1", "Jun", "Mapk8", "Mapk9", "Casp3", "Bax", "Bbc3", "Ddit3")
COUNT_COLUMNS = ("gene_id", "entrezgene_id", "external_gene_name", "description")


def fetch(url):
    with urlopen(url, timeout=60) as response:
        return response.read()


def geo_url(accession, target):
    return f"{GEO}?" + urlencode({"acc": accession, "targ": target, "view": "full", "form": "text"})


def parse_soft(content):
    records, current, in_table = [], None, False
    for line in content.decode("utf-8", errors="replace").splitlines():
        if line.startswith("^SERIES = ") or line.startswith("^SAMPLE = "):
            if current:
                records.append(current)
            current = {"accession": line.split("=", 1)[1].strip(), "fields": {}}
            in_table = False
        elif current and line.endswith("_table_begin"):
            in_table = True
        elif current and line.endswith("_table_end"):
            in_table = False
        elif current and line.startswith("!") and not in_table:
            key, _, value = line[1:].partition(" = ")
            current["fields"].setdefault(key, []).append(value)
    if current:
        records.append(current)
    if not records:
        raise ValueError("GEO response contains no series or sample records")
    return records


def parse_count_header(compressed):
    with gzip.GzipFile(fileobj=io.BytesIO(compressed), mode="rb") as stream:
        reader = csv.reader(io.TextIOWrapper(stream, encoding="utf-8"), delimiter="\t")
        header = next(reader)
        rows = list(reader)
    if not set(COUNT_COLUMNS).issubset(header):
        raise ValueError("Expected annotated RSEM count columns are absent")
    indexes = {name: header.index(name) for name in COUNT_COLUMNS}
    names = {row[indexes["external_gene_name"]] for row in rows if len(row) == len(header)}
    return header, len(rows), names


def audit(series_records, samples, count_bytes):
    series = next((r for r in series_records if r["accession"] == SERIES), None)
    if series is None:
        raise ValueError("GEO series record is missing")
    by_id = {r["accession"]: r for r in samples}
    if set(by_id) != set(EXPECTED_SAMPLES):
        raise ValueError("GEO sample accession set does not match the prespecified four samples")
    header, row_count, gene_names = parse_count_header(count_bytes)
    sample_map, durations = [], set()
    for sample in EXPECTED_SAMPLES:
        fields = by_id[sample]["fields"]
        characteristics = fields.get("Sample_characteristics_ch1", [])
        genotype = next((x.split(":", 1)[1].strip() for x in characteristics if x.startswith("genotype:")), "")
        protocol = " ".join(fields.get("Sample_treatment_protocol_ch1", []))
        duration = "24h" if "24 hours" in protocol else "unreported"
        durations.add(duration)
        relations = fields.get("Sample_relation", [])
        biosample = next((re.search(r"SAMN\d+", value).group(0) for value in relations
                          if re.search(r"SAMN\d+", value)), "")
        sra_experiment = next((re.search(r"SRX\d+", value).group(0) for value in relations
                               if re.search(r"SRX\d+", value)), "")
        sample_map.append({"gsm": sample, "title": fields.get("Sample_title", [""])[0],
                           "genotype": genotype, "duration_in_gsm_record": duration,
                           "cell_type": fields.get("Sample_source_name_ch1", [""])[0],
                           "platform": fields.get("Sample_platform_id", [""])[0],
                           "biosample": biosample, "sra_experiment": sra_experiment})
    count_columns = header[len(COUNT_COLUMNS):]
    gsm_set = set(EXPECTED_SAMPLES)
    column_mapping = {column: column.removeprefix("Sample_") for column in count_columns}
    mapping_verified = len(count_columns) == 4 and set(column_mapping.values()) == gsm_set
    target_coverage = {gene: gene in gene_names for gene in PANEL}
    return {
        "series_overall_design": series["fields"].get("Series_overall_design", [""])[0],
        "samples": sample_map,
        "count_columns": count_columns,
        "count_column_to_gsm": column_mapping if mapping_verified else None,
        "count_column_mapping_verified": mapping_verified,
        "count_data_description": "RSEM expected gene counts; GRCm38/mm10; annotated gene symbols",
        "gene_row_count": row_count,
        "prespecified_gene_panel": PANEL,
        "target_coverage": target_coverage,
        "duration_labels_in_sample_records": sorted(durations),
        "decision": "STOP: count columns cannot be mapped to GSM genotype labels" if not mapping_verified else "READY",
    }


def run(output):
    series_url, samples_url = geo_url(SERIES, "self"), geo_url(SERIES, "gsm")
    series_bytes, samples_bytes, count_bytes = fetch(series_url), fetch(samples_url), fetch(COUNT_URL)
    series_records, sample_records = parse_soft(series_bytes), parse_soft(samples_bytes)
    result = audit(series_records, sample_records, count_bytes)
    output.mkdir(parents=True, exist_ok=True)
    manifest = {"retrieved_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                "sources": [{"url": url, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}
                            for url, data in ((series_url, series_bytes), (samples_url, samples_bytes),
                                              (COUNT_URL, count_bytes))],
                "note": "The processed count file was inspected in memory. No count values were exported."}
    (output / "audit.json").write_text(json.dumps({"manifest": manifest, "audit": result}, indent=2) + "\n")
    with (output / "sample-map.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(result["samples"][0]), lineterminator="\n")
        writer.writeheader(); writer.writerows(result["samples"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("research/issue-140-results"))
    args = parser.parse_args()
    run(args.output)


if __name__ == "__main__":
    main()
