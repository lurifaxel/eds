#!/usr/bin/env python3
"""Summarize prespecified human fibroblast probes in GEO series GSE149917."""
import csv
import datetime as dt
import gzip
import hashlib
import json
from pathlib import Path
import platform
import tempfile
from urllib.request import urlopen

SERIES_URL = "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE149nnn/GSE149917/matrix/GSE149917_series_matrix.txt.gz"
PLATFORM_URL = "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL10904&targ=self&form=text&view=full"
PANEL = ("COL5A1", "COL5A2", "IL33", "COL1A1", "COL3A1", "TAGLN", "ACTA2", "IL6", "CXCL8", "CCL7", "CCL8")
GROUPS = ("ifng_si", "ifng_scr", "ifng_tgfb_si", "ifng_tgfb_scr")
PLATFORM_ALIASES = {"CXCL8": {"CXCL8", "IL8"}}


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def acquire(name, url, data_dir, prior=None):
    path = data_dir / name
    downloaded = not path.exists()
    retrieved = None
    if downloaded:
        data_dir.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=data_dir, delete=False) as out:
            temp = Path(out.name)
            try:
                with urlopen(url, timeout=120) as response:
                    while block := response.read(1024 * 1024):
                        out.write(block)
                out.flush()
                temp.replace(path)
                retrieved = dt.datetime.now(dt.timezone.utc).isoformat()
            finally:
                temp.unlink(missing_ok=True)
    digest = sha256(path)
    if not downloaded and prior and prior.get("sha256") == digest:
        retrieved = prior.get("retrieved_utc")
    return {"file": str(path), "url": url, "bytes": path.stat().st_size,
            "sha256": digest, "retrieved_utc": retrieved}


def read_matrix(path):
    meta = {}
    with gzip.open(path, "rt", encoding="utf-8", errors="replace", newline="") as f:
        lines = iter(f)
        for line in lines:
            if line.startswith("!series_matrix_table_begin"):
                header = next(csv.reader([next(lines)], delimiter="\t"))
                rows = list(csv.reader(lines, delimiter="\t"))
                break
            if line.startswith("!") and "\t" in line:
                fields = next(csv.reader([line.rstrip("\r\n")], delimiter="\t"))
                meta.setdefault(fields[0], []).append(fields[1:])
        else:
            raise ValueError("GEO series matrix table was not found")
    sample_ids = header[1:]
    sample_info = []
    for i, sid in enumerate(sample_ids):
        title = meta["!Sample_title"][0][i]
        chars = [row[i] for row in meta.get("!Sample_characteristics_ch1", [])]
        text = " ".join([title, *chars]).lower()
        treatment = "si" if "sirna" in text or "si ifn" in text else "scr" if "scr" in text else None
        context = "ifng_tgfb" if "tgf" in text else "ifng"
        if treatment not in {"si", "scr"}:
            raise ValueError(f"cannot classify treatment: {sid} {title} {chars}")
        rep = title.rsplit("rep", 1)[-1].strip() if "rep" in title.lower() else None
        sample_info.append({"sample_id": sid, "title": title, "characteristics": chars,
                            "treatment": treatment, "context": context, "replicate_label": rep})
    assert len(sample_info) == 12, f"expected 12 samples, found {len(sample_info)}"
    assert {row[0] for row in meta["!Sample_platform_id"]} == {"GPL10904"}
    counts = {name: sum(s["context"] == name.rsplit("_", 1)[0] and
                        s["treatment"] == name.rsplit("_", 1)[1]
                        for s in sample_info) for name in GROUPS}
    assert counts == {name: 3 for name in GROUPS}, counts
    values = {}
    for row in rows:
        if not row or row[0].startswith("!") or row[0] == "!series_matrix_table_end":
            break
        if len(row) == len(header):
            values[row[0]] = [float(x) for x in row[1:]]
    processing = meta.get("!Sample_data_processing", [])
    return meta, sample_ids, sample_info, values, processing


def read_platform(path):
    with path.open("rt", encoding="utf-8", errors="replace", newline="") as f:
        reader = csv.reader(f, delimiter="\t")
        for row in reader:
            if row and row[0] == "ID" and any(x in row for x in ("Symbol", "Gene symbol", "ORF")):
                header = row
                break
        else:
            raise ValueError("GPL10904 annotation header not found")
        id_col = header.index("ID")
        symbol_col = next(header.index(x) for x in ("Symbol", "Gene symbol", "ORF") if x in header)
        return {row[id_col].strip(): row[symbol_col].strip() for row in reader
                if len(row) > max(id_col, symbol_col)}


