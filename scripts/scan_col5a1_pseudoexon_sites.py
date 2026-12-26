#!/usr/bin/env python3
"""Score every base of COL5A1 for latent splice-site potential, and pair the results.

A pseudoexon needs two things that the reference genome already half-provides: an acceptor
and, 50 to 250 bases downstream of it, a donor. A single intronic substitution can turn a
near-site into a site, which is what COL5A1 NM_000093.5:c.1774-95C>T does, and `#203`
calibrated SpliceAI against that one experimentally supported case.

Saturation scanning the whole gene is out of reach here: about 600,000 substitutions at five
model passes each, measured at 0.33 s per variant, is roughly 55 hours. But SpliceAI scores
every position of a window in one pass, so the *reference* landscape over the whole gene
costs about 40 windowed passes rather than 600,000. This script runs that exhaustive
reference scan, splits the positions into intronic and exonic by the MANE transcript's exon
structure, and reports where the known pseudoexon's own two sites rank in the intronic
distribution.

That last number decides whether the scan means anything, which is why it is prespecified in
the issue rather than read off afterwards. In the reference the known sites score only 0.0030
(acceptor) and 0.0071 (donor). If those are extreme percentiles of the intronic background,
the reference map is a usable prior for ranking candidates. If they are unremarkable, the
reference map does not find pseudoexons, and saying so is the result.

A prediction is not splicing. Nothing here is observed in any person.

Usage:
    python3 scripts/scan_col5a1_pseudoexon_sites.py \
        --fasta data/issue-205-pseudoexon-scan/col5a1_gene_window.fa \
        --window-start 134636724 --gene-start 134641724 --gene-end 134844843 \
        --transcript ENST00000371817 \
        --npy-out data/issue-205-pseudoexon-scan/reference_scores.npz \
        --json-out data/issue-205-pseudoexon-scan/reference_scan.json
"""

from __future__ import annotations

import argparse
import json
import os
import sys

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "3")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

CONTEXT = 10000  # SpliceAI uses 5000 nt of flanking sequence on each side
CHUNK = 5000  # scored positions per forward pass

# The two sites the minigene experiment in `#203` demonstrated, and the two authentic sites
# that report used as internal positive controls, with the reference scores it recorded.
KNOWN_PSEUDOEXON = {
    "acceptor_position": 134754038,
    "donor_position": 134754176,
    "stored_reference_acceptor": 0.0029563899151980877,
    "stored_reference_donor": 0.00708209490403533,
}
AUTHENTIC_CONTROLS = {
    134754273: ("acceptor", 0.9969072341918945),
    134754326: ("donor", 0.9948114156723022),
}
CONTROL_TOLERANCE = 0.01

MIN_PSEUDOEXON_LENGTH = 50
MAX_PSEUDOEXON_LENGTH = 250


def read_fasta(path: str) -> str:
    with open(path) as handle:
        return "".join(line.strip() for line in handle if not line.startswith(">")).upper()


def scan_reference(seq: str, models, chunk: int = CHUNK, log=print):
    """Acceptor and donor probability for every position of `seq` minus its context.

    The sequence carries CONTEXT // 2 bases of flank on each side; those flanking bases are
    context for the model and are not themselves scored.
    """
    import numpy as np

    from predict_col5a1_intronic_splicing import one_hot

    scored = len(seq) - CONTEXT
    if scored <= 0:
        raise ValueError("sequence is shorter than the model context")
    acceptors = np.zeros(scored, dtype="float32")
    donors = np.zeros(scored, dtype="float32")
    for start in range(0, scored, chunk):
        end = min(start + chunk, scored)
        piece = seq[start : end + CONTEXT]
        encoded = one_hot(piece)
        mean = np.mean([m.predict(encoded, verbose=0)[0] for m in models], axis=0)
        acceptors[start:end] = mean[:, 1]
        donors[start:end] = mean[:, 2]
        log(f"scored {end}/{scored} positions")
    return acceptors, donors


def exon_intervals(transcript: str) -> list[tuple[int, int]]:
    from analyze_col5a1_cassette_exon_frame import fetch_json

    record = fetch_json(f"/lookup/id/{transcript}?expand=1;content-type=application/json")
    return sorted((e["start"], e["end"]) for e in record["Exon"])


def intronic_mask(first_position: int, length: int, exons: list[tuple[int, int]]):
    """True for every scored position that falls outside every exon of the transcript."""
    import numpy as np

    mask = np.ones(length, dtype=bool)
    for start, end in exons:
        lo = max(start - first_position, 0)
        hi = min(end - first_position, length - 1)
        if hi >= lo:
            mask[lo : hi + 1] = False
    return mask


def percentile_of(value: float, population) -> float:
    """Share of the population strictly below `value`, as a percentage."""
    import numpy as np

    return float(np.count_nonzero(population < value)) / float(len(population)) * 100.0


