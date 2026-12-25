#!/usr/bin/env python3
"""Test whether the COL5A1 3' UTR miR-29 sites are depleted of human variation.

The script maps miR-29 seed-match sites in the COL5A1 3' UTR to GRCh38 coordinates,
counts PASS single-nucleotide variants from a gnomAD v4.1 genomes sites VCF slice in
each site, and compares each site with two nulls built from the same 3' UTR:

1. a composition-matched sliding-window null, matched on window length and GC count;
2. a trinucleotide-context expectation, where the per-context variant density is
   estimated from the whole 3' UTR and summed across the positions of each window.

Per-site values are reported; nothing is averaged across sites, following the rule
recorded for issue #193. The 3' UTR sequence is verified against the SHA-256 recorded
in research/col5a1-mir29-transcript-map.json before use.

Usage:
    python3 scripts/analyze_col5a1_utr_site_constraint.py \
        --vcf data/issue-201-utr-constraint/col5a1_genomes_region.vcf \
        --json-out data/issue-201-utr-constraint/site_constraint.json
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import statistics
import sys
import urllib.request

TRANSCRIPT = "ENST00000371817"
ENSEMBL_SEQUENCE_URL = (
    "https://rest.ensembl.org/sequence/id/{tid}?type=cdna;content-type=text/x-fasta"
)

# hsa-miR-29a/b/c-3p seed matches, written on the sense strand of the transcript.
SITE_CLASSES = {
    "8mer": "TGGTGCTA",
    "7mer-m8": "TGGTGCT",
    "7mer-A1": "GGTGCTA",
    "6mer": "GGTGCT",
}
CORE = "GGTGCT"


def fetch_cdna(transcript: str) -> str:
    url = ENSEMBL_SEQUENCE_URL.format(tid=transcript)
    with urllib.request.urlopen(url, timeout=120) as resp:
        text = resp.read().decode()
    return "".join(line.strip() for line in text.splitlines() if not line.startswith(">"))


def load_transcript_record(path: str, transcript: str) -> dict:
    with open(path) as handle:
        payload = json.load(handle)
    gene = payload["current_ensembl_genes"]["COL5A1"]
    for record in gene["transcripts"]:
        if record["transcript_id"] == transcript:
            record = dict(record)
            record["gene_strand"] = gene["strand"]
            record["chromosome"] = gene["chromosome"]
            return record
    raise KeyError(transcript)


def utr3_sequence(cdna: str, record: dict) -> str:
    start = record["cds_start_0based"] + record["cds_length"]
    seq = cdna[start:]
    if len(seq) != record["utr3_length"]:
        raise ValueError(
            f"3' UTR length {len(seq)} does not match recorded {record['utr3_length']}"
        )
    return seq


def utr3_genomic_positions(record: dict) -> list[int]:
    """Return the GRCh38 position of every 3' UTR base, in transcript order."""
    exons = sorted(record["exons"], key=lambda e: e["start"])
    if record["gene_strand"] == 1:
        ordered = [(e["start"], e["end"]) for e in exons]
        positions = [p for s, e in ordered for p in range(s, e + 1)]
    else:
        ordered = [(e["start"], e["end"]) for e in reversed(exons)]
        positions = [p for s, e in ordered for p in range(e, s - 1, -1)]
    if len(positions) != record["cdna_length"]:
        raise ValueError(
            f"exon length {len(positions)} does not match cDNA length {record['cdna_length']}"
        )
    start = record["cds_start_0based"] + record["cds_length"]
    return positions[start:]


