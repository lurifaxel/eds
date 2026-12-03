#!/usr/bin/env python3
"""Fetch targeted GTEx significant cis-eQTL rows using the public API."""

import argparse
import hashlib
import json
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


API = "https://gtexportal.org/api/v2"
RELEASES = {"gtex_v8": "v26", "gtex_v10": "v39", "gtex_v11": "v47"}
GENES = ("COL5A1", "COL5A2")
TISSUES = (
    "Cells_Cultured_fibroblasts",
    "Skin_Not_Sun_Exposed_Suprapubic",
    "Skin_Sun_Exposed_Lower_leg",
)


def get_json(url):
    request = urllib.request.Request(url, headers={"User-Agent": "eds-research/1.0"})
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.load(response)


def query(endpoint, params, items_per_page=100):
    rows = []
    page = 0
    while True:
        query_params = {**params, "page": page, "itemsPerPage": items_per_page}
        url = f"{API}/{endpoint}?{urllib.parse.urlencode(query_params)}"
        payload = get_json(url)
        rows.extend(payload["data"])
        if page + 1 >= payload["paging_info"]["numberOfPages"]:
            break
        page += 1
    return rows


def fetch():
    results = {}
    for dataset, gencode_version in RELEASES.items():
        gene_ids = {}
        for symbol in GENES:
            params = urllib.parse.urlencode({
                "geneId": symbol,
                "gencodeVersion": gencode_version,
                "genomeBuild": "GRCh38/hg38",
            })
            rows = get_json(f"{API}/reference/geneSearch?{params}")["data"]
            matches = [r["gencodeId"] for r in rows if r.get("geneSymbol") == symbol]
            if len(matches) != 1:
                raise ValueError(f"Expected one {symbol} ID in {dataset}; got {matches}")
            gene_ids[symbol] = matches[0]
            time.sleep(1)

        for symbol, gene_id in gene_ids.items():
            for tissue in TISSUES:
                rows = query("association/singleTissueEqtl", {
                    "datasetId": dataset,
                    "gencodeId": gene_id,
                    "tissueSiteDetailId": tissue,
                })
                if any(r.get("gencodeId") != gene_id or
                       r.get("tissueSiteDetailId") != tissue for r in rows):
                    raise ValueError(f"API returned rows outside requested query: {dataset}/{symbol}/{tissue}")
                results[f"{dataset}/{symbol}/{tissue}"] = {
                    "gencode_id": gene_id,
                    "n_significant_variant_gene_rows": len(rows),
                    "rows": rows,
                }
                time.sleep(1)
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("data/gtex-cis-eqtl.json"))
    args = parser.parse_args()
    results = fetch()
    content = json.dumps(results, indent=2, sort_keys=True) + "\n"
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(content)
    manifest = {
        "retrieved_utc": datetime.now(timezone.utc).isoformat(),
        "script": "scripts/fetch_gtex_cis_eqtl.py",
        "output": str(args.out),
        "sha256": hashlib.sha256(content.encode()).hexdigest(),
        "api": API,
        "releases": RELEASES,
        "genes": GENES,
        "tissues": TISSUES,
        "data_scope": "Significant variant-gene associations only; not all tested variants.",
    }
    args.out.with_suffix(".manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")


if __name__ == "__main__":
    main()
