#!/usr/bin/env python3
"""Cross the saturation scan against ClinVar: which reported variants create a splice site?

The scan says what *could* happen if a given letter changed. ClinVar says which letters have
actually been seen in patients, and what laboratories made of them. Crossing the two turns a
prediction about a hypothetical allele into a statement about a real reported variant.

Three groups matter, and they are kept apart because they answer different questions.

**Unresolved deep-intronic variants** — uncertain significance, conflicting, or unclassified,
more than 50 bases from any MANE exon. These are the targets: someone was sequenced, this was
found, and nobody could say whether it mattered. A high predicted gain here is a concrete
hypothesis about that person's result.

**Benign deep-intronic variants** — these are the control this project has lacked. `#203` and
the scan's own calibration could show that the method finds the one pseudoexon known to be
real, but one positive gives no measure of how often the method calls harmless variants. Several hundred deep-intronic
variants that laboratories have classified benign do: whatever share of them scores above a
threshold is roughly the rate at which that threshold cries wolf.

**Pathogenic variants near exon boundaries** — mostly canonical splice sites, which any
predictor should catch. They check the pipeline rather than testing the hypothesis, and they
are reported separately so they cannot flatter the headline.

Depth matters because a variant two bases from an exon disrupts the existing splice site, a
different and much easier mechanism than creating a new one deep in an intron.

A prediction is not splicing, and a score is not a reclassification. Nothing here changes any
variant's clinical status; that takes evidence this cannot supply.

Usage:
    python3 scripts/crossref_clinvar_splice_candidates.py \
        --clinvar data/issue-205-pseudoexon-scan/clinvar_col5a1.jsonl \
        --scores data/issue-205-pseudoexon-scan/full \
        --exons data/issue-205-pseudoexon-scan/all_annotated_exons.json \
        --fasta data/issue-205-pseudoexon-scan/col5a1_gene_window_wide.fa \
        --window-start 134636674 \
        --json-out data/issue-205-pseudoexon-scan/clinvar_crossref.json
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

MANE = "ENST00000371817"
GENE_START = 134641724
GENE_END = 134844843
DEEP = 50  # bases from any MANE exon, beyond which a variant cannot be disrupting a known site
THRESHOLDS = (0.2, 0.5, 0.8)


def classify(description: str) -> str:
    """ClinVar's free-text classification, grouped. Case folded: 'Likely pathogenic' is one."""
    text = (description or "").lower()
    if "conflicting" in text:
        return "conflicting"
    if "pathogenic" in text:
        return "pathogenic"
    if "benign" in text:
        return "benign"
    return "uncertain"


def mane_exons(path: str) -> list[tuple[int, int]]:
    with open(path) as handle:
        annotated = json.load(handle)
    exons = []
    for interval, transcripts in annotated.items():
        if any(entry[0] == MANE for entry in transcripts):
            start, end = interval.split("-")
            exons.append((int(start), int(end)))
    return sorted(exons)


def distance_to_exon(position: int, exons: list[tuple[int, int]]) -> int:
    """0 inside an exon, otherwise bases to the nearest exon edge."""
    if any(start <= position <= end for start, end in exons):
        return 0
    return min(min(abs(position - start), abs(position - end)) for start, end in exons)


def load_scores(path: str) -> dict[str, dict]:
    """Every scored variant, from a directory of shards or a single cache file."""
    import saturate_col5a1_candidate_windows as sat

    files = (
        sorted(glob.glob(os.path.join(path, "*.jsonl")))
        if os.path.isdir(path)
        else [path]
    )
    scored: dict[str, dict] = {}
    for name in files:
        scored.update(sat.load_cache(name))
    return scored


def best_gain(record: dict) -> float:
    return max(record["acceptor_gain"], record["donor_gain"])