def find_sites(utr: str) -> list[dict]:
    """Locate every miR-29 core match and classify it by the strongest site type."""
    sites = []
    for match in re.finditer("(?=" + CORE + ")", utr):
        core_start = match.start()  # 0-based index of the core
        has_m8 = core_start >= 1 and utr[core_start - 1] == "T"
        has_a1 = core_start + len(CORE) < len(utr) and utr[core_start + len(CORE)] == "A"
        if has_m8 and has_a1:
            kind, start, length = "8mer", core_start - 1, 8
        elif has_m8:
            kind, start, length = "7mer-m8", core_start - 1, 7
        elif has_a1:
            kind, start, length = "7mer-A1", core_start, 7
        else:
            kind, start, length = "6mer", core_start, 6
        sites.append(
            {
                "class": kind,
                "utr_start_1based": start + 1,
                "utr_end_1based": start + length,
                "length": length,
                "sequence": utr[start : start + length],
            }
        )
    return sites


def read_pass_snvs(path: str, chrom_positions: set[int]) -> dict[int, float]:
    """Return {position: allele frequency} for PASS SNVs inside the given positions."""
    out: dict[int, float] = {}
    counts: dict[int, tuple[int, int]] = {}
    with open(path) as handle:
        for line in handle:
            if line.startswith("#"):
                continue
            fields = line.rstrip("\n").split("\t")
            if len(fields) < 8:
                continue
            pos = int(fields[1])
            if pos not in chrom_positions:
                continue
            ref, alt, filt, info = fields[3], fields[4], fields[6], fields[7]
            if len(ref) != 1 or len(alt) != 1:
                continue
            if filt not in ("PASS", "."):
                continue
            ac = an = 0
            for item in info.split(";"):
                if item.startswith("AC="):
                    ac = int(item[3:])
                elif item.startswith("AN="):
                    an = int(item[3:])
            if ac <= 0 or an <= 0:
                continue
            out[pos] = out.get(pos, 0.0) + ac / an
            prev = counts.get(pos, (0, an))
            counts[pos] = (prev[0] + ac, an)
    read_pass_snvs.last_counts = counts
    return out


def gc_count(seq: str) -> int:
    return sum(1 for base in seq if base in "GC")


def context_expectation(utr: str, variant_by_index: dict[int, float]) -> dict[str, float]:
    """Per-trinucleotide-context probability that a 3' UTR base carries a variant."""
    counts: dict[str, int] = {}
    hits: dict[str, int] = {}
    for i in range(1, len(utr) - 1):
        ctx = utr[i - 1 : i + 2]
        counts[ctx] = counts.get(ctx, 0) + 1
        if i in variant_by_index:
            hits[ctx] = hits.get(ctx, 0) + 1
    return {ctx: hits.get(ctx, 0) / n for ctx, n in counts.items()}


def window_null(
    utr: str,
    variant_by_index: dict[int, float],
    length: int,
    gc: int,
    exclude: set[int],
    cpg_free: bool = False,
) -> dict:
    """Matched-window null. GC count is a composition match, not a mutability match:
    CpG dinucleotides mutate about an order of magnitude faster, so `cpg_free` restricts
    the null to windows without CpG, which is what the five miR-29 sites are."""
    counts = []
    for start in range(0, len(utr) - length + 1):
        idx = range(start, start + length)
        if any(i in exclude for i in idx):
            continue
        window = utr[start : start + length]
        if gc_count(window) != gc:
            continue
        if cpg_free and "CG" in window:
            continue
        counts.append(sum(1 for i in idx if i in variant_by_index))
    if not counts:
        return {"windows": 0}
    return {
        "windows": len(counts),
        "mean_variants": statistics.fmean(counts),
        "windows_with_zero_variants_fraction": sum(1 for c in counts if c == 0)
        / len(counts),
        "distribution": {str(k): counts.count(k) for k in sorted(set(counts))},
    }


def load_scores(path: str) -> dict[int, float]:
    with open(path) as handle:
        payload = json.load(handle)
    return {int(k): v for k, v in payload["scores"].items()}


