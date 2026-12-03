#!/usr/bin/env python3
"""Acquire public GEO inputs and summarize prespecified miR-29 target genes."""
import argparse
import csv
import datetime as dt
import gzip
import hashlib
import json
import math
from pathlib import Path
import re
import tempfile
from urllib.request import urlopen

PANEL = (
    "COL5A1", "COL5A2", "COL1A1", "COL1A2", "COL3A1", "COL4A1",
    "COL4A2", "FN1", "ACTA2", "CTGF",
)
SAMPLES_42613 = ("GSM1045801", "GSM1045802", "GSM1045803", "GSM1045804")
PLATFORM_URLS = {
    "GPL6480": "https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPL6nnn/GPL6480/annot/GPL6480.annot.gz",
    "GPL6244": "https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPL6nnn/GPL6244/annot/GPL6244.annot.gz",
}
SERIES_MATRIX_URL = "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE18nnn/GSE18651/matrix/GSE18651_series_matrix.txt.gz"


def sha256_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def acquire(name, url, data_dir, previous_record=None):
    """Use a local snapshot or download it atomically, then return provenance."""
    path = data_dir / name
    downloaded = False
    retrieved_utc = None
    if not path.exists():
        data_dir.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=data_dir, delete=False) as output:
            temporary = Path(output.name)
            try:
                with urlopen(url, timeout=120) as response:
                    while True:
                        block = response.read(1024 * 1024)
                        if not block:
                            break
                        output.write(block)
                output.flush()
                temporary.replace(path)
                downloaded = True
            finally:
                temporary.unlink(missing_ok=True)
    digest = sha256_file(path)
    if downloaded:
        retrieved_utc = dt.datetime.now(dt.timezone.utc).isoformat()
    elif previous_record and previous_record.get("sha256") == digest:
        retrieved_utc = previous_record.get("retrieved_utc")
    return {
        "file": str(path),
        "url": url,
        "bytes": path.stat().st_size,
        "sha256": digest,
        "retrieved_utc": retrieved_utc,
        "local_file_mtime_utc": dt.datetime.fromtimestamp(
            path.stat().st_mtime, dt.timezone.utc
        ).isoformat(),
    }


def acquire_inputs(data_dir, previous_inputs=None):
    previous_inputs = previous_inputs or {}
    records = {}
    series_url = (
        "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?"
        "acc=GSE42613&targ=self&form=text&view=full"
    )
    records["GSE42613_series"] = acquire(
        "GSE42613_series.soft", series_url, data_dir,
        previous_inputs.get("GSE42613_series"),
    )
    for sample in SAMPLES_42613:
        url = (
            "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?"
            f"acc={sample}&targ=self&form=text&view=full"
        )
        records[sample] = acquire(
            f"{sample}.soft", url, data_dir, previous_inputs.get(sample)
        )
    records["GSE18651_matrix"] = acquire(
        "GSE18651_series_matrix.txt.gz", SERIES_MATRIX_URL, data_dir,
        previous_inputs.get("GSE18651_matrix"),
    )
    for platform, url in PLATFORM_URLS.items():
        records[platform] = acquire(
            f"{platform}.annot.gz", url, data_dir, previous_inputs.get(platform)
        )
    return records


def read_platform(path):
    """Return exact, unambiguous platform probe-to-symbol mappings."""
    opener = gzip.open if str(path).endswith(".gz") else open
    with opener(path, "rt", encoding="utf-8", errors="replace", newline="") as stream:
        reader = csv.reader(stream, delimiter="\t")
        for row in reader:
            if row and row[0] == "ID" and "Gene symbol" in row:
                header = row
                break
        else:
            raise ValueError(f"annotation header not found: {path}")
        indexes = {name: index for index, name in enumerate(header)}
        result = {}
        for row in reader:
            if len(row) <= indexes["Gene symbol"]:
                continue
            probe = row[indexes["ID"]].strip()
            symbol = row[indexes["Gene symbol"]].strip()
            result[probe] = symbol
    return result


def parse_soft_sample(path):
    """Read GEO sample metadata and its two-column processed table."""
    metadata = {}
    table = {}
    inside = False
    with path.open("rt", encoding="utf-8", errors="replace") as stream:
        for line in stream:
            line = line.rstrip("\r\n")
            if line == "!sample_table_begin":
                inside = True
                header = [value.strip('"') for value in next(stream).rstrip("\r\n").split("\t")]
                if header != ["ID_REF", "VALUE"]:
                    raise ValueError(f"unexpected GEO sample table header in {path}")
                continue
            if inside:
                if line == "!sample_table_end":
                    break
                fields = line.split("\t")
                if len(fields) == 2:
                    table[fields[0]] = float(fields[1])
                continue
            if line.startswith("!Sample_") and " = " in line:
                key, value = line.split(" = ", 1)
                metadata[key.removeprefix("!Sample_")] = value
    if not table:
        raise ValueError(f"processed sample table not found: {path}")
    return metadata, table


