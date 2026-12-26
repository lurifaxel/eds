#!/usr/bin/env python3
"""Drive the COL5A1 saturation scan over the whole gene, in resumable time-boxed chunks.

Scoring every substitution in COL5A1 is about 600,000 variants. Measured on four CPUs with
five models and a batch of 96, that is **0.318 s per variant, or roughly 53 hours** — more
than any single run in a session-bound container can hold. This driver exists so the scan
does not have to be held: it walks the gene in blocks, writes every scored variant to a
shard cache keyed by position and base, and stops cleanly when its time budget runs out.
Re-running it continues from the cache, whether that is ten minutes later or on another
machine.

Progress is reported as a fraction of the planned variants, so a long run can be checked
without reading the cache. With `--report-only` nothing is scored and the current progress is
printed, which is the cheap way to ask how far a scan has got.

By default only positions intronic with respect to the MANE transcript are planned, since a
pseudoexon lies inside an intron; `--include-exonic` plans the whole gene instead.

A prediction is not splicing. No variant scored by this driver has been observed in any
person, and nothing it outputs is a statement about anyone.

Usage:
    python3 scripts/run_full_col5a1_saturation.py \
        --fasta data/issue-205-pseudoexon-scan/col5a1_gene_window.fa \
        --window-start 134636724 --gene-start 134641724 --gene-end 134844843 \
        --reference-scores data/issue-205-pseudoexon-scan/reference_scores.npz \
        --cache-dir data/issue-205-pseudoexon-scan/full \
        --time-budget 540
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "3")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

CONTEXT_HALF = 5000  # SpliceAI's flank requirement on each side
BLOCK = 2000  # positions per shard, so a cache file stays small and a run resumes finely
SECONDS_PER_VARIANT = 0.318  # measured: four CPUs, five models, batch of 96


def shard_path(cache_dir: str, block_start: int) -> str:
    return os.path.join(cache_dir, f"block_{block_start}.jsonl")


def blocks(first: int, last: int, size: int = BLOCK) -> list[tuple[int, int]]:
    """The closed intervals the gene is walked in, in genomic order."""
    return [(start, min(start + size - 1, last)) for start in range(first, last + 1, size)]


def block_is_complete(cache_dir: str, block: tuple[int, int], planned: int) -> bool:
    import saturate_col5a1_candidate_windows as sat

    path = shard_path(cache_dir, block[0])
    if not os.path.exists(path):
        return False
    return len(sat.load_cache(path)) >= planned


def supported_range(seq: str, window_start: int) -> tuple[int, int]:
    """The positions this sequence can actually saturate.

    Scoring a variant needs 5,000 bases of real context either side *and* the report radius
    beyond that, because the delta is read up to REPORT_RADIUS away. A sequence fetched with
    only 5,000 bases of flank therefore cannot saturate the first or last REPORT_RADIUS
    positions of the region it covers, which an end-to-end run of this driver discovered the
    hard way. Fetching the flanks 50 bases wider removes the gap; this function states it
    either way rather than letting the run die part-way.
    """
    import saturate_col5a1_candidate_windows as sat

    margin = CONTEXT_HALF + sat.REPORT_RADIUS
    return window_start + margin, window_start + len(seq) - 1 - margin


def plan_block(seq: str, window_start: int, block: tuple[int, int], keep) -> int:
    """How many variants a block plans, counting only positions `keep` admits."""
    import saturate_col5a1_candidate_windows as sat

    return sum(
        1
        for position, _ in sat.planned_variants(seq, window_start, block[0], block[1])
        if keep(position)
    )


def progress(cache_dir: str, plans: dict[tuple[int, int], int]) -> dict:
    import saturate_col5a1_candidate_windows as sat

    scored = 0
    complete = 0
    for block, planned in plans.items():
        path = shard_path(cache_dir, block[0])
        if os.path.exists(path):
            here = len(sat.load_cache(path))
            scored += min(here, planned)
            if here >= planned:
                complete += 1
    planned_total = sum(plans.values())
    return {
        "planned_variants": planned_total,
        "scored_variants": scored,
        "fraction": (scored / planned_total) if planned_total else 1.0,
        "blocks": len(plans),
        "blocks_complete": complete,
        "estimated_hours_remaining": (planned_total - scored) * SECONDS_PER_VARIANT / 3600.0,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fasta", required=True)
    parser.add_argument("--window-start", type=int, required=True)
    parser.add_argument("--gene-start", type=int, required=True)
    parser.add_argument("--gene-end", type=int, required=True)
    parser.add_argument("--reference-scores", required=True)
    parser.add_argument("--cache-dir", required=True)
    parser.add_argument("--transcript", default="ENST00000371817")
    parser.add_argument("--block", type=int, default=BLOCK)
    parser.add_argument("--time-budget", type=int, default=540,
                        help="stop launching new blocks after this many seconds")
    parser.add_argument("--include-exonic", action="store_true")
    parser.add_argument("--report-only", action="store_true")
    parser.add_argument("--json-out")
    args = parser.parse_args(argv)

    import saturate_col5a1_candidate_windows as sat
    import scan_col5a1_pseudoexon_sites as scan

    seq = sat.read_fasta(args.fasta)
    walk = blocks(args.gene_start, args.gene_end, args.block)

    if args.include_exonic:
        def keep(_position: int) -> bool:
            return True
    else:
        exons = scan.exon_intervals(args.transcript)
        spans = [(start, end) for start, end in exons]

        def keep(position: int) -> bool:
            return not any(start <= position <= end for start, end in spans)

    low, high = supported_range(seq, args.window_start)
    outside = [
        position
        for position in range(args.gene_start, args.gene_end + 1)
        if not low <= position <= high and keep(position)
    ]
    base_keep = keep

    def keep(position: int) -> bool:  # noqa: F811 - narrowed, not redefined in spirit
        return base_keep(position) and low <= position <= high

    if outside:
        print(
            f"{len(outside)} planned positions lie within {CONTEXT_HALF + 50} bases of the "
            f"fetched sequence's edge and cannot be saturated from it; they are excluded. "
            f"Fetch the region with flanks of at least {CONTEXT_HALF + 50} bases to cover "
            "the whole gene.",
            file=sys.stderr,
        )

    plans = {
        block: plan_block(seq, args.window_start, block, keep) for block in walk
    }

    if args.report_only:
        report = progress(args.cache_dir, plans)
        report["positions_outside_the_fetched_sequence"] = len(outside)
        text = json.dumps(report, indent=2)
        if args.json_out:
            with open(args.json_out, "w") as handle:
                handle.write(text + "\n")
        print(text)
        return 0

    os.makedirs(args.cache_dir, exist_ok=True)
    started = time.time()
    for block, planned in plans.items():
        if planned == 0 or block_is_complete(args.cache_dir, block, planned):
            continue
        remaining = args.time_budget - (time.time() - started)
        if remaining <= 0:
            print("time budget spent; stopping cleanly", file=sys.stderr)
            break
        budget = max(int(remaining / SECONDS_PER_VARIANT), 1)
        print(f"block {block[0]}-{block[1]}: up to {budget} variants", file=sys.stderr)
        sat.main(
            [
                "--fasta", args.fasta,
                "--window-start", str(args.window_start),
                "--from", str(block[0]),
                "--to", str(block[1]),
                "--cache", shard_path(args.cache_dir, block[0]),
                "--reference-scores", args.reference_scores,
                "--budget", str(budget),
            ]
        )

    report = progress(args.cache_dir, plans)
    report["positions_outside_the_fetched_sequence"] = len(outside)
    text = json.dumps(report, indent=2)
    if args.json_out:
        with open(args.json_out, "w") as handle:
            handle.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
