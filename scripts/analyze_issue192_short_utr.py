#!/usr/bin/env python3
"""Summarize the release-116 short-3' UTR COL5A1 model from the committed #75 map.

Inputs are the committed research/col5a1-mir29-transcript-map.json (Ensembl REST
responses recorded there by SHA-256) and optional RefSeq GenBank files fetched
from NCBI efetch. No expression data are used.
"""
import argparse
import json
import re
from pathlib import Path

SHORT_ID = "ENST00001122498"
LONG_ID = "ENST00000371817"


def refseq_utr_summary(text):
    version = re.search(r"^VERSION\s+(\S+)", text, re.M).group(1)
    length = int(re.search(r"^LOCUS\s+\S+\s+(\d+) bp", text, re.M).group(1))
    cds = re.search(r"^\s+CDS\s+(\S+)", text, re.M).group(1)
    numbers = [int(n) for n in re.findall(r"\d+", cds)]
    start, end = numbers[0], numbers[-1]
    return {"version": version, "length": length, "cds": cds,
            "utr3_length": length - end, "cds_start_1based": start, "cds_end_1based": end}


def short_model_summary(gene):
    by_id = {t["transcript_id"]: t for t in gene["transcripts"]}
    short, long_ = by_id[SHORT_ID], by_id[LONG_ID]
    long_exons = {(e["start"], e["end"]) for e in long_["exons"]}
    short_exons = [(e["start"], e["end"]) for e in short["exons"]]
    shared = [e for e in short_exons[:-1] if e in long_exons]
    last = short_exons[-1]
    overlapping = [e for e in sorted(long_exons) if e[0] <= last[1] and last[0] <= e[1]]
    flanking = [e for e in sorted(long_exons) if e[1] < last[0]][-1:] + \
               [e for e in sorted(long_exons) if e[0] > last[1]][:1]
    return {
        "transcript": f"{short['transcript_id']}.{short['transcript_version']}",
        "biotype": short["biotype"],
        "is_canonical": short["is_canonical"],
        "recorded_tsl": short["transcript_support_level"],
        "recorded_tags": short["tags"],
        "cdna_length": short["cdna_length"],
        "cds_length": short["cds_length"],
        "utr3_length": short["utr3_length"],
        "exon_count": short["exon_count"],
        "long_exon_count": long_["exon_count"],
        "long_cds_length": long_["cds_length"],
        "cds_fraction_of_long": round(short["cds_length"] / long_["cds_length"], 3),
        "three_prime_end_1based": max(e for _, e in short_exons),
        "last_exon": {"start": last[0], "end": last[1]},
        "preceding_exons_shared_with_long": len(shared),
        "preceding_exon_count": len(short_exons) - 1,
        "last_exon_overlaps_long_exon": bool(overlapping),
        "long_exons_flanking_last_exon": [{"start": s, "end": e} for s, e in flanking],
        "all_recorded_tsl_none": all(t["transcript_support_level"] is None for t in gene["transcripts"]),
        "all_recorded_tags_empty": all(not t["tags"] for t in gene["transcripts"]),
    }


def polyasite_scope(map_data):
    sites = map_data["polyasite"]["skin_supported_sites"]["COL5A1"]
    positions = [s["representative_site_1based"] for s in sites]
    return {"retained_sites": len(positions), "min": min(positions), "max": max(positions),
            "all_map_to_long_transcripts": all(
                set(s["transcript_positions"]) >= {LONG_ID, "ENST00000371820"} for s in sites)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--map", type=Path, default=Path("research/col5a1-mir29-transcript-map.json"))
    parser.add_argument("--genbank", type=Path, nargs="*", default=[])
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    data = json.loads(args.map.read_text())
    result = {"ensembl_release_at_access": data["current_ensembl_release_at_access"],
              "short_model": short_model_summary(data["current_ensembl_genes"]["COL5A1"]),
              "polyasite_scope": polyasite_scope(data),
              "refseq": {p.stem: refseq_utr_summary(p.read_text()) for p in args.genbank}}
    text = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.out:
        args.out.write_text(text)
    else:
        print(text, end="")


if __name__ == "__main__":
    main()
