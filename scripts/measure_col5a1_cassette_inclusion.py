#!/usr/bin/env python3
"""Measure how much COL5A1 transcript takes the unproductive cassette path, per tissue.

GTEx v10 publishes per-sample junction read counts openly, so the *pooled* share of transcript
on a splicing path can be measured without the individual-level genotypes that stratifying by
a variant would need (those are controlled access through dbGaP). This script reads the
extracted junction rows and the public sample annotations and reports, per tissue, the share of
spliced reads at the COL5A1 exon-64 region that enter the cassette exon.

**Junction coordinate convention here is not the one in the sQTL phenotype ids.** In the
junction matrix a row named ``chr:start-end:+`` gives the intron's own first and last base. The
LeafCutter ids in the sQTL files instead give the flanking exons' inner bases. The two differ by
one at each end, and mixing them silently returns nothing, because the wrong name is simply
absent from the matrix.

**One inclusion junction cannot be measured at all.** The matrix holds annotated junctions only.
The cassette's downstream junction, intron chr9:134,832,892-134,834,970, is in no annotated
transcript and is therefore absent from the file. Its acceptor-side partner, intron
chr9:134,830,177-134,832,741, *is* annotated, on the retained-intron transcript ENST00000465877,
and is present. So the inclusion share computed here is one-sided: it is the fraction of reads
leaving the alternative exon-64 donor that enter the cassette, and it assumes without showing
that transcripts entering the cassette also leave it. That absence is itself consistent with the
donor being unannotated; it is not evidence that the junction is unused.

Only aggregate read counts are read. No individual-level data are involved.

Usage:
    python3 scripts/measure_col5a1_cassette_inclusion.py \\
        --rows data/gtex-dose-anchor-psi/rows.tsv \\
        --header data/gtex-dose-anchor-psi/header.tsv \\
        --attributes data/gtex-dose-anchor-psi/sample_attributes.txt \\
        --json-out data/gtex-dose-anchor-psi/cassette_inclusion.json
"""

from __future__ import annotations

import argparse
import csv
import json
import statistics

# Paths through the COL5A1 exon-64 region, named by the intron's own first and last base.
CASSETTE_ENTRY = "chr9:134830177-134832741:+"   # alternative exon 64 -> cassette exon
SKIP_FROM_ALT = "chr9:134830177-134834970:+"    # alternative exon 64 -> exon 65, cassette skipped
SKIP_FROM_MANE = "chr9:134830045-134834970:+"   # MANE exon 64 -> exon 65, the reference path
UNMEASURABLE_EXIT = "chr9:134832892-134834970:+"  # cassette -> exon 65; unannotated, absent

MIN_READS = 20  # a sample with fewer spliced reads over the region gives no usable share


def load_counts(rows_path: str, header_path: str) -> tuple[list[str], dict[str, list[int]]]:
    with open(header_path) as handle:
        columns = handle.readline().rstrip("\n").split("\t")
    samples = columns[2:]
    counts: dict[str, list[int]] = {}
    with open(rows_path) as handle:
        for line in handle:
            fields = line.rstrip("\n").split("\t")
            values = [int(float(value)) for value in fields[2:]]
            if len(values) != len(samples):
                raise ValueError(
                    f"{fields[0]} has {len(values)} values but the header names {len(samples)} "
                    "samples; the row and header files do not come from the same matrix"
                )
            counts[fields[0]] = values
    return samples, counts


def load_tissues(attributes_path: str) -> dict[str, str]:
    with open(attributes_path) as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        return {
            row["SAMPID"]: row["SMTSD"]
            for row in reader
            if row.get("SMAFRZE") == "RNASEQ"
        }


def per_sample_shares(
    samples: list[str], counts: dict[str, list[int]], tissues: dict[str, str]
) -> dict[str, list[tuple[float, int]]]:
    """Per tissue, the (inclusion share, total reads) of every sample with enough coverage."""
    entry = counts[CASSETTE_ENTRY]
    skip_alt = counts.get(SKIP_FROM_ALT, [0] * len(samples))
    skip_mane = counts.get(SKIP_FROM_MANE, [0] * len(samples))
    by_tissue: dict[str, list[tuple[float, int]]] = {}
    for index, sample in enumerate(samples):
        tissue = tissues.get(sample)
        if tissue is None:
            continue
        total = entry[index] + skip_alt[index] + skip_mane[index]
        if total < MIN_READS:
            continue
        by_tissue.setdefault(tissue, []).append((entry[index] / total, total))
    return by_tissue