def group_of(row: dict) -> str:
    """Which question a variant speaks to: a target, a control, or a pipeline check.

    Exonic variants are their own group. They are not intronic at all, so calling them
    "near an exon" would quietly pad the near-exon counts with variants this scan never
    looks at — it scores intronic positions only.
    """
    kind = classify(row["classification"])
    if row["distance_to_exon"] == 0:
        unresolved = kind in ("uncertain", "conflicting")
        return "unresolved_exonic" if unresolved else f"{kind}_exonic"
    deep = row["distance_to_exon"] > DEEP
    if kind in ("uncertain", "conflicting"):
        return "unresolved_deep" if deep else "unresolved_near_exon"
    if kind == "benign":
        return "benign_deep" if deep else "benign_near_exon"
    return "pathogenic_deep" if deep else "pathogenic_near_exon"


def positive_call_rates(rows: list[dict]) -> dict:
    """What share of benign deep-intronic variants would each threshold have flagged."""
    controls = [row for row in rows if row["group"] == "benign_deep" and "gain" in row]
    rates = {}
    for threshold in THRESHOLDS:
        above = sum(1 for row in controls if row["gain"] > threshold)
        rates[str(threshold)] = {
            "above": above,
            "of": len(controls),
            "rate": (above / len(controls)) if controls else None,
        }
    return rates


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--clinvar", required=True)
    parser.add_argument("--scores", required=True)
    parser.add_argument("--exons", required=True)
    parser.add_argument("--fasta")
    parser.add_argument("--window-start", type=int)
    parser.add_argument("--json-out")
    args = parser.parse_args(argv)

    import saturate_col5a1_candidate_windows as sat

    exons = mane_exons(args.exons)
    scored = load_scores(args.scores)

    sequence = None
    if args.fasta and args.window_start:
        sequence = sat.read_fasta(args.fasta)

    rows = []
    mismatches = []
    with open(args.clinvar) as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            record = json.loads(line)
            position = record["position"]
            if not GENE_START <= position <= GENE_END:
                continue
            if sequence is not None:
                expected = sequence[position - args.window_start]
                if expected != record["ref"]:
                    # ClinVar's reference base must match the sequence everything was scored
                    # against. A mismatch means the two are not describing the same position,
                    # so the variant is excluded rather than joined on a coincidence.
                    mismatches.append(
                        {"position": position, "clinvar_ref": record["ref"],
                         "sequence": expected, "name": record["name"]}
                    )
                    continue
            row = {
                "position": position,
                "ref": record["ref"],
                "alt": record["alt"],
                "name": record["name"],
                "clinvar_accession": record["clinvar_accession"],
                "classification": record["classification"],
                "review_status": record["review_status"],
                "conditions": record["conditions"],
                "distance_to_exon": distance_to_exon(position, exons),
            }
            row["group"] = group_of(row)
            scored_record = scored.get(sat.variant_key(position, record["alt"]))
            if scored_record is not None:
                row["gain"] = best_gain(scored_record)
                row["acceptor_gain"] = scored_record["acceptor_gain"]
                row["donor_gain"] = scored_record["donor_gain"]
                row["new_site_position"] = (
                    scored_record["acceptor_gain_position"]
                    if scored_record["acceptor_gain"] >= scored_record["donor_gain"]
                    else scored_record["donor_gain_position"]
                )
            rows.append(row)

    groups = {}
    for row in rows:
        entry = groups.setdefault(row["group"], {"variants": 0, "scored": 0})
        entry["variants"] += 1
        entry["scored"] += 1 if "gain" in row else 0

    ranked = sorted(
        (row for row in rows if "gain" in row and row["group"].startswith("unresolved")),
        key=lambda row: -row["gain"],
    )
    pathogenic = sorted(
        (row for row in rows if "gain" in row and row["group"].startswith("pathogenic")),
        key=lambda row: -row["gain"],
    )

    result = {
        "clinvar_variants_in_gene": len(rows),
        "scored_so_far": sum(1 for row in rows if "gain" in row),
        "reference_mismatches_excluded": len(mismatches),
        "deep_intronic_threshold": DEEP,
        "groups": groups,
        "positive_call_rate_among_benign_labelled_deep_intronic": positive_call_rates(rows),
        "top_unresolved": ranked[:40],
        "pathogenic_for_comparison": pathogenic[:20],
    }
    text = json.dumps(result, indent=2)
    if args.json_out:
        with open(args.json_out, "w") as handle:
            handle.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