def summarize_42613(samples, platform):
    cell_lines = {}
    for sample_id, (metadata, table) in samples.items():
        title = metadata.get("title", "")
        match = re.search(r"cellline(\d+)", title, re.IGNORECASE)
        if not match:
            raise ValueError(f"cannot identify cell line from {sample_id}: {title}")
        if metadata.get("channel_count") != "2":
            raise ValueError(f"expected paired two-color array for {sample_id}")
        if "miR-29b transfected" not in metadata.get("source_name_ch1", ""):
            raise ValueError(f"unexpected treatment channel for {sample_id}")
        if "Negative control" not in metadata.get("source_name_ch2", ""):
            raise ValueError(f"unexpected control channel for {sample_id}")
        if metadata.get("data_row_count") != "10963" or len(table) != 10963:
            raise ValueError(f"unexpected processed probe count for {sample_id}")
        cell_line = match.group(1)
        cell_lines.setdefault(cell_line, []).append((sample_id, table))

    probes_by_gene = {gene: [] for gene in PANEL}
    for probe, gene in platform.items():
        if gene in probes_by_gene:
            probes_by_gene[gene].append(probe)

    probe_results = []
    for gene in PANEL:
        for probe in sorted(probes_by_gene[gene]):
            line_values = {}
            for cell_line, entries in sorted(cell_lines.items()):
                values = [table[probe] for _, table in entries if probe in table]
                if values:
                    line_values[cell_line] = sum(values) / len(values)
            probe_results.append({
                "gene": gene,
                "probe_id": probe,
                "status": "measured" if line_values else "not_in_processed_sample_tables",
                "technical_sample_values_by_cell_line": {
                    cell_line: [table[probe] for _, table in entries if probe in table]
                    for cell_line, entries in sorted(cell_lines.items())
                    if any(probe in table for _, table in entries)
                },
                "cell_line_mean_log2_ratios": line_values,
                "mean_across_cell_lines": (
                    sum(line_values.values()) / len(line_values) if line_values else None
                ),
            })
    return {
        "platform": "GPL6480",
        "contrast": "miR-29b mimic (Cy5) versus negative control (Cy3)",
        "scale": "GEO processed log2 Cy5/Cy3 ratios",
        "biological_units": "three neonatal dermal fibroblast cell lines",
        "technical_replicates_collapsed": {
            cell_line: [sample_id for sample_id, _ in entries]
            for cell_line, entries in sorted(cell_lines.items())
        },
        "probe_results": probe_results,
        "platform_annotated_probe_counts": {
            gene: len(probes_by_gene[gene]) for gene in PANEL
        },
        "processed_probe_counts": {
            gene: sum(result["gene"] == gene and result["status"] == "measured"
                      for result in probe_results)
            for gene in PANEL
        },
    }


def parse_series_matrix(path):
    """Read GEO sample metadata and processed rows from a series matrix."""
    metadata = {}
    with gzip.open(path, "rt", encoding="utf-8", errors="replace", newline="") as stream:
        lines = []
        for line in stream:
            if line.startswith("!series_matrix_table_begin"):
                header = [value.strip('"') for value in next(stream).rstrip("\r\n").split("\t")]
                break
            if line.startswith("!Sample_"):
                fields = line.rstrip("\r\n").split("\t")
                key = fields[0].removeprefix("!Sample_")
                metadata[key] = [value.strip('"') for value in fields[1:]]
        else:
            raise ValueError(f"series matrix table not found: {path}")
        reader = csv.reader(stream, delimiter="\t")
        for row in reader:
            if not row or row[0].startswith("!"):
                break
            if len(row) == len(header):
                lines.append((row[0], [float(value) for value in row[1:]]))
    return header, metadata, dict(lines)


def mean(values):
    return sum(values) / len(values) if values else None


def sample_sd(values):
    if len(values) < 2:
        return None
    center = mean(values)
    return math.sqrt(sum((value - center) ** 2 for value in values) / (len(values) - 1))


