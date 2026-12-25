#!/usr/bin/env python3
"""Score a COL5A1 intronic variant with SpliceAI and compare it with the reported pseudoexon.

The variant COL5A1 NM_000093.5:c.1774-95C>T was shown by a minigene assay to cause
inclusion of a 139-bp pseudoexon from intron 15 (PMC13181039). That paper states that
"bioinformatic prediction indicated a possible splicing alteration", which prompted the
functional work, but it names no predictor and reports no scores. This script therefore
asks a specific, answerable question: does a standard, named predictor recover the cryptic
sites that the experiment demonstrated, at scores that can be quoted?

SpliceAI is run on the reference and variant sequence over a window around the variant,
and acceptor and donor probabilities are reported per position, together with the gains
and losses the model predicts. A prediction is not splicing, and a minigene in HEK293T
cells is not patient RNA: this script calibrates a predictor, it does not test a variant.

Usage:
    python3 scripts/predict_col5a1_intronic_splicing.py \
        --fasta data/issue-203-splice/col5a1_intron15_window.fa \
        --window-start 134744179 --variant-position 134754178 \
        --ref C --alt T --json-out data/issue-203-splice/spliceai.json
"""

from __future__ import annotations

import argparse
import json
import os
import sys

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "3")

CONTEXT = 10000  # SpliceAI uses 5000 nt of flanking sequence on each side


def read_fasta(path: str) -> str:
    with open(path) as handle:
        return "".join(
            line.strip() for line in handle if not line.startswith(">")
        ).upper()


def one_hot(seq: str):
    import numpy as np

    mapping = {"N": 0, "A": 1, "C": 2, "G": 3, "T": 4}
    codes = np.asarray([mapping.get(base, 0) for base in seq])
    table = np.asarray(
        [[0, 0, 0, 0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]],
        dtype="float32",
    )
    return table[codes][None, :, :]


def load_models():
    from keras.models import load_model

    try:
        from importlib.resources import files

        base = files("spliceai") / "models"
        paths = [str(base / f"spliceai{i}.h5") for i in range(1, 6)]
    except Exception:  # pragma: no cover - fallback for older packaging
        from pkg_resources import resource_filename

        paths = [
            resource_filename("spliceai", f"models/spliceai{i}.h5") for i in range(1, 6)
        ]
    return [load_model(path, compile=False) for path in paths]


def predict(models, seq: str):
    """Mean acceptor and donor probability per position, for the sequence minus context."""
    import numpy as np

    encoded = one_hot(seq)
    outputs = [model.predict(encoded, verbose=0)[0] for model in models]
    mean = np.mean(outputs, axis=0)
    return mean[:, 1], mean[:, 2]  # acceptor, donor


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fasta", required=True, help="reference window, plus strand")
    parser.add_argument(
        "--window-start", type=int, required=True, help="1-based genomic start of the window"
    )
    parser.add_argument("--variant-position", type=int, required=True)
    parser.add_argument("--ref", required=True)
    parser.add_argument("--alt", required=True)
    parser.add_argument(
        "--report-start", type=int, help="1-based genomic start of the reported interval"
    )
    parser.add_argument("--report-end", type=int)
    parser.add_argument(
        "--positions",
        nargs="*",
        type=int,
        default=[],
        help="genomic positions to report absolute reference and variant scores for, "
        "including authentic splice sites used as internal positive controls",
    )
    parser.add_argument("--json-out")
    args = parser.parse_args(argv)

    import numpy as np

    seq = read_fasta(args.fasta)
    offset = args.variant_position - args.window_start
    if seq[offset] != args.ref:
        raise SystemExit(
            f"reference base at {args.variant_position} is {seq[offset]}, not {args.ref}"
        )
    if len(seq) < CONTEXT + 1:
        raise SystemExit("window is shorter than the model context")

    alt_seq = seq[:offset] + args.alt + seq[offset + 1 :]

    models = load_models()
    ref_acc, ref_don = predict(models, seq)
    alt_acc, alt_don = predict(models, alt_seq)

    first = args.window_start + CONTEXT // 2
    positions = np.arange(first, first + len(ref_acc))

    def top(delta, kind: str, n: int = 8):
        order = np.argsort(-np.abs(delta))[:n]
        return [
            {
                "genomic_position": int(positions[i]),
                "distance_from_variant": int(positions[i] - args.variant_position),
                "delta": float(delta[i]),
                "kind": kind,
            }
            for i in order
            if abs(delta[i]) > 0.01
        ]

    d_acc = alt_acc - ref_acc
    d_don = alt_don - ref_don

    report_window = None
    if args.report_start and args.report_end:
        mask = (positions >= args.report_start - 5) & (positions <= args.report_end + 5)
        report_window = {
            "interval": [args.report_start, args.report_end],
            "max_ref_acceptor": float(ref_acc[mask].max()),
            "max_alt_acceptor": float(alt_acc[mask].max()),
            "max_ref_donor": float(ref_don[mask].max()),
            "max_alt_donor": float(alt_don[mask].max()),
            "argmax_alt_acceptor": int(positions[mask][alt_acc[mask].argmax()]),
            "argmax_alt_donor": int(positions[mask][alt_don[mask].argmax()]),
            "note": "the interval is padded by five bases on each side, so an argmax "
            "may fall just outside the interval named here",
        }

    index_of = {int(p): i for i, p in enumerate(positions)}
    absolute = {}
    for wanted in args.positions:
        if wanted in index_of:
            i = index_of[wanted]
            absolute[str(wanted)] = {
                "ref_acceptor": float(ref_acc[i]),
                "alt_acceptor": float(alt_acc[i]),
                "ref_donor": float(ref_don[i]),
                "alt_donor": float(alt_don[i]),
            }
        else:
            absolute[str(wanted)] = "outside the scored window"

    summary = {
        "variant": {
            "position": args.variant_position,
            "ref": args.ref,
            "alt": args.alt,
        },
        "window": {"start": args.window_start, "length": len(seq)},
        "scored_positions": int(len(ref_acc)),
        "delta_acceptor_gain_max": float(d_acc.max()),
        "delta_acceptor_loss_max": float(-d_acc.min()),
        "delta_donor_gain_max": float(d_don.max()),
        "delta_donor_loss_max": float(-d_don.min()),
        "top_acceptor_changes": top(d_acc, "acceptor"),
        "top_donor_changes": top(d_don, "donor"),
        "reported_pseudoexon_window": report_window,
        "absolute_scores_at_named_positions": absolute,
        "model": "SpliceAI 1.3.1, mean of the five released models",
    }
    if args.json_out:
        with open(args.json_out, "w") as handle:
            json.dump(summary, handle, indent=2)
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
