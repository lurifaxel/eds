#!/usr/bin/env python3
"""Acquire and validate the public GSE167128 processed files."""

import argparse
import csv
import datetime as dt
import gzip
import hashlib
import io
import json
from pathlib import Path
import tempfile
from urllib.request import urlopen


BASE_URL = "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE167nnn/GSE167128/suppl/"
FILES = (
    "GSE167128_demultiplexed_sample_data.txt.gz",
    "GSE167128_demultiplexed_mapped_counts.csv.gz",
)


def sha256_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def iter_count_rows(reader, field_count):
    """Repair the GEO file's single-field/continuation-row line break."""
    rows = iter(reader)
    for row in rows:
        repaired = 0
        if len(row) == 1:
            continuation = next(rows, None)
            if continuation is None or len(continuation) != field_count or continuation[0] != "":
                raise ValueError("malformed count row cannot be reconciled")
            row = [row[0], *continuation[1:]]
            repaired = 1
        if len(row) != field_count:
            raise ValueError("count row has the wrong number of fields")
        yield row, repaired


def validate_files(metadata_path, counts_path):
    """Check sample identity and count-matrix structure without loading it all."""
    with gzip.open(metadata_path, "rt", encoding="latin1", newline="") as source:
        metadata_reader = csv.DictReader(source, delimiter="\t")
        required = {"sampleID_demultiplexed", "cellType", "condition", "experiment", "totalCounts"}
        if not required.issubset(metadata_reader.fieldnames or []):
            raise ValueError("sample metadata lack required columns")
        sample_ids = []
        for row in metadata_reader:
            sample_ids.append(row["sampleID_demultiplexed"])

    if not sample_ids or len(sample_ids) != len(set(sample_ids)):
        raise ValueError("metadata sample identifiers are empty or duplicated")

    with gzip.open(counts_path, "rt", encoding="utf-8", newline="") as source:
        reader = csv.reader(source)
        header = next(reader, None)
        if not header or header[0] != "gene_id_ENSEMBL":
            raise ValueError("count matrix has an unexpected first column")
        if len(header[1:]) != len(set(header[1:])):
            raise ValueError("count matrix has duplicated sample identifiers")
        if set(header[1:]) != set(sample_ids):
            raise ValueError("metadata and count matrix sample identifiers do not match")
        gene_ids = set()
        row_count = 0
        repairs = 0
        for row, repair_count in iter_count_rows(reader, len(header)):
            repairs += repair_count
            if row[0] in gene_ids:
                raise ValueError(f"duplicated gene identifier: {row[0]}")
            gene_ids.add(row[0])
            try:
                if any(int(value) < 0 for value in row[1:]):
                    raise ValueError("negative count detected")
            except ValueError as error:
                raise ValueError(f"non-integer or negative count in row {row_count + 2}") from error
            row_count += 1

    if row_count == 0:
        raise ValueError("count matrix contains no genes")
    return {"samples": len(sample_ids), "genes": row_count, "repaired_split_rows": repairs}


def write_analysis_counts(source_path, target_path):
    """Write a normalized CSV while repairing malformed physical line breaks."""
    target_path.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(source_path, "rt", encoding="utf-8", newline="") as source:
        reader = csv.reader(source)
        header = next(reader)
        with tempfile.NamedTemporaryFile(dir=target_path.parent, delete=False) as temporary:
            temporary_path = Path(temporary.name)
        try:
            with temporary_path.open("wb") as raw_output:
                with gzip.GzipFile(fileobj=raw_output, mode="wb", filename="", mtime=0) as compressed:
                    with io.TextIOWrapper(compressed, encoding="utf-8", newline="") as output:
                        writer = csv.writer(output, lineterminator="\n")
                        writer.writerow(header)
                        repairs = 0
                        for row, repair_count in iter_count_rows(reader, len(header)):
                            writer.writerow(row)
                            repairs += repair_count
            temporary_path.replace(target_path)
        finally:
            temporary_path.unlink(missing_ok=True)
    return repairs


def acquire(output_dir, manifest_path):
    output_dir.mkdir(parents=True, exist_ok=True)
    old_manifest_path = output_dir / "manifest.json"
    old_manifest = {}
    if old_manifest_path.exists():
        previous_manifest = json.loads(old_manifest_path.read_text())
        previous_files = previous_manifest.get("files", []) if isinstance(previous_manifest, dict) else previous_manifest
        old_manifest = {entry["file"]: entry for entry in previous_files}

    records = []
    for filename in FILES:
        destination = output_dir / filename
        url = BASE_URL + filename
        if not destination.exists():
            with urlopen(url, timeout=120) as response:
                content = response.read()
            with tempfile.NamedTemporaryFile(dir=output_dir, delete=False) as temporary:
                temporary_path = Path(temporary.name)
                try:
                    temporary.write(content)
                    temporary.replace(destination)
                finally:
                    temporary_path.unlink(missing_ok=True)
        checksum = sha256_file(destination)
        previous = old_manifest.get(filename, {})
        retrieved = previous.get("retrieved_utc") if previous.get("sha256") == checksum else None
        records.append({
            "accession": "GSE167128",
            "file": filename,
            "url": url,
            "bytes": destination.stat().st_size,
            "sha256": checksum,
            "retrieved_utc": retrieved or dt.datetime.now(dt.timezone.utc).isoformat(),
        })

    summary = validate_files(output_dir / FILES[0], output_dir / FILES[1])
    analysis_path = output_dir / "GSE167128_analysis_counts.csv.gz"
    repairs = write_analysis_counts(output_dir / FILES[1], analysis_path)
    if repairs != summary["repaired_split_rows"]:
        raise ValueError("analysis-count repair count does not match validation")
    derived = {
        "file": analysis_path.name,
        "bytes": analysis_path.stat().st_size,
        "sha256": sha256_file(analysis_path),
        "derived_from": FILES[1],
        "transformation": f"CSV reserialization; repaired {repairs} split physical row(s)",
    }
    manifest = {"accession": "GSE167128", "validation": summary, "files": records, "derived_files": [derived]}
    for destination in (old_manifest_path, manifest_path):
        destination.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=destination.parent, delete=False) as output:
            temporary_path = Path(output.name)
            try:
                json.dump(manifest, output, indent=2)
                output.write("\n")
                output.flush()
                temporary_path.replace(destination)
            finally:
                temporary_path.unlink(missing_ok=True)
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("data/geo/GSE167128"))
    parser.add_argument("--manifest", type=Path, default=Path("research/gse167128-acquisition.json"))
    args = parser.parse_args()
    manifest = acquire(args.output, args.manifest)
    print(f"Validated {manifest['validation']['samples']} samples and {manifest['validation']['genes']} genes")


if __name__ == "__main__":
    main()
