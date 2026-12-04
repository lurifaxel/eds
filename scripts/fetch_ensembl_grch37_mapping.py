#!/usr/bin/env python3
"""Fetch a resumable Ensembl GRCh37 mapping for GSE167128 gene IDs."""

import argparse
import csv
from concurrent.futures import ThreadPoolExecutor, as_completed
import gzip
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

BASE = "https://grch37.rest.ensembl.org"
BATCH_SIZE = 1000
EXPECTED_RELEASE = 116
MAX_WORKERS = 8


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def get_json(url):
    request = Request(url, headers={"Accept": "application/json", "User-Agent": "eds-research/0.1"})
    with urlopen(request, timeout=60) as response:
        return json.load(response)


def post_lookup(ids):
    body = json.dumps({"ids": ids}).encode()
    request = Request(
        f"{BASE}/lookup/id?content-type=application/json",
        data=body,
        headers={"Accept": "application/json", "Content-Type": "application/json", "User-Agent": "eds-research/0.1"},
        method="POST",
    )
    with urlopen(request, timeout=60) as response:
        return json.load(response)


def read_ids(counts_path):
    with gzip.open(counts_path, "rt", newline="") as handle:
        return [row[0] for row in csv.reader(handle)][1:]


def select_unambiguous_symbols(rows):
    groups = {}
    for row in rows:
        if row["biotype"] == "protein_coding" and row["symbol"]:
            groups.setdefault(row["symbol"], []).append(row)
    selected = {}
    ambiguous = set()
    for symbol, group in groups.items():
        if len(group) == 1:
            selected[symbol] = group[0]
            continue
        primary = [row for row in group if row["seq_region_name"] in {str(n) for n in range(1, 23)} | {"X", "Y", "MT"}]
        if len(primary) == 1:
            selected[symbol] = primary[0]
        else:
            ambiguous.add(symbol)
    return selected, ambiguous


