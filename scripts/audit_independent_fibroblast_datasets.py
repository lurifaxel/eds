"""Acquire and audit public fibroblast perturbation datasets for issue #83."""

from __future__ import annotations

import csv
import datetime as dt
import gzip
import hashlib
import json
import tempfile
from pathlib import Path
from urllib.request import urlopen


DATASETS = {
    "GSE241261": {
        "matrix": "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE241nnn/GSE241261/matrix/GSE241261_series_matrix.txt.gz",
        "counts": "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE241nnn/GSE241261/suppl/GSE241261_normalized_counts_with_symbols.csv.gz",
        "delimiter": ",",
        "gene_column": "symbol",
        "sample_title_prefix": False,
        "targets": {"COL5A1": "COL5A1", "COL5A2": "COL5A2"},
    },
    "GSE253089": {
        "matrix": "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE253nnn/GSE253089/matrix/GSE253089_series_matrix.txt.gz",
        "counts": "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE253nnn/GSE253089/suppl/GSE253089_17897R_raw_counts.txt.gz",
        "delimiter": "\t",
        "gene_column": "geneid",
        "sample_title_prefix": True,
        "targets": {
            "ENSG00000130635": "COL5A1",
            "ENSG00000204262": "COL5A2",
        },
    },
}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def retrieval_timestamp(previous_file: dict, checksum: str, now: str) -> str:
    if previous_file.get("sha256") == checksum and previous_file.get("retrieved_utc"):
        return previous_file["retrieved_utc"]
    return now


def download(url: str, destination: Path, replace_existing: bool = False) -> None:
    if destination.exists() and not replace_existing:
        return
    destination.parent.mkdir(parents=True, exist_ok=True)
    with urlopen(url, timeout=120) as response:
        content = response.read()
    with tempfile.NamedTemporaryFile(dir=destination.parent, delete=False) as output:
        temporary = Path(output.name)
        try:
            output.write(content)
            temporary.replace(destination)
        finally:
            temporary.unlink(missing_ok=True)


def parse_series_matrix(path: Path) -> dict[str, dict[str, str]]:
    attributes: dict[str, list[str]] = {}
    with gzip.open(path, "rt", encoding="utf-8", errors="replace", newline="") as source:
        for row in csv.reader(source, delimiter="\t"):
            if row and row[0].startswith("!Sample_"):
                key = row[0]
                occurrence = 2
                while key in attributes:
                    key = f"{row[0]}#{occurrence}"
                    occurrence += 1
                attributes[key] = row[1:]
    accessions = attributes.get("!Sample_geo_accession", [])
    records: dict[str, dict[str, str]] = {}
    for index, accession in enumerate(accessions):
        record = {}
        for key, values in attributes.items():
            if index < len(values):
                record[key.removeprefix("!Sample_")] = values[index]
        records[accession] = record
    return records


def audit_counts(path: Path, delimiter: str, gene_column: str, targets: dict[str, str]) -> dict:
    with gzip.open(path, "rt", encoding="utf-8", errors="replace", newline="") as source:
        rows = csv.DictReader(source, delimiter=delimiter)
        if not rows.fieldnames or gene_column not in rows.fieldnames:
            raise ValueError(f"missing gene column {gene_column!r}")
        metadata_columns = {gene_column, "gene", "geneid", "symbol"}
        sample_columns = [column for column in rows.fieldnames if column not in metadata_columns]
        target_rows = {}
        missing_by_sample = dict.fromkeys(sample_columns, 0)
        gene_count = 0
        for row in rows:
            gene_count += 1
            for sample in sample_columns:
                if row.get(sample, "") == "":
                    missing_by_sample[sample] += 1
            gene_id = row[gene_column]
            target_symbol = targets.get(gene_id)
            if gene_column == "symbol":
                target_symbol = gene_id if gene_id in targets else None
            if target_symbol:
                target_rows[target_symbol] = {
                    "feature_id": gene_id,
                    "nonempty_sample_count": sum(bool(row.get(sample, "")) for sample in sample_columns),
                    "sample_count": len(sample_columns),
                }
    return {
        "gene_rows": gene_count,
        "sample_columns": len(sample_columns),
        "sample_names": sample_columns,
        "target_rows": target_rows,
        "samples_with_missing_values": {name: count for name, count in missing_by_sample.items() if count},
    }


def map_geo_samples(records: dict[str, dict[str, str]], sample_names: list[str], title_prefix: bool = False) -> dict[str, str]:
    mapping = {}
    for accession, record in records.items():
        title = record.get("title", "")
        key = title.split(" ", 1)[0] if title_prefix else title
        if key not in sample_names:
            raise ValueError(f"GEO sample {accession} title {title!r} has no count-matrix column")
        mapping[accession] = key
    if len(set(mapping.values())) != len(sample_names) or set(mapping.values()) != set(sample_names):
        raise ValueError("GEO sample titles and count-matrix columns do not match one-to-one")
    return mapping


def compact_sample_records(records: dict[str, dict[str, str]]) -> dict[str, dict[str, str]]:
    retained = {"title", "source_name_ch1", "treatment_protocol_ch1", "molecule_ch1"}
    return {
        accession: {
            key: value
            for key, value in record.items()
            if key in retained or key.startswith("characteristics_ch1")
        }
        for accession, record in records.items()
    }


def acquire_and_audit(output_dir: Path, manifest_path: Path) -> dict:
    previous = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
    manifest = {
        "audited_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "datasets": {},
    }
    for accession, config in DATASETS.items():
        directory = output_dir / accession
        files = {}
        for name in ("matrix", "counts"):
            url = config[name]
            path = directory / url.rsplit("/", 1)[-1]
            old_file = previous.get("datasets", {}).get(accession, {}).get("files", {}).get(name, {})
            known_local_file = (
                path.exists()
                and old_file.get("sha256")
                and sha256_file(path) == old_file["sha256"]
            )
            if not known_local_file:
                download(url, path, replace_existing=path.exists())
            checksum = sha256_file(path)
            files[name] = {
                "file": path.name,
                "url": url,
                "bytes": path.stat().st_size,
                "sha256": checksum,
                "retrieved_utc": retrieval_timestamp(old_file, checksum, manifest["audited_utc"]),
            }
        matrix_path = directory / files["matrix"]["file"]
        counts_path = directory / files["counts"]["file"]
        samples = parse_series_matrix(matrix_path)
        counts = audit_counts(counts_path, config["delimiter"], config["gene_column"], config["targets"])
        sample_mapping = map_geo_samples(samples, counts["sample_names"], config["sample_title_prefix"])
        manifest["datasets"][accession] = {
            "files": files,
            "geo_sample_count": len(samples),
            "sample_records": compact_sample_records(samples),
            "geo_to_count_column": sample_mapping,
            "counts": counts,
        }
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return manifest


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("data/geo/independent-fibroblast-datasets"))
    parser.add_argument("--manifest", type=Path, default=Path("research/independent-fibroblast-datasets-acquisition.json"))
    args = parser.parse_args()
    result = acquire_and_audit(args.output, args.manifest)
    for accession, dataset in result["datasets"].items():
        counts = dataset["counts"]
        print(f"{accession}: {dataset['geo_sample_count']} GEO samples, {counts['gene_rows']} genes, {counts['sample_columns']} count columns")


if __name__ == "__main__":
    main()