# Flux targets to report a required differential-decay ratio for. A steady-state share says
# how much of the *surviving* RNA takes the unproductive path, not how much transcript was
# diverted into it, because an isoform with a stop at codon 4 is an NMD substrate and NMD
# substrates are under-represented in RNA-seq in proportion to how fast they are destroyed.
FLUX_TARGETS = (0.05, 0.10, 0.20, 0.50)


def required_differential_decay(share: float, flux: float) -> float | None:
    """Fold-faster decay of the unproductive isoform implied by a steady-state share.

    With steady-state abundances u and p, decay rates d_u and d_p and synthesis rates U and
    P, steady state gives u = U / d_u and p = P / d_p, so

        share / (1 - share) = (U / P) * (d_p / d_u)

    and therefore the synthesis-level flux fraction F satisfies

        F / (1 - F) = r * share / (1 - share),   r = d_u / d_p.

    Inverting that gives the ratio r that the observed share would have to hide for the
    diverted flux to be `flux`. r = 1 is equal decay, where the share is the flux. Returns
    None where the question is undefined (a share of zero carries no information about flux,
    and a flux of 1 would need an infinite ratio).
    """
    if not 0.0 < share < 1.0 or not 0.0 < flux < 1.0:
        return None
    return (flux / (1.0 - flux)) / (share / (1.0 - share))


def summarise(by_tissue: dict[str, list[tuple[float, int]]]) -> dict:
    report = {}
    for tissue, observations in by_tissue.items():
        shares = [share for share, _ in observations]
        reads = [total for _, total in observations]
        report[tissue] = {
            "samples": len(shares),
            "median_inclusion_share": round(statistics.median(shares), 5),
            "mean_inclusion_share": round(statistics.fmean(shares), 5),
            "max_inclusion_share": round(max(shares), 5),
            "samples_above_5_percent": sum(1 for share in shares if share > 0.05),
            "median_spliced_reads_over_region": int(statistics.median(reads)),
            # What the median share would have to be hiding for the *flux* into the
            # unproductive path to reach each target. These are not measurements; they state
            # what the steady-state number cannot settle on its own.
            "differential_decay_required_for_flux": {
                f"{int(target * 100)}_percent": (
                    None
                    if (ratio := required_differential_decay(
                        statistics.median(shares), target
                    )) is None
                    else round(ratio, 1)
                )
                for target in FLUX_TARGETS
            },
        }
    return dict(
        sorted(report.items(), key=lambda item: -item[1]["median_inclusion_share"])
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", required=True)
    parser.add_argument("--header", required=True)
    parser.add_argument("--attributes", required=True)
    parser.add_argument("--json-out")
    args = parser.parse_args(argv)

    samples, counts = load_counts(args.rows, args.header)
    if CASSETTE_ENTRY not in counts:
        raise SystemExit(f"{CASSETTE_ENTRY} is not among the extracted rows")
    tissues = load_tissues(args.attributes)
    by_tissue = per_sample_shares(samples, counts, tissues)

    result = {
        "definition": (
            "inclusion share = reads on the cassette entry junction divided by reads on that "
            "junction plus both cassette-skipping junctions"
        ),
        "junctions": {
            "cassette_entry": CASSETTE_ENTRY,
            "skip_from_alternative_exon_64": SKIP_FROM_ALT,
            "skip_from_mane_exon_64": SKIP_FROM_MANE,
            "cassette_exit_absent_from_the_matrix": UNMEASURABLE_EXIT,
        },
        "minimum_reads_per_sample": MIN_READS,
        "samples_in_matrix": len(samples),
        "tissues": summarise(by_tissue),
    }
    text = json.dumps(result, indent=2)
    if args.json_out:
        with open(args.json_out, "w") as handle:
            handle.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
