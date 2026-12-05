#!/usr/bin/env python3
"""Extract frozen COL5A1/COL5A2 windows from local eQTL Catalogue GENCORD data."""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import pysam


DATA_URL = (
    "ftp://ftp.ebi.ac.uk/pub/databases/spot/eQTL/sumstats/"
    "QTS000012/QTD000100/QTD000100.all.tsv.gz"
)
INDEX_URL = DATA_URL + ".tbi"
EXPECTED_SIZE = 3_482_845_425
TARGETS = {
    "COL5A1": {"gene_id": "ENSG00000130635", "chromosome": "9", "start": 133_641_803, "end": 135_641_803},
    "COL5A2": {"gene_id": "ENSG00000204262", "chromosome": "2", "start": 188_225_312, "end": 190_225_312},
}
PREFERRED_FIELDS = [
    "variant", "chromosome", "position", "ref", "alt", "type", "rsid",
    "gene_id", "molecular_trait_id", "molecular_trait_object_id", "pvalue",
    "beta", "se", "an", "ac", "ma_samples", "maf", "median_tpm", "r2",
]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(8 * 1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def stable_gene_id(value: str) -> str:
    return value.split(".", 1)[0]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, default=Path("data/raw/eQTL-Catalogue-QTD000100-all.tsv.gz"))
    parser.add_argument("--index", type=Path, default=Path("data/raw/eQTL-Catalogue-QTD000100-all.tsv.gz.tbi"))
    parser.add_argument("--out", type=Path, default=Path("data/gencord-QTD000100-regions.json"))
    args = parser.parse_args()

    if not args.data.is_file() or not args.index.is_file():
        raise SystemExit("Summary file and tabix index must both exist locally.")
    actual_size = args.data.stat().st_size
    if actual_size != EXPECTED_SIZE:
        raise SystemExit(f"Summary file size {actual_size} != expected FTP size {EXPECTED_SIZE}; refusing query.")

    with gzip.open(args.data, "rt", encoding="utf-8", newline="") as handle:
        header_line = handle.readline().rstrip("\r\n")
    header = next(csv.reader([header_line], delimiter="\t"))
    if header and header[0].startswith("#"):
        header[0] = header[0].lstrip("#")
    required = {"variant", "gene_id", "molecular_trait_id", "pvalue", "beta", "se", "chromosome", "position", "ref", "alt"}
    missing = required.difference(header)
    if missing:
        raise SystemExit(f"Unexpected summary-statistics schema; missing fields: {sorted(missing)}")

    extracted: dict[str, dict] = {}
    with pysam.TabixFile(str(args.data), index=str(args.index)) as tabix:
        contigs = list(tabix.contigs)
        for symbol, target in TARGETS.items():
            chromosome = target["chromosome"]
            candidates = [chromosome, f"chr{chromosome}"]
            contig = next((name for name in candidates if name in contigs), None)
            if contig is None:
                raise SystemExit(f"Target chromosome {chromosome} absent from index contigs: {contigs}")

            rows = []
            for line in tabix.fetch(contig, target["start"] - 1, target["end"]):
                values = next(csv.reader([line], delimiter="\t"))
                if len(values) != len(header):
                    raise SystemExit(f"Row has {len(values)} fields, header has {len(header)}")
                row = dict(zip(header, values))
                if stable_gene_id(row["gene_id"]) != target["gene_id"]:
                    continue
                if row["chromosome"] not in {chromosome, f"chr{chromosome}"}:
                    raise SystemExit(f"Index contig {contig} disagrees with chromosome field {row['chromosome']}")
                position = int(row["position"])
                if not target["start"] <= position <= target["end"]:
                    raise SystemExit(f"Index returned out-of-window position {position} for {symbol}")
                rows.append({field: row.get(field, "") for field in PREFERRED_FIELDS if field in row})

            rows.sort(key=lambda row: (int(row["position"]), row["variant"], row["molecular_trait_id"]))
            extracted[symbol] = {
                "gene_id": target["gene_id"],
                "genome_build": "GRCh38",
                "query": {"contig": contig, "start_1based_inclusive": target["start"], "end_1based_inclusive": target["end"]},
                "row_count": len(rows),
                "unique_variant_count": len({row["variant"] for row in rows}),
                "nominal_p_lt_0_05_rows": sum(float(row["pvalue"]) < 0.05 for row in rows if row["pvalue"] not in {"", "NA"}),
                "rows": rows,
            }

    result = {
        "analysis_run_utc": datetime.now(timezone.utc).isoformat(),
        "dataset": "eQTL Catalogue release 7, QTS000012/QTD000100, GENCORD fibroblast gene expression",
        "sample_size_metadata": 186,
        "source_url": DATA_URL,
        "index_url": INDEX_URL,
        "license": "CC BY 4.0",
        "source_attribution": "Kerimov et al., Nature Genetics 2021, doi:10.1038/s41588-021-00913-z; eQTL Catalogue GENCORD QTD000100",
        "source_bytes": actual_size,
        "source_sha256": sha256(args.data),
        "index_bytes": args.index.stat().st_size,
        "index_sha256": sha256(args.index),
        "software": {"python": __import__("platform").python_version(), "pysam": pysam.__version__, "htslib": pysam.__samtools_version__},
        "schema_fields": header,
        "interpretation_limit": "Nominal summary associations in non-cEDS neonatal fibroblasts; returned rows are not independent loci, fine-mapped causal variants, or therapeutic evidence. Zero returned rows would not establish a biological null.",
        "targets": extracted,
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    for symbol, value in extracted.items():
        print(f"{symbol}: rows={value['row_count']}, unique_variants={value['unique_variant_count']}, nominal_p<0.05 rows={value['nominal_p_lt_0_05_rows']}")
    print(f"Wrote {args.out}; source SHA-256 {result['source_sha256']}; index SHA-256 {result['index_sha256']}")


if __name__ == "__main__":
    main()