def best_downstream_donor(acceptors, donors, intronic, lo: int, hi: int):
    """For each position, the best donor `lo` to `hi` bases downstream, and where it is.

    Both members of a pair must be intronic; exonic positions are scored but excluded, since
    a pseudoexon by definition lies inside an intron.
    """
    import numpy as np

    masked_donors = np.where(intronic, donors, 0.0).astype("float32")
    n = len(masked_donors)
    best = np.zeros(n, dtype="float32")
    where = np.full(n, -1, dtype="int64")
    for offset in range(lo, hi + 1):
        shifted = np.zeros(n, dtype="float32")
        shifted[: n - offset] = masked_donors[offset:]
        better = shifted > best
        best = np.where(better, shifted, best)
        where = np.where(better, np.arange(n) + offset, where)
    masked_acceptors = np.where(intronic, acceptors, 0.0).astype("float32")
    return masked_acceptors * best, best, where


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fasta", required=True)
    parser.add_argument("--window-start", type=int, required=True)
    parser.add_argument("--gene-start", type=int, required=True)
    parser.add_argument("--gene-end", type=int, required=True)
    parser.add_argument("--transcript", default="ENST00000371817")
    parser.add_argument("--top", type=int, default=50)
    parser.add_argument("--npy-out")
    parser.add_argument("--json-out")
    args = parser.parse_args(argv)

    import numpy as np

    from predict_col5a1_intronic_splicing import load_models

    seq = read_fasta(args.fasta)
    first = args.window_start + CONTEXT // 2
    if first != args.gene_start:
        raise SystemExit(
            f"the window's first scored position is {first}, not the gene start "
            f"{args.gene_start}; the flanks must be exactly {CONTEXT // 2} bases"
        )
    expected = args.gene_end - args.gene_start + 1
    if len(seq) - CONTEXT != expected:
        raise SystemExit(
            f"the window scores {len(seq) - CONTEXT} positions, not the gene's {expected}"
        )

    models = load_models()
    acceptors, donors = scan_reference(seq, models)
    positions = np.arange(first, first + len(acceptors))

    controls = {}
    for position, (kind, stored) in AUTHENTIC_CONTROLS.items():
        index = position - first
        observed = float((acceptors if kind == "acceptor" else donors)[index])
        controls[str(position)] = {
            "kind": kind,
            "stored": stored,
            "observed": observed,
            "within_tolerance": abs(observed - stored) <= CONTROL_TOLERANCE,
        }
    if not all(c["within_tolerance"] for c in controls.values()):
        raise SystemExit(
            "the authentic splice-site controls did not reproduce; this is a configuration "
            f"failure and no result is reported: {json.dumps(controls)}"
        )

    exons = exon_intervals(args.transcript)
    intronic = intronic_mask(first, len(acceptors), exons)
    intronic_acceptors = acceptors[intronic]
    intronic_donors = donors[intronic]

    known = dict(KNOWN_PSEUDOEXON)
    known["observed_reference_acceptor"] = float(
        acceptors[known["acceptor_position"] - first]
    )
    known["observed_reference_donor"] = float(donors[known["donor_position"] - first])
    known["acceptor_percentile_among_intronic"] = percentile_of(
        known["observed_reference_acceptor"], intronic_acceptors
    )
    known["donor_percentile_among_intronic"] = percentile_of(
        known["observed_reference_donor"], intronic_donors
    )
    known["both_above_99_9th_percentile"] = (
        known["acceptor_percentile_among_intronic"] >= 99.9
        and known["donor_percentile_among_intronic"] >= 99.9
    )
    known["either_below_99th_percentile"] = (
        known["acceptor_percentile_among_intronic"] < 99.0
        or known["donor_percentile_among_intronic"] < 99.0
    )

    products, best_donor, donor_index = best_downstream_donor(
        acceptors, donors, intronic, MIN_PSEUDOEXON_LENGTH - 1, MAX_PSEUDOEXON_LENGTH - 1
    )
    order = np.argsort(-products)[: args.top]
    candidates = []
    for i in order:
        if products[i] <= 0:
            continue
        donor_at = int(donor_index[i])
        length = donor_at - int(i) + 1
        candidates.append(
            {
                "acceptor_position": int(positions[i]),
                "donor_position": int(positions[donor_at]),
                "length": length,
                "in_frame": length % 3 == 0,
                "reference_acceptor": float(acceptors[i]),
                "reference_donor": float(best_donor[i]),
                "product": float(products[i]),
            }
        )

    known_rank = int(np.count_nonzero(products > products[known["acceptor_position"] - first]))
    known["pair_product"] = float(products[known["acceptor_position"] - first])
    known["pair_rank_among_all_intronic_acceptors"] = known_rank + 1
    known["pair_best_donor_position"] = int(
        positions[donor_index[known["acceptor_position"] - first]]
    )

    result = {
        "assembly": "GRCh38",
        "gene": [args.gene_start, args.gene_end],
        "transcript": args.transcript,
        "positions_scored": int(len(acceptors)),
        "intronic_positions": int(np.count_nonzero(intronic)),
        "exonic_positions": int(np.count_nonzero(~intronic)),
        "authentic_site_controls": controls,
        "pseudoexon_length_window": [MIN_PSEUDOEXON_LENGTH, MAX_PSEUDOEXON_LENGTH],
        "known_pseudoexon": known,
        "intronic_reference_distribution": {
            kind: {
                "median": float(np.median(values)),
                "percentile_99": float(np.percentile(values, 99)),
                "percentile_99_9": float(np.percentile(values, 99.9)),
                "max": float(values.max()),
                "above_0_5": int(np.count_nonzero(values > 0.5)),
                "above_0_1": int(np.count_nonzero(values > 0.1)),
            }
            for kind, values in (
                ("acceptor", intronic_acceptors),
                ("donor", intronic_donors),
            )
        },
        "top_candidates": candidates,
    }

    if args.npy_out:
        np.savez_compressed(
            args.npy_out, acceptors=acceptors, donors=donors, first_position=first
        )
    text = json.dumps(result, indent=2)
    if args.json_out:
        with open(args.json_out, "w") as handle:
            handle.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