def conservation_for_sites(
    utr: str,
    positions: list[int],
    sites: list[dict],
    scores: dict[int, float],
    site_indices: set[int],
    threshold: float = 2.0,
) -> dict:
    """Per-site mean score, with a GC- and length-matched window null from the same UTR."""
    utr_scores = [scores[p] for p in positions if p in scores]
    out: dict = {
        "utr_positions_scored": len(utr_scores),
        "utr_mean": statistics.fmean(utr_scores) if utr_scores else None,
        "utr_median": statistics.median(utr_scores) if utr_scores else None,
        "sites": [],
    }
    for site in sites:
        start0 = site["utr_start_1based"] - 1
        idx = list(range(start0, start0 + site["length"]))
        vals = [scores[positions[i]] for i in idx if positions[i] in scores]
        if not vals:
            out["sites"].append({"site": site["utr_start_1based"], "scored": 0})
            continue
        site_mean = statistics.fmean(vals)
        gc = gc_count(site["sequence"])
        null_means = []
        for start in range(0, len(utr) - site["length"] + 1):
            window_idx = range(start, start + site["length"])
            if any(i in site_indices for i in window_idx):
                continue
            if gc_count(utr[start : start + site["length"]]) != gc:
                continue
            window_vals = [
                scores[positions[i]] for i in window_idx if positions[i] in scores
            ]
            if len(window_vals) == site["length"]:
                null_means.append(statistics.fmean(window_vals))
        percentile = (
            sum(1 for m in null_means if m < site_mean) / len(null_means)
            if null_means
            else None
        )
        # How far the conserved sequence extends beyond the site itself. A site whose
        # conservation comes from a wide overlapping element is a different claim from
        # a site that is conserved on its own, so the flanking extent is reported.
        bases_over = sum(1 for v in vals if v > threshold)
        left = right = 0
        i = start0 - 1
        while i >= 0 and scores.get(positions[i], -99) > threshold:
            left += 1
            i -= 1
        i = start0 + site["length"]
        while i < len(utr) and scores.get(positions[i], -99) > threshold:
            right += 1
            i += 1
        def flank_mean(lo: int, hi: int) -> float | None:
            picked = [
                scores[positions[i]]
                for i in range(lo, hi + 1)
                if 0 <= i < len(positions) and positions[i] in scores
            ]
            return statistics.fmean(picked) if picked else None

        out["sites"].append(
            {
                "site": site["utr_start_1based"],
                "class": site["class"],
                "scored": len(vals),
                # A flanking-window mean is more robust than a contiguous run above a
                # threshold, which a single-base dip inside or beside a site breaks.
                "flank_mean_20_upstream": flank_mean(start0 - 20, start0 - 1),
                "flank_mean_20_downstream": flank_mean(
                    start0 + site["length"], start0 + site["length"] + 19
                ),
                "site_bases_above_threshold": bases_over,
                "threshold": threshold,
                "flank_above_threshold_upstream": left,
                "flank_above_threshold_downstream": right,
                "mean": site_mean,
                "min": min(vals),
                "max": max(vals),
                "per_base": vals,
                "matched_windows": len(null_means),
                "matched_window_mean": (
                    statistics.fmean(null_means) if null_means else None
                ),
                "percentile_among_matched_windows": percentile,
            }
        )
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vcf", required=True, help="gnomAD genomes sites VCF slice")
    parser.add_argument("--map", default="research/col5a1-mir29-transcript-map.json")
    parser.add_argument("--transcript", default=TRANSCRIPT)
    parser.add_argument("--json-out")
    parser.add_argument(
        "--cdna-cache", help="optional path to cache the fetched cDNA sequence"
    )
    parser.add_argument("--phylop", help="phyloP window JSON from fetch_ucsc_conservation_window.py")
    parser.add_argument("--phastcons", help="phastCons window JSON")
    args = parser.parse_args(argv)

    record = load_transcript_record(args.map, args.transcript)
    cdna = None
    if args.cdna_cache:
        try:
            with open(args.cdna_cache) as handle:
                cdna = handle.read().strip()
        except FileNotFoundError:
            cdna = None
    if cdna is None:
        cdna = fetch_cdna(args.transcript)
        if args.cdna_cache:
            with open(args.cdna_cache, "w") as handle:
                handle.write(cdna)

    utr = utr3_sequence(cdna, record)
    digest = hashlib.sha256(utr.encode()).hexdigest()
    recorded = record.get("utr3_sha256")
    if recorded and digest != recorded:
        raise SystemExit(
            f"3' UTR checksum {digest} does not match recorded {recorded}; refusing to proceed"
        )

    positions = utr3_genomic_positions(record)
    assert len(positions) == len(utr)
    index_by_position = {p: i for i, p in enumerate(positions)}
    variants_by_position = read_pass_snvs(args.vcf, set(positions))
    variant_by_index = {
        index_by_position[p]: af for p, af in variants_by_position.items()
    }

    sites = find_sites(utr)
    site_indices = {
        i
        for site in sites
        for i in range(site["utr_start_1based"] - 1, site["utr_end_1based"])
    }
    contexts = context_expectation(utr, variant_by_index)

    results = []
    for site in sites:
        start0 = site["utr_start_1based"] - 1
        idx = list(range(start0, start0 + site["length"]))
        observed = [i for i in idx if i in variant_by_index]
        expected = 0.0
        for i in idx:
            if 1 <= i < len(utr) - 1:
                expected += contexts.get(utr[i - 1 : i + 2], 0.0)
        gc = gc_count(site["sequence"])
        null = window_null(utr, variant_by_index, site["length"], gc, site_indices)
        null_cpg_free = window_null(
            utr, variant_by_index, site["length"], gc, site_indices, cpg_free=True
        )
        results.append(
            {
                **site,
                "genomic_start": positions[start0],
                "genomic_end": positions[idx[-1]],
                "observed_variant_positions": len(observed),
                "observed_allele_frequency_sum": sum(
                    variant_by_index[i] for i in observed
                ),
                "expected_variant_positions_context_model": expected,
                "matched_window_null": null,
                "matched_window_null_cpg_free": null_cpg_free,
                "contains_cpg": "CG" in site["sequence"],
                "variants": [
                    {
                        "utr_position_1based": i + 1,
                        "genomic_position": positions[i],
                        "allele_frequency": variant_by_index[i],
                        "allele_count": getattr(read_pass_snvs, "last_counts", {}).get(
                            positions[i], (None, None)
                        )[0],
                        "allele_number": getattr(read_pass_snvs, "last_counts", {}).get(
                            positions[i], (None, None)
                        )[1],
                    }
                    for i in observed
                ],
            }
        )

    summary = {
        "transcript": args.transcript,
        "utr3_length": len(utr),
        "utr3_sha256": digest,
        "utr3_gc_fraction": gc_count(utr) / len(utr),
        "utr3_pass_snv_positions": len(variant_by_index),
        "utr3_variant_positions_per_base": len(variant_by_index) / len(utr),
        "site_count": len(sites),
        "site_classes": {
            cls: sum(1 for s in sites if s["class"] == cls) for cls in SITE_CLASSES
        },
        "sites": results,
    }
    for label, path, threshold in (
        ("phyloP100way", args.phylop, 2.0),
        ("phastCons100way", args.phastcons, 0.8),
    ):
        if path:
            summary.setdefault("conservation", {})[label] = conservation_for_sites(
                utr, positions, sites, load_scores(path), site_indices, threshold
            )
    if args.json_out:
        with open(args.json_out, "w") as handle:
            json.dump(summary, handle, indent=2)
    brief = dict(summary)
    brief["sites"] = [
        {
            k: v
            for k, v in site.items()
            if k not in ("variants", "matched_window_null", "matched_window_null_cpg_free")
        }
        | {"null_mean": site["matched_window_null"].get("mean_variants")}
        for site in results
    ]
    print(json.dumps(brief, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