def mean(xs):
    return sum(xs) / len(xs) if xs else None


def sd(xs):
    if len(xs) < 2:
        return None
    m = mean(xs)
    return (sum((x - m) ** 2 for x in xs) / (len(xs) - 1)) ** 0.5


def run(data_dir=Path("data/geo"), output_dir=Path("research")):
    manifest_path = output_dir / "gse149917-inputs.json"
    prior = json.loads(manifest_path.read_text(encoding="utf-8")).get("inputs", {}) if manifest_path.exists() else {}
    inputs = {
        "GSE149917_matrix": acquire("GSE149917_series_matrix.txt.gz", SERIES_URL, data_dir, prior.get("GSE149917_matrix")),
        "GPL10904_platform": acquire("GPL10904.soft", PLATFORM_URL, data_dir, prior.get("GPL10904_platform")),
    }
    meta, sample_ids, samples, matrix, processing = read_matrix(data_dir / "GSE149917_series_matrix.txt.gz")
    annotation = read_platform(data_dir / "GPL10904.soft")
    genes = {gene: [] for gene in PANEL}
    for probe, symbol in annotation.items():
        for gene in PANEL:
            accepted_symbols = PLATFORM_ALIASES.get(gene, {gene})
            if symbol in accepted_symbols:
                genes[gene].append((probe, symbol))
    sample_by_group = {group: [i for i, s in enumerate(samples)
                               if s["context"] == ("ifng_tgfb" if group.startswith("ifng_tgfb") else "ifng")
                               and s["treatment"] == group.rsplit("_", 1)[-1]] for group in GROUPS}
    features = []
    for gene in PANEL:
        if not genes[gene]:
            features.append({"gene": gene, "probe_id": None, "platform_symbol": None, "status": "no_unambiguous_platform_mapping"})
        for probe, platform_symbol in sorted(genes[gene]):
            if probe not in matrix:
                features.append({"gene": gene, "probe_id": probe, "platform_symbol": platform_symbol, "status": "not_in_processed_matrix"})
                continue
            vals = matrix[probe]
            contexts = {}
            for context in ("ifng", "ifng_tgfb"):
                si_group = context + "_si"
                scr_group = context + "_scr"
                si = [vals[i] for i in sample_by_group[si_group]]
                scr = [vals[i] for i in sample_by_group[scr_group]]
                contexts[context] = {
                    "si_sample_values": si, "scr_sample_values": scr,
                    "si_mean": mean(si), "si_sd": sd(si),
                    "scr_mean": mean(scr), "scr_sd": sd(scr),
                    "mean_difference_si_minus_scr": mean(si) - mean(scr),
                }
            features.append({"gene": gene, "probe_id": probe, "platform_symbol": platform_symbol, "status": "measured",
                             "sample_values": {sid: value for sid, value in zip(sample_ids, vals)},
                             "context_summaries": contexts})
    results = {
        "analysis_date_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "command": "python3 scripts/analyze_gse149917.py",
        "python_version": platform.python_version(),
        "dataset": "GSE149917",
        "platform": "GPL10904",
        "processing_statements": list(dict.fromkeys(statement for row in processing for statement in row)),
        "platform_aliases": {"CXCL8": "GPL10904 symbol IL8; verified as a human CXCL8 synonym in NCBI Gene 3576."},
        "value_scale": "GEO processed BeadStudio v2 quantile-normalized intensities; no log transform is stated in the series-matrix processing metadata.",
        "series_title": meta.get("!Series_title", [[]])[0][0],
        "sample_design": samples,
        "sample_counts": {group: len(indices) for group, indices in sample_by_group.items()},
        "biological_unit_limit": "Pooled normal human fibroblasts; sample replicates do not establish donor-level replication.",
        "interpretation_limit": "Descriptive RNA analysis only; no cEDS genotype, assembled collagen V, secretion, deposition, matrix function, or drug equivalence.",
        "features": features,
    }
    output_dir.mkdir(parents=True, exist_ok=True)
    write_json(manifest_path, {"retrieval_policy": "Reuse local inputs; preserve prior retrieval time only when hashes match.", "inputs": inputs})
    write_json(output_dir / "gse149917-results.json", results)
    return results


def write_json(path, value):
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as f:
        temp = Path(f.name)
        try:
            json.dump(value, f, indent=2, sort_keys=True)
            f.write("\n")
            f.flush()
            temp.replace(path)
        finally:
            temp.unlink(missing_ok=True)


if __name__ == "__main__":
    results = run()
    print(f"Wrote {len(results['features'])} probe summaries to research/gse149917-results.json")