def summarize_18651(matrix_path, platform):
    header, metadata, rows = parse_series_matrix(matrix_path)
    sample_ids = header[1:]
    titles = dict(zip(sample_ids, metadata.get("title", [])))
    platform_ids = set(metadata.get("platform_id", []))
    if platform_ids != {"GPL6244"}:
        raise ValueError(f"unexpected platform IDs: {platform_ids}")
    groups = {"control": [], "KD50": [], "KD100": []}
    for sample_id in sample_ids:
        title = titles.get(sample_id, "")
        if "SCR" in title:
            groups["control"].append(sample_id)
        elif "KD(50nM)" in title:
            groups["KD50"].append(sample_id)
        elif "KD(100nM)" in title:
            groups["KD100"].append(sample_id)
        else:
            raise ValueError(f"cannot classify sample {sample_id}: {title}")
    if {group: len(ids) for group, ids in groups.items()} != {
        "control": 3, "KD50": 3, "KD100": 3
    }:
        raise ValueError("unexpected GSE18651 replicate counts")

    probes_by_gene = {gene: [] for gene in PANEL}
    for probe, gene in platform.items():
        if gene in probes_by_gene:
            probes_by_gene[gene].append(probe)

    probe_results = []
    for gene in PANEL:
        for probe in sorted(probes_by_gene[gene]):
            values = rows.get(probe)
            if values is None:
                continue
            by_group = {
                group: [values[sample_ids.index(sample_id)] for sample_id in ids]
                for group, ids in groups.items()
            }
            summaries = {
                group: {"sample_values_log2_rma": group_values,
                        "mean": mean(group_values), "sd": sample_sd(group_values),
                        "n_cultures": len(group_values)}
                for group, group_values in by_group.items()
            }
            probe_results.append({
                "gene": gene,
                "probe_id": probe,
                "status": "measured",
                "groups": summaries,
                "mean_difference_vs_control": {
                    group: mean(by_group[group]) - mean(by_group["control"])
                    for group in ("KD50", "KD100")
                },
            })
    return {
        "platform": "GPL6244",
        "contrast": "miR-29 LNA knockdown versus 100 nM scrambled control",
        "scale": "GEO Expression Console RMA log2 expression values",
        "cell_context": "IMR-90 human fetal lung fibroblast line",
        "biological_units": "three cultures per group from one cell line; not independent donors",
        "groups": {group: {"sample_ids": ids, "titles": [titles[s] for s in ids]}
                   for group, ids in groups.items()},
        "platform_annotated_probe_counts": {
            gene: len(probes_by_gene[gene]) for gene in PANEL
        },
        "processed_probe_counts": {
            gene: sum(result["gene"] == gene for result in probe_results)
            for gene in PANEL
        },
        "probe_results": probe_results,
    }


def run(data_dir, output_dir):
    manifest_path = output_dir / "mir29-dataset-crosscheck-inputs.json"
    previous_inputs = {}
    if manifest_path.exists():
        try:
            previous_inputs = json.loads(manifest_path.read_text(encoding="utf-8"))
            previous_inputs = previous_inputs.get("inputs", {})
        except (OSError, json.JSONDecodeError):
            previous_inputs = {}
    inputs = acquire_inputs(data_dir, previous_inputs)
    platform_6480 = read_platform(data_dir / "GPL6480.annot.gz")
    platform_6244 = read_platform(data_dir / "GPL6244.annot.gz")
    samples = {
        sample: parse_soft_sample(data_dir / f"{sample}.soft")
        for sample in SAMPLES_42613
    }
    results = {
        "analysis_date_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "plan": "research/mir29-dataset-crosscheck-plan.md",
        "panel": list(PANEL),
        "input_manifest": "research/mir29-dataset-crosscheck-inputs.json",
        "datasets": {
            "GSE42613": summarize_42613(samples, platform_6480),
            "GSE18651": summarize_18651(
                data_dir / "GSE18651_series_matrix.txt.gz", platform_6244
            ),
        },
        "limitations": [
            "Neither dataset contains cEDS cells.",
            "The GEO measurements are RNA, not functional collagen protein or matrix assays.",
            "GSE42613 has three cell lines and one technical duplicate.",
            "GSE18651 cultures come from one fetal lung fibroblast line.",
            "The analysis is descriptive and does not provide inferential or donor-level conclusions.",
        ],
    }
    output_dir.mkdir(parents=True, exist_ok=True)
    write_json_atomic(output_dir / "mir29-dataset-crosscheck-inputs.json", {
        "retrieval_policy": "Local snapshots are reused; missing files are retrieved from the recorded URL.",
        "inputs": inputs,
    })
    write_json_atomic(output_dir / "mir29-dataset-crosscheck-results.json", results)
    return results


def write_json_atomic(path, value):
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                     delete=False) as stream:
        temporary = Path(stream.name)
        try:
            json.dump(value, stream, indent=2, sort_keys=True)
            stream.write("\n")
            stream.flush()
            temporary.replace(path)
        finally:
            temporary.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=Path("data/geo"))
    parser.add_argument("--output-dir", type=Path, default=Path("research"))
    args = parser.parse_args()
    run(args.data_dir, args.output_dir)
    print(f"Wrote miR-29 dataset results to {args.output_dir}")


if __name__ == "__main__":
    main()
