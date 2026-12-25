#!/usr/bin/env python3
"""Fetch every ClinVar record for a gene, as positions, alleles and classifications.

ClinVar is the public record of variants that diagnostic laboratories have reported, each
with a classification. A large share are **variants of uncertain significance**: someone with
symptoms carries it, and nobody could say whether it mattered. Those are the records worth
crossing against a splice-site prediction, because a hit there is about a real patient's
unexplained result rather than a hypothetical allele.

Positions and alleles are read from each record's `canonical_spdi`, which is ClinVar's own
normalised form — `accession:0-based position:deleted:inserted` — rather than parsed out of
the HGVS title, which carries transcript offsets instead of genomic coordinates.

Usage:
    python3 scripts/fetch_clinvar_variants.py --gene COL5A1 \
        --out data/issue-205-pseudoexon-scan/clinvar_col5a1.jsonl
"""

from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.parse
import urllib.request

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
CHUNK = 300
PAUSE = 1.0  # NCBI asks for no more than three requests a second without an API key
RETRIES = 6


def fetch(path: str, params: dict, retries: int = RETRIES) -> dict:
    """GET with backoff. NCBI answers 429 when it judges the caller too eager, and a scan of
    several thousand records trips that often enough that failing on it would lose the run."""
    url = f"{EUTILS}/{path}?" + urllib.parse.urlencode(params)
    delay = 2.0
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(url) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            if error.code not in (429, 500, 502, 503) or attempt == retries - 1:
                raise
            print(f"  {error.code} from NCBI, retrying in {delay:.0f}s", file=sys.stderr)
            time.sleep(delay)
            delay *= 2
    raise RuntimeError("unreachable")


def search_ids(gene: str, retmax: int = 100000) -> list[str]:
    result = fetch(
        "esearch.fcgi",
        {"db": "clinvar", "term": f"{gene}[gene]", "retmax": retmax, "retmode": "json"},
    )["esearchresult"]
    return result["idlist"]


def parse_spdi(spdi: str) -> dict | None:
    """`NC_000009.12:134754177:C:T` -> 1-based position 134754178, C to T.

    SPDI positions are 0-based, so one is added. Only single-base substitutions are returned:
    an insertion, a deletion or a multi-base change is not something a saturation scan of
    single substitutions can speak to, and silently coercing one would invent a comparison.
    """
    parts = spdi.split(":")
    if len(parts) != 4:
        return None
    accession, position, deleted, inserted = parts
    if len(deleted) != 1 or len(inserted) != 1:
        return None
    if not position.isdigit():
        return None
    return {
        "accession": accession,
        "position": int(position) + 1,
        "ref": deleted.upper(),
        "alt": inserted.upper(),
    }


def classification(record: dict) -> dict:
    """The germline classification, its review status and the conditions it was given for."""
    germline = record.get("germline_classification") or {}
    traits = []
    for trait in germline.get("trait_set") or []:
        name = trait.get("trait_name") or ""
        if name:
            traits.append(name)
    return {
        "classification": germline.get("description") or "",
        "review_status": germline.get("review_status") or "",
        "last_evaluated": germline.get("last_evaluated") or "",
        "conditions": traits,
    }


def summarise(record: dict) -> dict | None:
    """One ClinVar record as a flat row, or None if it is not a single substitution."""
    variations = record.get("variation_set") or []
    if not variations:
        return None
    variation = variations[0]
    parsed = parse_spdi(variation.get("canonical_spdi") or "")
    if parsed is None:
        return None
    row = {
        "uid": record.get("uid"),
        "clinvar_accession": record.get("accession"),
        "name": variation.get("variation_name") or record.get("title") or "",
        "variant_type": variation.get("variant_type") or record.get("obj_type") or "",
        **parsed,
        **classification(record),
    }
    for location in variation.get("variation_loc") or []:
        if location.get("assembly_name") == "GRCh38" and location.get("status") == "current":
            row["grch38_start"] = int(location["start"]) if location.get("start") else None
            row["chromosome"] = location.get("chr")
    return row


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gene", default="COL5A1")
    parser.add_argument("--out", required=True)
    parser.add_argument("--chunk", type=int, default=CHUNK)
    parser.add_argument("--pause", type=float, default=PAUSE)
    args = parser.parse_args(argv)

    ids = search_ids(args.gene)
    print(f"{len(ids)} ClinVar records for {args.gene}", file=sys.stderr)

    rows = []
    for start in range(0, len(ids), args.chunk):
        batch = ids[start : start + args.chunk]
        result = fetch(
            "esummary.fcgi",
            {"db": "clinvar", "id": ",".join(batch), "retmode": "json"},
        )["result"]
        for uid in result.get("uids", []):
            row = summarise(result[uid])
            if row is not None:
                rows.append(row)
        print(f"{start + len(batch)}/{len(ids)} fetched, {len(rows)} substitutions kept",
              file=sys.stderr)
        time.sleep(args.pause)

    with open(args.out, "w") as handle:
        for row in rows:
            handle.write(json.dumps(row) + "\n")
    print(json.dumps({"records": len(ids), "single_substitutions": len(rows)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
