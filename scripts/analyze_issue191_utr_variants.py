#!/usr/bin/env python3
"""Map dbSNP variants onto the COL5A1 NM_000093.5 3' UTR and test overlap with miR-29 seed sites.

Issue #191. Public data only: NCBI nuccore (NM_000093.5) and NCBI dbSNP, both through
E-utilities. Raw responses are cached under a gitignored directory; only aggregate output
is written to the committed JSON. Standard library only.

    python3 scripts/analyze_issue191_utr_variants.py \
        --cache-dir data/issue-191-col5a1-utr-dosage-anchor \
        --output research/issue-191-col5a1-utr-variant-map.json
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
REFSEQ = "NM_000093.5"
CHROM_ACC = "NC_000009.12"
UTR_GENOMIC_START = 134842304  # 1-based GRCh38 position of UTR nucleotide 1 (issue #75 frame)
MIN_ALLELES_FOR_FREQUENCY = 500
COMMON_THRESHOLD = 0.01
NAMED_VARIANTS = {
    "rs13946": 13946,
    "rs12722": 12722,
    "rs3196378": 3196378,
    "rs71746744": 71746744,
    "rs16399": 16399,
    "rs11103544": 11103544,
}

SEED_6MER = "GGTGCT"  # target-oriented miR-29a/b/c-3p seed match (TargetScan definitions)

# rs16399: ATCT repeat. dbSNP SPDI NC_000009.12:134843386:CTATCTATCT:{CT, CTATCT, CTATCTATCT, CTATCTATCTATCT}
# = 0, 1, 2 (reference) and 3 copies of ATCT. The reference copies occupy UTR 1086-1093.
RS16399 = {"unit": "ATCT", "utr_start": 1086, "reference_copies": 2, "alleles": (0, 1, 2, 3)}


def parse_genbank(text: str) -> tuple[str, tuple[int, int]]:
    """Return (uppercase sequence, (cds_start, cds_end) 1-based inclusive)."""
    cds = re.search(r"^\s+CDS\s+(\d+)\.\.(\d+)\s*$", text, re.M)
    origin = text.split("\nORIGIN", 1)
    if cds is None or len(origin) != 2:
        raise ValueError("GenBank record lacks a simple CDS feature or ORIGIN block")
    body = origin[1].split("//", 1)[0]
    sequence = re.sub(r"[^acgtn]", "", body.lower()).upper()
    return sequence, (int(cds.group(1)), int(cds.group(2)))


def find_seed_sites(utr: str) -> list[dict]:
    """Classify canonical miR-29 seed matches; positions are 1-based within the UTR."""
    sites = []
    for match in re.finditer(f"(?={SEED_6MER})", utr):
        i = match.start()
        has_m8 = i > 0 and utr[i - 1] == "T"
        has_a1 = i + 6 < len(utr) and utr[i + 6] == "A"
        if has_m8 and has_a1:
            kind, start, end = "8mer", i, i + 7
        elif has_m8:
            kind, start, end = "7mer-m8", i, i + 6
        elif has_a1:
            kind, start, end = "7mer-A1", i + 1, i + 7
        else:
            kind, start, end = "6mer", i + 1, i + 6
        sites.append({"type": kind, "utr_start": start, "utr_end": end, "target": utr[start - 1 : end]})
    return sites


def repeat_allele_sites(utr: str, unit: str, utr_start: int, reference_copies: int, copies: int) -> list[dict]:
    """Seed sites of the UTR after replacing the reference repeat run with `copies` copies of `unit`.

    `utr_start` is the 1-based UTR position of the first repeat base. Raises ValueError if the
    reference sequence does not carry `reference_copies` copies of `unit` there. Site coordinates
    are in the allele's own coordinates, so sites downstream of the repeat shift by len(unit) per copy.
    """
    end = utr_start - 1 + len(unit) * reference_copies
    if utr[utr_start - 1 : end] != unit * reference_copies:
        raise ValueError("reference sequence does not carry the stated repeat at that position")
    return find_seed_sites(utr[: utr_start - 1] + unit * copies + utr[end:])


def parse_hgvs_genomic(docsum: str) -> dict | None:
    """Parse the first usable NC_000009.12 HGVS token of a dbSNP docsum.

    Returns {"start", "end", "kind"} in 1-based genomic coordinates. An insertion has
    start/end set to the two flanking bases. Repeat-unit notation is skipped.
    """
    if not docsum.startswith("HGVS="):
        return None
    for token in docsum[5:].split("|")[0].split(","):
        if not token.startswith(f"{CHROM_ACC}:g."):
            continue
        body = token.split("g.", 1)[1]
        if "[" in body:
            continue
        m = re.fullmatch(r"(\d+)([ACGT])>([ACGT])", body)
        if m:
            return {"start": int(m.group(1)), "end": int(m.group(1)), "kind": "snv", "ref": m.group(2)}
        m = re.fullmatch(r"(\d+)(?:_(\d+))?(delins[ACGT]+|del[ACGT]*|dup[ACGT]*)", body)
        if m:
            kind = "dup" if m.group(3).startswith("dup") else "del"
            return {"start": int(m.group(1)), "end": int(m.group(2) or m.group(1)), "kind": kind}
        m = re.fullmatch(r"(\d+)_(\d+)ins[ACGT]+", body)
        if m:
            return {"start": int(m.group(1)), "end": int(m.group(2)), "kind": "ins"}
    # Repeat-unit notation (e.g. g.134843363TGTT[3]) as a last resort: span the allele's repeat run.
    for token in docsum[5:].split("|")[0].split(","):
        m = re.fullmatch(rf"{CHROM_ACC}:g\.(\d+)([ACGT]+)\[(\d+)\]", token)
        if m:
            start = int(m.group(1))
            return {"start": start, "end": start + len(m.group(2)) * max(int(m.group(3)), 1) - 1, "kind": "repeat"}
    return None


def to_utr(genomic: int) -> int:
    return genomic - UTR_GENOMIC_START + 1


def relation_to_site(variant: dict, site: dict) -> str:
    """'inside', 'adjacent' or 'none' for a parsed variant (UTR coordinates) against a site."""
    s, e = variant["utr_start"], variant["utr_end"]
    a, b = site["utr_start"], site["utr_end"]
    if variant["kind"] == "ins":
        if s >= a and e <= b:
            return "inside"
        if s == b or e == a:
            return "adjacent"
        return "none"
    if e < a or s > b:
        return "adjacent" if (e == a - 1 or s == b + 1) else "none"
    return "inside"


def allele_frequencies(global_mafs: list[dict]) -> list[dict]:
    out = []
    for entry in global_mafs or []:
        m = re.fullmatch(r"([^=]+)=([0-9.eE-]+)/(\d+)", entry.get("freq", ""))
        if m:
            out.append({"study": entry["study"], "allele": m.group(1), "freq": float(m.group(2)), "alleles": int(m.group(3))})
    return out


def max_frequency(freqs: list[dict]) -> float | None:
    eligible = [f["freq"] for f in freqs if f["alleles"] >= MIN_ALLELES_FOR_FREQUENCY]
    return max(eligible) if eligible else None


def _fetch(url: str, data: dict | None, retries: int = 3) -> bytes:
    payload = urllib.parse.urlencode(data).encode() if data else None
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, data=payload), timeout=90) as response:
                return response.read()
        except Exception as error:  # noqa: BLE001 - network retry
            if attempt == retries - 1:
                raise
            print(f"retry after {error}", file=sys.stderr)
            time.sleep(2 * (attempt + 1))
    raise RuntimeError("unreachable")


def acquire(cache: Path) -> tuple[Path, Path, Path]:
    cache.mkdir(parents=True, exist_ok=True)
    gb = cache / f"{REFSEQ}.gb"
    if not gb.exists():
        gb.write_bytes(_fetch(EUTILS + "efetch.fcgi", {"db": "nuccore", "id": REFSEQ, "rettype": "gb", "retmode": "text"}))
    ids_path = cache / "dbsnp_region_ids.json"
    if not ids_path.exists():
        term = f"9[CHR] AND {UTR_GENOMIC_START}:{UTR_GENOMIC_START + 2539}[CHRPOS]"
        ids_path.write_bytes(_fetch(EUTILS + "esearch.fcgi", {"db": "snp", "term": term, "retmax": 5000, "retmode": "json"}))
    summaries = cache / "dbsnp_region_summaries.json"
    if not summaries.exists():
        ids = json.loads(ids_path.read_text())["esearchresult"]["idlist"]
        merged = {}
        for i in range(0, len(ids), 150):
            result = json.loads(_fetch(EUTILS + "esummary.fcgi", {"db": "snp", "id": ",".join(ids[i : i + 150]), "retmode": "json"}))["result"]
            for uid in result["uids"]:
                merged[uid] = result[uid]
            time.sleep(0.5)
        summaries.write_text(json.dumps(merged))
    return gb, ids_path, summaries


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def analyse(genbank_text: str, summaries: dict) -> dict:
    sequence, (cds_start, cds_end) = parse_genbank(genbank_text)
    utr = sequence[cds_end:]
    sites = find_seed_sites(utr)
    records, ref_checks, frame_checks = [], {"checked": 0, "match": 0, "mismatch": []}, {"checked": 0, "match": 0}
    seen: dict = {}
    outside_bounds, duplicate_uids = [], 0
    for uid, entry in summaries.items():
        parsed = parse_hgvs_genomic(entry.get("docsum", ""))
        if parsed is None:
            records.append({"rs": f"rs{entry['snp_id']}", "unparsed": True, "chrpos": entry.get("chrpos")})
            continue
        utr_start, utr_end = to_utr(parsed["start"]), to_utr(parsed["end"])
        if not (1 <= utr_start and utr_end <= len(utr)):
            outside_bounds.append({"rs": f"rs{entry['snp_id']}", "kind": parsed["kind"], "utr_start": utr_start, "utr_end": utr_end, "uid": str(uid)})
            continue
        key = (entry["snp_id"], utr_start, utr_end, parsed["kind"])
        if key in seen:  # dbSNP returns several uids (merged or allele-specific) per current rs
            seen[key]["uids"].append(str(uid))
            duplicate_uids += 1
            continue
        rec = {"rs": f"rs{entry['snp_id']}", "kind": parsed["kind"], "utr_start": utr_start, "utr_end": utr_end, "uids": [str(uid)]}
        seen[key] = rec
        # Cross-check the genomic-offset frame against dbSNP's own NM_000093.5 c.* coordinate.
        cstar = re.search(rf"{REFSEQ}:c\.\*(\d+)", entry["docsum"])
        if cstar:
            frame_checks["checked"] += 1
            frame_checks["match"] += int(int(cstar.group(1)) == utr_start)
        if parsed["kind"] == "snv":
            ref_checks["checked"] += 1
            if utr[utr_start - 1] == parsed["ref"]:
                ref_checks["match"] += 1
            else:
                ref_checks["mismatch"].append(rec["rs"])
        freqs = allele_frequencies(entry.get("global_mafs"))
        rec["max_frequency"] = max_frequency(freqs)
        rec["frequencies"] = {f["study"]: f"{f['allele']}={f['freq']:.4f}/{f['alleles']}" for f in freqs}
        rec["relations"] = {}
        for index, site in enumerate(sites, 1):
            relation = relation_to_site(rec, site)
            if relation != "none":
                rec["relations"][f"site{index}"] = relation
        records.append(rec)
    parsed_records = [r for r in records if not r.get("unparsed")]
    flagged = [
        r for r in parsed_records
        if r["relations"] and (r["max_frequency"] or 0) >= 0.001
    ]
    # rs71746744 is merged into rs10628678; match either the current rs or a merged uid.
    named = {
        name: next((r for r in parsed_records if r["rs"] == name or str(number) in r["uids"]), None)
        for name, number in NAMED_VARIANTS.items()
    }
    unparsed = [r for r in records if r.get("unparsed")]
    repeat_end = RS16399["utr_start"] - 1 + len(RS16399["unit"]) * RS16399["reference_copies"]
    has_repeat = utr[RS16399["utr_start"] - 1 : repeat_end] == RS16399["unit"] * RS16399["reference_copies"]
    rs16399_alleles = None if not has_repeat else {  # None only for toy sequences used in tests
        f"{copies}_copies_of_{RS16399['unit']}": [
            {k: site[k] for k in ("type", "utr_start", "utr_end", "target")}
            for site in repeat_allele_sites(utr, RS16399["unit"], RS16399["utr_start"], RS16399["reference_copies"], copies)
        ]
        for copies in RS16399["alleles"]
    }
    return {
        "refseq": REFSEQ,
        "cds_1based": [cds_start, cds_end],
        "mrna_length": len(sequence),
        "utr3_length": len(utr),
        "utr3_sha256": hashlib.sha256(utr.encode()).hexdigest(),
        "seed_sites": [dict(s, genomic_start=UTR_GENOMIC_START + s["utr_start"] - 1, genomic_end=UTR_GENOMIC_START + s["utr_end"] - 1) for s in sites],
        "dbsnp_records_in_region": len(summaries),
        "records_parsed": len(parsed_records),
        "records_unparsed": unparsed,
        "records_outside_utr_bounds": outside_bounds,
        "uid_accounting": {
            "uids_returned": len(summaries),
            "distinct_records_parsed": len(parsed_records),
            "duplicate_uids_collapsed": duplicate_uids,
            "unparsed": len(unparsed),
            "outside_utr_bounds": len(outside_bounds),
        },
        "rs16399_repeat_alleles_seed_sites": rs16399_alleles,
        "utr3_1075_1100": utr[1074:1100],
        "with_frequency_data": sum(r["max_frequency"] is not None for r in parsed_records),
        "common_ge_1pct": sum((r["max_frequency"] or 0) >= COMMON_THRESHOLD for r in parsed_records),
        "frame_check_vs_dbsnp_c_star": frame_checks,
        "reference_base_check_snv": {"checked": ref_checks["checked"], "match": ref_checks["match"], "mismatch": ref_checks["mismatch"]},
        "named_variants": named,
        "variants_overlapping_or_adjacent_to_a_site_with_max_frequency_ge_0.1pct": sorted(flagged, key=lambda r: r["utr_start"]),
        "all_variants_inside_a_site": sorted(
            [{k: r[k] for k in ("rs", "kind", "utr_start", "utr_end", "max_frequency", "relations")} for r in parsed_records if "inside" in r["relations"].values()],
            key=lambda r: r["utr_start"],
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    gb, ids_path, summaries_path = acquire(args.cache_dir)
    result = analyse(gb.read_text(), json.loads(summaries_path.read_text()))
    result["inputs_sha256"] = {gb.name: sha256(gb), ids_path.name: sha256(ids_path), summaries_path.name: sha256(summaries_path)}
    result["python"] = sys.version.split()[0]
    args.output.write_text(json.dumps(result, indent=1, sort_keys=True) + "\n")
    print(f"wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
