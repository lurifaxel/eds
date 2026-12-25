#!/usr/bin/env python3
"""Saturation-scan chosen COL5A1 intronic windows for substitutions that create splice sites.

The reference scan in `scan_col5a1_pseudoexon_sites.py` says where the gene already carries
half-formed acceptor-donor pairs. This script asks the next question for a chosen window: which
single substitution, if any, would finish the job. Every alternative base at every position of
the window is scored against the reference, and the largest acceptor and donor gains within 50
nt are reported, which is the quantity SpliceAI's published thresholds are defined on.

Scoring is the expensive part — five models per variant — so the work is batched and cached.
The cache is a JSONL file keyed by position and alternative base: re-running the same window
costs nothing for variants already scored, which is what makes a long scan survivable in
chunks. `--budget` stops a run after a stated number of newly scored variants so that a single
invocation finishes inside a time limit, and the next invocation resumes where it stopped.

A prediction is not splicing. No variant scored here has been observed in any person, and a
high score is a hypothesis for future authorised work, nothing more.

Usage:
    python3 scripts/saturate_col5a1_candidate_windows.py \
        --fasta data/issue-205-pseudoexon-scan/col5a1_gene_window.fa \
        --window-start 134636724 --from 134754000 --to 134754220 \
        --cache data/issue-205-pseudoexon-scan/saturation.jsonl --budget 1200
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "3")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

CONTEXT = 10000
REPORT_RADIUS = 50  # SpliceAI's thresholds are defined on deltas within 50 nt of the variant
BASES = ("A", "C", "G", "T")
BATCH = 96  # measured fastest of 32, 64 and 96 on four CPUs: 0.318 s per variant


def variant_key(position: int, alt: str) -> str:
    return f"{position}{alt}"


def load_cache(path: str) -> dict:
    if not path or not os.path.exists(path):
        return {}
    cached = {}
    with open(path) as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            record = json.loads(line)
            cached[variant_key(record["position"], record["alt"])] = record
    return cached


def append_cache(path: str, records: list[dict]) -> None:
    if not path or not records:
        return
    with open(path, "a") as handle:
        for record in records:
            handle.write(json.dumps(record) + "\n")


def planned_variants(seq: str, window_start: int, first: int, last: int) -> list[tuple[int, str]]:
    """Every alternative base at every position of the closed interval [first, last]."""
    plan = []
    for position in range(first, last + 1):
        ref = seq[position - window_start]
        for alt in BASES:
            if alt != ref:
                plan.append((position, alt))
    return plan


def score_batch(models, sequences: list[str]):
    """Mean acceptor and donor probability per position for each sequence in the batch."""
    import numpy as np

    from predict_col5a1_intronic_splicing import one_hot

    encoded = np.concatenate([one_hot(s) for s in sequences], axis=0)
    outputs = [model.predict(encoded, verbose=0) for model in models]
    mean = np.mean(outputs, axis=0)
    return mean[:, :, 1], mean[:, :, 2]


def summarise_variant(position: int, ref: str, alt: str, first_scored: int,
                      ref_acc, ref_don, alt_acc, alt_don) -> dict:
    """Largest acceptor and donor gain and loss within REPORT_RADIUS of the variant."""
    import numpy as np

    index = position - first_scored
    lo = max(index - REPORT_RADIUS, 0)
    hi = min(index + REPORT_RADIUS, len(ref_acc) - 1)
    acc_delta = alt_acc[lo : hi + 1] - ref_acc[lo : hi + 1]
    don_delta = alt_don[lo : hi + 1] - ref_don[lo : hi + 1]
    acc_gain = int(np.argmax(acc_delta))
    don_gain = int(np.argmax(don_delta))
    return {
        "position": position,
        "ref": ref,
        "alt": alt,
        "acceptor_gain": float(acc_delta[acc_gain]),
        "acceptor_gain_position": first_scored + lo + acc_gain,
        "donor_gain": float(don_delta[don_gain]),
        "donor_gain_position": first_scored + lo + don_gain,
        "acceptor_loss": float(-acc_delta.min()),
        "donor_loss": float(-don_delta.min()),
    }


def read_fasta(path: str) -> str:
    with open(path) as handle:
        return "".join(line.strip() for line in handle if not line.startswith(">")).upper()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fasta", required=True)
    parser.add_argument("--window-start", type=int, required=True)
    parser.add_argument("--from", dest="first", type=int, required=True)
    parser.add_argument("--to", dest="last", type=int, required=True)
    parser.add_argument("--cache", required=True)
    parser.add_argument(
        "--reference-scores",
        help="npz written by scan_col5a1_pseudoexon_sites.py. Given, the reference half of "
        "each delta is read from it instead of being recomputed, which halves the work. The "
        "first batch is still recomputed and checked against it.",
    )
    parser.add_argument("--budget", type=int, default=1200,
                        help="stop after this many newly scored variants")
    parser.add_argument("--batch", type=int, default=BATCH)
    parser.add_argument("--json-out")
    args = parser.parse_args(argv)

    seq = read_fasta(args.fasta)
    cached = load_cache(args.cache)
    plan = planned_variants(seq, args.window_start, args.first, args.last)
    todo = [(p, a) for p, a in plan if variant_key(p, a) not in cached]
    print(f"{len(plan)} variants in the window, {len(plan) - len(todo)} cached, "
          f"{len(todo)} to score, budget {args.budget}", file=sys.stderr)

    if todo:
        from predict_col5a1_intronic_splicing import load_models

        models = load_models()
        # Every variant in the window is scored on a window of its own, so the reference
        # scores differ per variant and cannot be computed once for the whole interval.
        stored = None
        if args.reference_scores:
            import numpy as np

            loaded = np.load(args.reference_scores)
            stored = {
                "acceptors": loaded["acceptors"],
                "donors": loaded["donors"],
                "first": int(loaded["first_position"]),
            }

        started = time.time()
        done = 0
        checked_against_stored = False
        for start in range(0, min(len(todo), args.budget), args.batch):
            group = todo[start : start + args.batch]
            refs, alts, firsts = [], [], []
            for position, alt in group:
                offset = position - args.window_start
                lo = offset - CONTEXT // 2 - REPORT_RADIUS
                hi = offset + CONTEXT // 2 + REPORT_RADIUS
                if lo < 0 or hi >= len(seq):
                    raise SystemExit(
                        f"position {position} is too close to the edge of the fetched window"
                    )
                reference = seq[lo : hi + 1]
                refs.append(reference)
                cut = offset - lo
                alts.append(reference[:cut] + alt + reference[cut + 1 :])
                firsts.append(position - REPORT_RADIUS)
            alt_acc, alt_don = score_batch(models, alts)

            # Can the stored reference cover every member of this batch? A variant within
            # REPORT_RADIUS of the stored scan's own first or last position needs scores the
            # scan never computed, so the stored array is not usable for it and the reference
            # is recomputed instead. Silently slicing out of range would compare a delta
            # against the wrong positions.
            width = 2 * REPORT_RADIUS + 1
            usable = stored is not None and all(
                0 <= first_scored - stored["first"]
                and first_scored - stored["first"] + width <= len(stored["acceptors"])
                for first_scored in firsts
            )
            if not usable or not checked_against_stored:
                # Recompute the reference for this batch. Against a stored scan this is a
                # one-off agreement check: a SpliceAI score for a position depends only on
                # its 5,000 flanking bases either side, so a position scored inside a 5 kb
                # gene chunk and the same position scored inside a variant window must agree.
                # If that were wrong, every delta would be wrong.
                ref_acc, ref_don = score_batch(models, refs)
            if usable:
                import numpy as np

                taken_acc, taken_don = [], []
                for first_scored in firsts:
                    lo = first_scored - stored["first"]
                    taken_acc.append(stored["acceptors"][lo : lo + width])
                    taken_don.append(stored["donors"][lo : lo + width])
                taken_acc = np.asarray(taken_acc)
                taken_don = np.asarray(taken_don)
                if not checked_against_stored:
                    worst = max(
                        float(np.abs(taken_acc - ref_acc[:, : taken_acc.shape[1]]).max()),
                        float(np.abs(taken_don - ref_don[:, : taken_don.shape[1]]).max()),
                    )
                    if worst > 1e-5:
                        raise SystemExit(
                            "the stored reference scan disagrees with the reference "
                            f"recomputed in the variant window by {worst:.3g}; the stored "
                            "scores cannot be reused and the run is stopped"
                        )
                    print(
                        f"stored reference agrees with a recomputed batch to {worst:.3g}",
                        file=sys.stderr,
                    )
                    checked_against_stored = True
                ref_acc, ref_don = taken_acc, taken_don
            records = [
                summarise_variant(
                    position, seq[position - args.window_start], alt, firsts[i],
                    ref_acc[i], ref_don[i], alt_acc[i], alt_don[i],
                )
                for i, (position, alt) in enumerate(group)
            ]
            append_cache(args.cache, records)
            for record in records:
                cached[variant_key(record["position"], record["alt"])] = record
            done += len(group)
            rate = (time.time() - started) / done
            print(f"scored {done} variants, {rate:.2f} s each", file=sys.stderr)

    scored = [cached[variant_key(p, a)] for p, a in plan if variant_key(p, a) in cached]
    by_gain = sorted(
        scored, key=lambda r: -max(r["acceptor_gain"], r["donor_gain"])
    )
    result = {
        "window": [args.first, args.last],
        "variants_in_window": len(plan),
        "variants_scored": len(scored),
        "complete": len(scored) == len(plan),
        "report_radius": REPORT_RADIUS,
        "top_by_gain": by_gain[:25],
    }
    text = json.dumps(result, indent=2)
    if args.json_out:
        with open(args.json_out, "w") as handle:
            handle.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