def fetch_mapping(counts_path, output_path, cache_path):
    ids = read_ids(counts_path)
    if len(ids) != len(set(ids)):
        raise ValueError("Input count matrix contains duplicate gene identifiers")
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    cache = {}
    if cache_path.exists():
        with cache_path.open() as handle:
            for line in handle:
                record = json.loads(line)
                cache[record["id"]] = record
    missing = [gene_id for gene_id in ids if gene_id not in cache]
    batches = [missing[i:i + BATCH_SIZE] for i in range(0, len(missing), BATCH_SIZE)]
    with cache_path.open("a") as handle, ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
        futures = {pool.submit(post_lookup, batch): batch for batch in batches}
        completed = 0
        for future in as_completed(futures):
            batch = futures[future]
            result = future.result()
            for gene_id in batch:
                record = result.get(gene_id)
                cache[gene_id] = {
                    "id": gene_id,
                    "display_name": record.get("display_name", "") if record else "",
                    "biotype": record.get("biotype", "") if record else "",
                    "assembly_name": record.get("assembly_name", "") if record else "",
                    "object_type": record.get("object_type", "") if record else "",
                    "lookup_found": bool(record),
                }
                handle.write(json.dumps(cache[gene_id], sort_keys=True) + "\n")
            handle.flush()
            completed += len(batch)
            print(f"mapped_batches={completed}/{len(missing)}", flush=True)

    collagen = {row["id"]: row for row in cache.values() if row["id"] in {"ENSG00000130635", "ENSG00000204262"}}
    for gene_id, symbol in (("ENSG00000130635", "COL5A1"), ("ENSG00000204262", "COL5A2")):
        row = collagen.get(gene_id)
        if not row or row["display_name"] != symbol or row["biotype"] != "protein_coding" or row["assembly_name"] != "GRCh37":
            raise ValueError(f"Expected GRCh37 protein-coding mapping not verified for {symbol}")
    by_symbol = {}
    for row in cache.values():
        if row["biotype"] == "protein_coding" and row["display_name"]:
            by_symbol.setdefault(row["display_name"], []).append(row["id"])
    duplicate_ids = {gene_id for gene_ids in by_symbol.values() if len(gene_ids) > 1 for gene_id in gene_ids}
    region_cache_path = cache_path.with_suffix(".regions.jsonl")
    regions = {}
    if region_cache_path.exists():
        with region_cache_path.open() as handle:
            for line in handle:
                record = json.loads(line)
                regions[record["id"]] = record
    missing_regions = sorted(duplicate_ids - regions.keys())
    region_batches = [missing_regions[i:i + BATCH_SIZE] for i in range(0, len(missing_regions), BATCH_SIZE)]
    with region_cache_path.open("a") as handle, ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
        futures = {pool.submit(post_lookup, batch): batch for batch in region_batches}
        for future in as_completed(futures):
            result = future.result()
            for gene_id in futures[future]:
                data = result.get(gene_id, {})
                row = {"id": gene_id, "seq_region_name": data.get("seq_region_name", "")}
                regions[gene_id] = row
                handle.write(json.dumps(row, sort_keys=True) + "\n")
            handle.flush()
    for gene_id in duplicate_ids:
        cache[gene_id]["seq_region_name"] = regions[gene_id]["seq_region_name"]
    mapping_rows = [{
        "ensembl_gene_id": cache[gene_id]["id"],
        "symbol": cache[gene_id]["display_name"],
        "biotype": cache[gene_id]["biotype"],
        "assembly": cache[gene_id]["assembly_name"],
        "object_type": cache[gene_id]["object_type"],
        "lookup_found": cache[gene_id]["lookup_found"],
        "seq_region_name": cache[gene_id].get("seq_region_name", ""),
    } for gene_id in ids]
    selected_symbols, ambiguous_symbols = select_unambiguous_symbols(mapping_rows)

    release = get_json(f"{BASE}/info/data?content-type=application/json")["releases"]
    api_version = get_json(f"{BASE}/info/rest?content-type=application/json")["release"]
    if release != [EXPECTED_RELEASE]:
        raise ValueError(f"Ensembl release changed from pinned {EXPECTED_RELEASE}: {release}")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(output_path, "wt", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["ensembl_gene_id", "symbol", "biotype", "assembly", "object_type", "lookup_found", "seq_region_name"])
        writer.writeheader()
        for gene_id in ids:
            row = cache[gene_id]
            writer.writerow({
                "ensembl_gene_id": gene_id,
                "symbol": row["display_name"],
                "biotype": row["biotype"],
                "assembly": row["assembly_name"],
                "object_type": row["object_type"],
                "lookup_found": row["lookup_found"],
                "seq_region_name": row.get("seq_region_name", ""),
            })
    manifest = {
        "source": f"{BASE}/lookup/id",
        "release_endpoint": f"{BASE}/info/data",
        "release": release,
        "rest_api_release": api_version,
        "retrieved_utc": datetime.now(timezone.utc).isoformat(),
        "input": str(counts_path),
        "input_sha256": sha256(counts_path),
        "input_gene_ids": len(ids),
        "mapped_gene_ids": sum(bool(cache[x]["display_name"]) for x in ids),
        "protein_coding_gene_ids": sum(cache[x]["biotype"] == "protein_coding" for x in ids),
        "protein_coding_unique_symbols": len(by_symbol),
        "protein_coding_duplicate_symbols": sum(len(v) > 1 for v in by_symbol.values()),
        "protein_coding_duplicate_gene_ids": len(duplicate_ids),
        "protein_coding_unambiguous_symbols": len(selected_symbols),
        "protein_coding_ambiguous_symbols": len(ambiguous_symbols),
        "output": str(output_path),
        "output_sha256": sha256(output_path),
        "mapping_cache": str(cache_path),
        "region_cache": str(region_cache_path),
        "attribution": "Ensembl/EMBL-EBI data; Ensembl states project-generated data are available without restriction.",
    }
    manifest_path = output_path.with_suffix(output_path.suffix + ".manifest.json")
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps({k: manifest[k] for k in ("release", "rest_api_release", "input_gene_ids", "mapped_gene_ids", "protein_coding_gene_ids", "protein_coding_unambiguous_symbols", "protein_coding_ambiguous_symbols", "output_sha256")}, indent=2))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("counts", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("cache", type=Path)
    args = parser.parse_args()
    fetch_mapping(args.counts, args.output, args.cache)


if __name__ == "__main__":
    main()
