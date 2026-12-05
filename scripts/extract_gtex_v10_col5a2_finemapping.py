#!/usr/bin/env python3
"""Extract the frozen GTEx V10 COL5A2 fibroblast SuSiE credible set."""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import tarfile
from datetime import datetime, timezone
from io import BytesIO
from pathlib import Path

import pyarrow
import pyarrow.compute as pc
import pyarrow.parquet as pq


ARCHIVE_MD5 = "fc34e5674b6b3026a432dc6b95693ba3"
ARCHIVE_MEMBER = "Cells_Cultured_fibroblasts.v10.eQTLs.SuSiE_summary.parquet"
ARCHIVE_URL = (
    "https://storage.googleapis.com/adult-gtex/bulk-qtl/v10/susie-qtl/"
    "GTEx_v10_SuSiE_eQTL.tar"
)
GENCODE_ID = "ENSG00000204262.14"
GENE = "COL5A2"
TISSUE = "Cells_Cultured_fibroblasts"
REQUIRED_COLUMNS = {
    "phenotype_id",
    "gene_name",
    "biotype",
    "variant_id",
    "pip",
    "af",
    "cs_id",
    "cs_size",
    "afc",
    "afc_se",
}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def md5_file(path: Path) -> str:
    digest = hashlib.md5()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--api-response", type=Path, required=True)
    parser.add_argument("--gtex-leads", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    archive_md5 = md5_file(args.archive)
    if archive_md5 != ARCHIVE_MD5:
        raise SystemExit(f"GTEx archive MD5 mismatch: {archive_md5}")
    archive_sha256 = sha256_file(args.archive)
    api_capture = json.loads(args.api_response.read_text())
    if api_capture["http_status"] != 200:
        raise SystemExit("The recorded official GTEx API request was not successful")

    with tarfile.open(args.archive, "r:") as archive:
        member = archive.extractfile(ARCHIVE_MEMBER)
        if member is None:
            raise SystemExit(f"Missing expected archive member: {ARCHIVE_MEMBER}")
        member_bytes = member.read()
        table = pq.read_table(BytesIO(member_bytes))

    missing_columns = REQUIRED_COLUMNS - set(table.column_names)
    if missing_columns:
        raise SystemExit(f"Unexpected parquet schema; missing {sorted(missing_columns)}")
    target = table.filter(pc.equal(table["phenotype_id"], GENCODE_ID))
    rows = sorted(target.to_pylist(), key=lambda row: row["variant_id"])
    if not rows:
        raise SystemExit(f"No {GENE} rows in the selected tissue parquet")
    variant_ids = [row["variant_id"] for row in rows]
    if len(set(variant_ids)) != len(variant_ids):
        raise SystemExit("Duplicate variant IDs found within the target gene")
    if any(row["gene_name"] != GENE for row in rows):
        raise SystemExit("GENCODE ID maps to an unexpected gene name")

    set_summaries = []
    for cs_id in sorted({row["cs_id"] for row in rows}):
        members = [row for row in rows if row["cs_id"] == cs_id]
        declared_sizes = {row["cs_size"] for row in members}
        if declared_sizes != {len(members)}:
            raise SystemExit(
                f"Credible set {cs_id} row count does not match declared cs_size: "
                f"{len(members)} vs {sorted(declared_sizes)}"
            )
        set_summaries.append(
            {
                "cs_id": cs_id,
                "variant_count": len(members),
                "sum_variant_pip": sum(row["pip"] for row in members),
                "max_variant_pip": max(row["pip"] for row in members),
                "pip_sum_note": "Arithmetic sum of row PIPs; not treated as credible-set coverage.",
            }
        )

    leads = json.loads(args.gtex_leads.read_text())
    lead_variants = {
        entry["variant_id_grch38_ref_alt"]: {
            "dataset": dataset,
            "rsid": entry["rsid"],
        }
        for dataset, entry in leads["targets"].items()
        if entry["gene"] == GENE and entry["tissue"] == TISSUE
    }
    row_by_variant = {
        row["variant_id"].removesuffix("_b38"): row for row in rows
    }
    overlaps = []
    for variant, lead in lead_variants.items():
        row = row_by_variant.get(variant)
        overlaps.append(
            {
                **lead,
                "variant_id_grch38_ref_alt": variant,
                "in_col5a2_fibroblast_credible_set": row is not None,
                "pip": row["pip"] if row else None,
                "cs_id": row["cs_id"] if row else None,
            }
        )

    result = {
        "analysis_run_utc": datetime.now(timezone.utc).isoformat(),
        "question_scope": {
            "dataset": "gtex_v10",
            "tissue": TISSUE,
            "gene": GENE,
            "gencode_id": GENCODE_ID,
            "genome_build": "GRCh38, as indicated by GTEx _b38 variant IDs",
        },
        "source": {
            "listing": "https://gtexportal.org/home/downloads/adult-gtex",
            "archive_url": ARCHIVE_URL,
            "archive_bytes": args.archive.stat().st_size,
            "archive_md5_expected_and_observed": archive_md5,
            "archive_sha256": archive_sha256,
            "selected_member": ARCHIVE_MEMBER,
            "selected_member_bytes_uncompressed": len(member_bytes),
            "gtex_lead_input_sha256": sha256_file(args.gtex_leads),
            "fine_mapping_api_capture_sha256": sha256_file(args.api_response),
            "accessed_date": datetime.now(timezone.utc).date().isoformat(),
        },
        "software": {
            "python": platform.python_version(),
            "pyarrow": pyarrow.__version__,
        },
        "credible_sets": set_summaries,
        "variant_count": len(rows),
        "lead_overlap": overlaps,
        "api_crosscheck": {
            "request_url": api_capture["request_url"],
            "http_status": api_capture["http_status"],
            "returned_items": api_capture["response_body"].get("paging_info", {}).get(
                "totalNumberOfItems"
            ),
            "interpretation": (
                "This API request returned zero records while the official V10 "
                "archive contains the credible-set rows below. The API response "
                "is retained as a discrepancy and is not used as a null result."
            ),
        },
        "variants": rows,
        "interpretation_limits": [
            "A SuSiE credible set represents model-based fine-mapping probability in this GTEx tissue and cohort; it does not prove a causal variant.",
            "The GTEx fine-mapping is observational, not cEDS-specific, and does not establish allele-selective restoration or functional collagen V change.",
            "The GTEx V10 and V11 lead variants share WGS data and may be correlated; they are not independent replications.",
            "A lead absent from this reported credible set is not evidence that the variant has no regulatory effect.",
            "No colocalization or cEDS GWAS comparison was performed.",
        ],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        f"Wrote {len(rows)} variant rows across {len(set_summaries)} credible sets "
        f"for {GENE} to {args.output}"
    )


if __name__ == "__main__":
    main()
