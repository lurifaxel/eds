#!/usr/bin/env python3
"""Fetch GEO processed array tables and summarize a prespecified collagen/hypoxia panel."""
import argparse
import csv
import hashlib
import io
import json
import statistics
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

BASE = "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi"
STUDIES = {
    "GSE194296": {
        "platform": "GPL21185", "samples": [f"GSM{x}" for x in range(5832755, 5832761)],
        "oxygen": {"GSM5832755": "control", "GSM5832756": "control", "GSM5832757": "control",
                   "GSM5832758": "hypoxia", "GSM5832759": "hypoxia", "GSM5832760": "hypoxia"},
        "scale": "GEO sample table VALUE; GeneSpring quantile-normalized signal intensity",
    },
    "GSE60580": {
        "platform": "GPL13693", "samples": [f"GSM{x}" for x in range(1482841, 1482853)],
        "oxygen": {**{f"GSM{x}": "2%" for x in range(1482841, 1482847)},
                   **{f"GSM{x}": "19%" for x in range(1482847, 1482853)}},
        "scale": "GEO sample table VALUE; log2 normalized intensity",
    },
}
PANEL = ("COL5A1", "COL5A2", "COL1A1", "COL1A2", "COL3A1", "HIF1A", "VEGFA", "SLC2A1", "LDHA")


def geo_text(accession, target):
    params = urlencode({"acc": accession, "targ": target, "view": "full", "form": "text"})
    url = f"{BASE}?{params}"
    with urlopen(url, timeout=60) as response:
        return response.read()


def table_rows(content, record_prefix):
    """Return metadata and tabular values from a GEO SOFT record."""
    text = content.decode("utf-8", errors="replace")
    metadata, rows, header, in_table = {}, [], None, False
    for line in text.splitlines():
        if line.startswith(record_prefix):
            metadata["record_accession"] = line.split("=", 1)[1].strip()
        elif line.endswith("_table_begin"):
            in_table = True
        elif line.endswith("_table_end"):
            in_table = False
        elif line.startswith("!Sample_") or line.startswith("!Platform_"):
            key, _, value = line[1:].partition(" = ")
            metadata.setdefault(key, []).append(value)
        elif in_table:
            cells = line.split("\t")
            if header is None:
                header = cells
            elif len(cells) == len(header):
                rows.append(dict(zip(header, cells)))
    if not metadata.get("record_accession") or not rows:
        raise ValueError(f"GEO record missing expected metadata or table: {record_prefix}")
    return metadata, rows


def annotation_map(content, platform, panel=PANEL):
    _, rows = table_rows(content, "^PLATFORM =")
    symbols = "GENE_SYMBOL" if platform == "GPL13693" else "GENE_SYMBOL"
    mapping = {}
    for row in rows:
        symbol = row.get(symbols, "").strip()
        if symbol in panel:
            mapping.setdefault(symbol, []).append(row.get("ID", ""))
    return mapping


def sample_metadata(sample_id, metadata):
    return {
        "sample": sample_id,
        "title": metadata.get("Sample_title", [""])[0],
        "source": metadata.get("Sample_source_name_ch1", [""])[0],
        "characteristics": metadata.get("Sample_characteristics_ch1", []),
    }


def parse_value_table(rows, probes):
    output = {}
    for row in rows:
        probe = row.get("ID_REF") or row.get("ID")
        if probe in probes:
            raw = row.get("VALUE")
            if raw in (None, "", "null", "NA"):
                continue
            output[probe] = float(raw)
    return output


