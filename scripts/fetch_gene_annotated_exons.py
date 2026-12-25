#!/usr/bin/env python3
"""Fetch every annotated exon of a gene, across all its transcripts, with biotypes.

The pseudoexon work needs this twice: to decide which positions are intronic with respect to
the MANE transcript, and to ask whether a highly ranked candidate interval coincides with an
exon that some other transcript already uses. Both questions need every transcript, not only
the reference one.

Output is JSON keyed by "start-end", each value listing the transcripts carrying that exon.

Usage:
    python3 scripts/fetch_gene_annotated_exons.py --gene ENSG00000130635 \
        --out data/issue-205-pseudoexon-scan/all_annotated_exons.json
"""

from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.request

ENSEMBL = "https://rest.ensembl.org"


def fetch_json(path: str, retries: int = 5) -> dict:
    delay = 2.0
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(f"{ENSEMBL}{path}") as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            if error.code not in (429, 500, 502, 503) or attempt == retries - 1:
                raise
            time.sleep(delay)
            delay *= 2
    raise RuntimeError("unreachable")


def exons_by_interval(gene_id: str) -> dict[str, list[list[str]]]:
    gene = fetch_json(f"/lookup/id/{gene_id}?expand=1;content-type=application/json")
    intervals: dict[str, list[list[str]]] = {}
    for transcript in gene["Transcript"]:
        record = fetch_json(
            f"/lookup/id/{transcript['id']}?expand=1;content-type=application/json"
        )
        for exon in record["Exon"]:
            key = f"{exon['start']}-{exon['end']}"
            entry = [transcript["id"], transcript["biotype"]]
            if entry not in intervals.setdefault(key, []):
                intervals[key].append(entry)
    return intervals


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gene", default="ENSG00000130635")
    parser.add_argument("--out", required=True)
    args = parser.parse_args(argv)

    intervals = exons_by_interval(args.gene)
    with open(args.out, "w") as handle:
        json.dump({key: sorted(value) for key, value in intervals.items()}, handle)
    transcripts = {entry[0] for value in intervals.values() for entry in value}
    print(
        json.dumps(
            {"distinct_exons": len(intervals), "transcripts": len(transcripts)}, indent=2
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
