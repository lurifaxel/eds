#!/usr/bin/env python3
"""Query Pan-UK Biobank summary statistics for one genomic region across a phenotype panel.

Pan-UKB publishes per-phenotype flat files with tabix indices on a public S3 bucket, so a
small region can be read without downloading whole files. The script reads each selected
phenotype's own header, because the per-ancestry columns differ between phenotypes, and
reports the meta-analysis and European-ancestry statistics for every variant in the region.

Only aggregate association statistics are read. No individual-level data are involved.

**Assembly.** Pan-UKB summary statistics are published on GRCh37. Positions passed to this
script must therefore be GRCh37 positions. A GRCh38 position silently returns rows for a
different locus, because chromosome 9 carries data at both coordinates.

Usage:
    python3 scripts/query_panukb_region.py --manifest <phenotype_manifest.tsv.bgz> \
        --phenotypes icd10:M75 icd10:K40 --chrom 9 --start 137734150 --end 137736689 \
        --json-out data/issue-202-biobank/region_results.json

The interval in that example is the COL5A1 3' UTR **on GRCh37**, which is the assembly
these files use. Its GRCh38 equivalent, 9:134,842,304-134,844,843, returns an unrelated
locus without error and must not be used here.
"""

from __future__ import annotations

import argparse
import csv
import gzip
import json
import math
import sys
import urllib.request

BUCKET = "https://pan-ukb-us-east-1.s3.amazonaws.com"


def load_manifest(path: str) -> list[dict]:
    with gzip.open(path, "rt") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def s3_to_https(path: str) -> str:
    return path.replace("s3://pan-ukb-us-east-1", BUCKET)


def file_header(url: str) -> list[str]:
    """Read the column names from the first BGZF block of a flat file."""
    request = urllib.request.Request(url, headers={"Range": "bytes=0-65535"})
    with urllib.request.urlopen(request, timeout=120) as response:
        raw = response.read()
    import io

    with gzip.GzipFile(fileobj=io.BytesIO(raw)) as handle:
        first = handle.readline().decode()
    return first.rstrip("\n").split("\t")


def neglog10_to_p(value: str) -> float | None:
    if value in ("NA", "", None):
        return None
    try:
        return 10 ** (-float(value))
    except ValueError:
        return None


def query(
    manifest_rows: list[dict],
    selections: list[str],
    chrom: str,
    start: int,
    end: int,
) -> dict:
    import pysam

    wanted = []
    for selection in selections:
        trait_type, phenocode = selection.split(":", 1)
        matches = [
            r
            for r in manifest_rows
            if r["trait_type"] == trait_type
            and r["phenocode"] == phenocode
            and r["pheno_sex"] == "both_sexes"
        ]
        if not matches:
            raise SystemExit(f"phenotype {selection} not in manifest")
        wanted.append(matches[0])

    results = {}
    for row in wanted:
        url = s3_to_https(row["aws_path"])
        index = s3_to_https(row["aws_path_tabix"])
        columns = file_header(url)
        table = pysam.TabixFile(url, index=index)
        variants = []
        for line in table.fetch(chrom, start - 1, end):
            values = dict(zip(columns, line.split("\t")))
            variants.append(
                {
                    "pos": int(values["pos"]),
                    "ref": values["ref"],
                    "alt": values["alt"],
                    "beta_meta": values.get("beta_meta"),
                    "se_meta": values.get("se_meta"),
                    "p_meta": neglog10_to_p(values.get("neglog10_pval_meta", "NA")),
                    "beta_EUR": values.get("beta_EUR"),
                    "se_EUR": values.get("se_EUR"),
                    "p_EUR": neglog10_to_p(values.get("neglog10_pval_EUR", "NA")),
                    "low_confidence_EUR": values.get("low_confidence_EUR"),
                    "af_controls_EUR": values.get("af_controls_EUR"),
                }
            )
        table.close()
        key = f"{row['trait_type']}:{row['phenocode']}"
        results[key] = {
            "description": row["description"],
            "n_cases_EUR": row.get("n_cases_EUR"),
            "n_controls_EUR": row.get("n_controls_EUR"),
            "variants": variants,
            "variants_returned": len(variants),
            "min_p_meta": min(
                (v["p_meta"] for v in variants if v["p_meta"] is not None),
                default=None,
            ),
        }
    return results


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--phenotypes", nargs="+", required=True)
    parser.add_argument("--chrom", required=True)
    parser.add_argument("--start", type=int, required=True)
    parser.add_argument("--end", type=int, required=True)
    parser.add_argument("--json-out")
    args = parser.parse_args(argv)

    rows = load_manifest(args.manifest)
    results = query(rows, args.phenotypes, args.chrom, args.start, args.end)

    total_tests = sum(
        sum(1 for v in r["variants"] if v["p_meta"] is not None)
        for r in results.values()
    )
    summary = {
        "region": f"{args.chrom}:{args.start}-{args.end}",
        "phenotypes_tested": len(results),
        "association_tests": total_tests,
        "bonferroni_threshold": 0.05 / total_tests if total_tests else None,
        "results": results,
    }
    if args.json_out:
        with open(args.json_out, "w") as handle:
            json.dump(summary, handle, indent=2)
    for key, result in results.items():
        print(
            f"{key:14} n_cases_EUR={result['n_cases_EUR'] or '-':>7} "
            f"variants={result['variants_returned']:3d} "
            f"min_p_meta={result['min_p_meta']}"
            f"  {result['description'][:48]}"
        )
    print(
        f"\n{total_tests} tests; Bonferroni threshold "
        f"{summary['bonferroni_threshold']:.3g}"
        if total_tests
        else "no tests"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