def summarize(study, samples, annotations):
    result, metadata_rows = [], []
    for sample_id, (metadata, table) in samples.items():
        info = sample_metadata(sample_id, metadata)
        metadata_rows.append(info)
        values = parse_value_table(table, {p for ids in annotations.values() for p in ids})
        result.append((sample_id, info, values))
    groups = {}
    for sample_id, _, values in result:
        condition = STUDIES[study]["oxygen"][sample_id]
        if study == "GSE60580":
            title = samples[sample_id][0].get("Sample_title", [""])[0].lower()
            fgf = "plusfgf2" in title
            group = (condition, "plus_FGF2" if fgf else "no_FGF2")
        else:
            group = (condition, "")
        groups.setdefault(group, []).append(values)
    contrasts = []
    if study == "GSE194296":
        comparisons = [(('hypoxia', ''), ('control', ''), 'hypoxia_minus_control')]
    else:
        comparisons = [(("2%", fgf), ("19%", fgf), f"2%_minus_19%_{fgf}")
                       for fgf in ("no_FGF2", "plus_FGF2")]
    for exposed, reference, label in comparisons:
        for gene, probes in annotations.items():
            for probe in probes:
                a = [v[probe] for v in groups.get(exposed, []) if probe in v]
                b = [v[probe] for v in groups.get(reference, []) if probe in v]
                if a and b:
                    # GEO explicitly identifies GSE60580 arrays as technical replicates.
                    # Collapse each condition to one biological observation before contrasts.
                    if study == "GSE60580":
                        amean, bmean = statistics.mean(a), statistics.mean(b)
                        exposed_vals, reference_vals = [amean], [bmean]
                        technical = {"exposed_technical_array_values": a,
                                     "reference_technical_array_values": b,
                                     "biological_units_per_condition": 1}
                    else:
                        exposed_vals, reference_vals = a, b
                        technical = {"exposed_technical_array_values": [],
                                     "reference_technical_array_values": [],
                                     "biological_units_per_condition": "unverified; 3 GEO samples"}
                    contrasts.append({"study": study, "contrast": label, "gene": gene, "probe": probe,
                                      "exposed_values": exposed_vals, "reference_values": reference_vals,
                                      "exposed_mean": statistics.mean(exposed_vals),
                                      "reference_mean": statistics.mean(reference_vals),
                                      "difference": statistics.mean(exposed_vals) - statistics.mean(reference_vals),
                                      **technical})
    return metadata_rows, contrasts


def run(output):
    output.mkdir(parents=True, exist_ok=True)
    all_samples, all_contrasts, manifest = [], [], []
    for study, spec in STUDIES.items():
        platform_content = geo_text(spec["platform"], "self")
        annotations = annotation_map(platform_content, spec["platform"])
        samples = {}
        for sample in spec["samples"]:
            content = geo_text(sample, "self")
            metadata, rows = table_rows(content, "^SAMPLE =")
            if metadata["record_accession"] != sample:
                raise ValueError(f"GEO returned {metadata['record_accession']} for {sample}")
            samples[sample] = metadata, rows
            manifest.append({"accession": sample,
                             "url": f"{BASE}?{urlencode({'acc': sample, 'targ': 'self', 'view': 'full', 'form': 'text'})}",
                             "sha256": hashlib.sha256(content).hexdigest(),
                             "bytes": len(content), "retrieved_utc": datetime.now(timezone.utc).isoformat()})
        metadata_rows, contrasts = summarize(study, samples, annotations)
        all_samples.extend({"study": study, **row} for row in metadata_rows)
        all_contrasts.extend(contrasts)
        manifest.append({"accession": spec["platform"],
                         "url": f"{BASE}?{urlencode({'acc': spec['platform'], 'targ': 'self', 'view': 'full', 'form': 'text'})}",
                         "sha256": hashlib.sha256(platform_content).hexdigest(),
                         "bytes": len(platform_content), "retrieved_utc": datetime.now(timezone.utc).isoformat()})
        if not annotations.get("COL5A1") or not annotations.get("COL5A2"):
            raise ValueError(f"COL5 targets absent from {spec['platform']} annotation")
    write_csv(output / "sample-map.csv", all_samples)
    write_csv(output / "probe-contrasts.csv", all_contrasts)
    (output / "manifest.json").write_text(json.dumps({"sources": manifest, "scale": {k: v["scale"] for k,v in STUDIES.items()},
        "panel": list(PANEL), "note": "Only selected processed GEO sample tables and platform annotations were held in memory; no raw archives saved."}, indent=2) + "\n")


def write_csv(path, rows):
    if not rows:
        raise ValueError(f"No results to write: {path}")
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({key: json.dumps(value, separators=(",", ":")) if isinstance(value, (list, dict)) else value
                             for key, value in row.items()})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("research/issue-138-results"))
    args = parser.parse_args()
    run(args.output)


if __name__ == "__main__":
    main()
