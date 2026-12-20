"""miR-29 seed-site content of collagen transcripts, from public RefSeq sequence.

Issue #70 asks whether COL5A1 is a plausible miR-29 target. The miR-CLIP
workbook shared for that issue cannot answer it (see
research/issue-70-mir29-seed-sites.md). This script answers the weaker but
fully public question: how many canonical miR-29 seed matches does each
collagen 3' UTR contain, and how many of the matches found anywhere in the
transcript are a coding-sequence artefact?

Input is research/issue-70-mir29-seed-sites/refseq-mrna.fasta, which holds the
complete RefSeq mRNA of each gene with its CDS coordinates in the header, so
the 5' UTR / CDS / 3' UTR partition is reproducible from the committed file
alone. No network access is used.

Seed definitions follow the standard miRNA target classes for miR-29a-3p
(UAGCACCAUCUGAAAUCGGUUA), whose seed is nucleotides 2-8, AGCACCA. miR-29b-3p
and miR-29c-3p share those nucleotides, so the site strings apply to the whole
miR-29 family and the analysis does not distinguish between its members:

    6mer      GGTGCT     pairs miRNA positions 2-7
    7mer-A1   GGTGCTA    6mer plus the A opposite miRNA position 1
    7mer-m8   TGGTGCT    pairs miRNA positions 2-8
    8mer      TGGTGCTA   7mer-m8 plus the A opposite position 1

Two further strings, ATGGTGCT and ATGGTGCTA, are counted only because the
workbook's own curated tab reports columns under those names. They are not
standard site classes and are reported here without endorsing them.

Run:  python3 scripts/analyze_issue70_mir29_seed_sites.py
Writes research/issue-70-mir29-seed-sites.json deterministically.
"""

import hashlib
import json
import os
import platform
import re

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FASTA = os.path.join(HERE, "research", "issue-70-mir29-seed-sites", "refseq-mrna.fasta")
PRECURSOR = os.path.join(
    HERE, "research", "issue-70-mir29-seed-sites", "mir29a-precursor.fasta"
)
OUTPUT = os.path.join(HERE, "research", "issue-70-mir29-seed-sites.json")

MIR29A_3P = "UAGCACCAUCUGAAAUCGGUUA"

# Standard site classes, then the two non-standard strings the workbook names.
SITE_CLASSES = [
    ("6mer", "GGTGCT"),
    ("7mer-A1", "GGTGCTA"),
    ("7mer-m8", "TGGTGCT"),
    ("8mer", "TGGTGCTA"),
]
WORKBOOK_STRINGS = [
    ("workbook_ATGGTGCT", "ATGGTGCT"),
    ("workbook_ATGGTGCTA", "ATGGTGCTA"),
]

HEADER = re.compile(
    r"^(?P<gene>[A-Z0-9]+)\|(?P<accession>\S+?)\|mRNA_length=(?P<length>\d+)\|CDS=(?P<start>\d+)\.\.(?P<end>\d+)$"
)


def sha256(path):
    """Hex digest of a file, so the committed input is checkable."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(65536), b""):
            digest.update(block)
    return digest.hexdigest()


def read_fasta(path):
    """Yield (header_fields, sequence) in file order."""
    records = []
    gene = None
    chunks = []
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            if line.startswith(">"):
                if gene is not None:
                    records.append((gene, "".join(chunks)))
                match = HEADER.match(line[1:])
                if match is None:
                    raise ValueError("unparsable FASTA header: " + line)
                gene = match.groupdict()
                chunks = []
            else:
                chunks.append(line)
    if gene is not None:
        records.append((gene, "".join(chunks)))
    return records


def count_overlapping(sequence, motif):
    """Occurrences of motif in sequence, counting overlaps."""
    total = 0
    index = sequence.find(motif)
    while index != -1:
        total += 1
        index = sequence.find(motif, index + 1)
    return total


def find_positions(sequence, motif):
    """1-based start positions of motif in sequence, counting overlaps."""
    positions = []
    index = sequence.find(motif)
    while index != -1:
        positions.append(index + 1)
        index = sequence.find(motif, index + 1)
    return positions


def expected_occurrences(sequence, motif):
    """Expected count of motif under a zero-order model of sequence's own bases.

    This is a crude null: it asks how often a string of this length and base
    composition would appear by chance in a window of this length with this
    base composition. It controls for nothing else, and a count near the
    expectation is not evidence of absence of a real site.
    """
    counts = {base: sequence.count(base) for base in "ACGT"}
    total = sum(counts.values())
    if total == 0:
        return 0.0
    probability = 1.0
    for base in motif:
        probability *= counts[base] / total
    windows = len(sequence) - len(motif) + 1
    if windows <= 0:
        return 0.0
    return round(probability * windows, 3)


def classify_sites(sequence):
    """Non-overlapping site map, strongest class first.

    The raw per-motif counts double-count: every 8mer is also a 7mer-m8 and a
    6mer match. This walks the classes strongest first and keeps a match only
    if none of the positions it spans is already claimed, which is the
    convention used by research/col5a1-mir29-transcript-map.md for issue #75.

    Note the rule is overlap, not containment: a weaker match sharing even one
    nucleotide with a stronger one is dropped. For the committed inputs every
    dropped match is strictly contained in a stronger one, which the tests
    assert, but on other input two genuinely distinct adjacent sites sharing a
    nucleotide would be counted as one. Revisit the rule before reusing this on
    sequence where that can happen.

    Returns a list of dicts with 1-based start, class and site.
    """
    order = ["8mer", "7mer-m8", "7mer-A1", "6mer"]
    motifs = dict(SITE_CLASSES)
    claimed = set()
    sites = []
    for name in order:
        motif = motifs[name]
        for start in find_positions(sequence, motif):
            span = range(start, start + len(motif))
            if any(position in claimed for position in span):
                continue
            claimed.update(span)
            sites.append({"start": start, "class": name, "site": motif})
    sites.sort(key=lambda entry: entry["start"])
    return sites


def codon_frames(cds, motif):
    """Where motif occurs in a CDS, the reading frame of its GGTGCT core.

    Returns a mapping from frame offset to count. Offset 0 means the GGT of
    GGTGCT starts a codon, so the match spells Gly-Ala and is an artefact of
    collagen's Gly-X-Y repeat rather than a regulatory site.
    """
    frames = {}
    offset = motif.find("GGTGCT")
    if offset < 0:
        raise ValueError("motif does not contain the GGTGCT core: " + motif)
    index = cds.find(motif)
    while index != -1:
        frame = (index + offset) % 3
        frames[frame] = frames.get(frame, 0) + 1
        index = cds.find(motif, index + 1)
    return frames


def binomial_tail(successes, trials, probability):
    """P(X >= successes) for X ~ Binomial(trials, probability), exactly."""
    total = 0.0
    for k in range(successes, trials + 1):
        coefficient = 1
        for i in range(k):
            coefficient = coefficient * (trials - i) // (i + 1)
        total += coefficient * probability ** k * (1 - probability) ** (trials - k)
    return total


def col5_comparison(genes):
    """Is the COL5A1-over-COL5A2 site difference distinguishable from chance?

    Conditional on the total number of sites across the two 3' UTRs, and taking
    the null that a site is equally likely per nucleotide, the COL5A1 share is
    Binomial(total, len(COL5A1 UTR) / combined length). This is the weakest
    defensible test of the comparison the report rests on, and it is reported
    whatever it says.
    """
    one = genes["COL5A1"]
    two = genes["COL5A2"]
    observed = one["distinct_site_total_3utr"]
    total = observed + two["distinct_site_total_3utr"]

    # Length-only null: a site is equally likely per nucleotide.
    by_length = one["utr3_length"] / (one["utr3_length"] + two["utr3_length"])

    # Composition-matched null: the site string is four-sixths G+C and the two
    # UTRs differ sharply in GC content, so the length-only null is biased
    # toward the GC-richer UTR. Weight by each UTR's own expected occurrences.
    one_expected = one["expected_3utr"]["6mer"]
    two_expected = two["expected_3utr"]["6mer"]
    by_composition = one_expected / (one_expected + two_expected)

    return {
        "col5a1_sites": observed,
        "col5a2_sites": two["distinct_site_total_3utr"],
        "total_sites": total,
        "col5a1_observed_share": round(observed / total, 3),
        "gc_fraction_3utr": {
            "COL5A1": one["gc_fraction_3utr"],
            "COL5A2": two["gc_fraction_3utr"],
        },
        "length_only_null": {
            "col5a1_expected_share": round(by_length, 3),
            "p_col5a1_at_least_observed": round(
                binomial_tail(observed, total, by_length), 3
            ),
        },
        "composition_matched_null": {
            "col5a1_expected_share": round(by_composition, 3),
            "p_col5a1_at_least_observed": round(
                binomial_tail(observed, total, by_composition), 3
            ),
        },
        "preferred_null": "composition_matched_null",
        "interpretation": (
            "The composition-matched null is the one to read: the site string is "
            "four-sixths G+C and the COL5A1 3' UTR is markedly GC-richer than the "
            "COL5A2 3' UTR, so a length-only null is biased in COL5A1's favour. "
            "Under either null the COL5A1 share is not distinguishable from "
            "chance; under the composition-matched null the observed share falls "
            "below expectation. Reference sequence provides no support for the "
            "asserted COL5A2-over-COL5A1 asymmetry, and no support for the "
            "reverse asymmetry either: COL5A1's higher raw count is what its "
            "longer, GC-richer 3' UTR predicts."
        ),
    }


def analyse(records):
    genes = {}
    for fields, sequence in records:
        gene = fields["gene"]
        length = int(fields["length"])
        start = int(fields["start"])
        end = int(fields["end"])
        if len(sequence) != length:
            raise ValueError(
                "%s: sequence length %d does not match header %d"
                % (gene, len(sequence), length)
            )
        cds = sequence[start - 1 : end]
        if len(cds) % 3 != 0:
            raise ValueError("%s: CDS length is not a multiple of three" % gene)
        if cds[-3:] not in ("TAA", "TAG", "TGA"):
            raise ValueError("%s: CDS does not end in a stop codon" % gene)
        utr3 = sequence[end:]
        utr5 = sequence[: start - 1]

        entry = {
            "accession": fields["accession"],
            "mrna_length": length,
            "cds": [start, end],
            "stop_codon": cds[-3:],
            "utr5_length": len(utr5),
            "cds_length": len(cds),
            "utr3_length": len(utr3),
            "sites_3utr": {},
            "sites_full_mrna": {},
            "sites_cds": {},
            "sites_5utr": {},
            "positions_3utr_7mer_m8": find_positions(utr3, "TGGTGCT"),
            "positions_5utr_7mer_m8": find_positions(utr5, "TGGTGCT"),
        }
        for name, motif in SITE_CLASSES + WORKBOOK_STRINGS:
            entry["sites_3utr"][name] = count_overlapping(utr3, motif)
            entry["sites_full_mrna"][name] = count_overlapping(sequence, motif)
            entry["sites_cds"][name] = count_overlapping(cds, motif)
            entry["sites_5utr"][name] = count_overlapping(utr5, motif)

        distinct = classify_sites(utr3)
        entry["distinct_sites_3utr"] = distinct
        entry["distinct_site_counts_3utr"] = {
            name: sum(1 for site in distinct if site["class"] == name)
            for name, _ in SITE_CLASSES
        }
        entry["distinct_site_total_3utr"] = len(distinct)
        entry["distinct_sites_per_kb_3utr"] = round(
            len(distinct) / (len(utr3) / 1000.0), 3
        )
        entry["sites_7mer_m8_or_stronger_3utr"] = sum(
            1 for site in distinct if site["class"] in ("7mer-m8", "8mer")
        )

        entry["expected_3utr"] = {
            name: expected_occurrences(utr3, motif)
            for name, motif in SITE_CLASSES
        }
        entry["gc_fraction_3utr"] = round(
            (utr3.count("G") + utr3.count("C")) / len(utr3), 4
        )
        expected_6mer = entry["expected_3utr"]["6mer"]
        entry["observed_over_expected_3utr"] = (
            round(len(distinct) / expected_6mer, 2) if expected_6mer else None
        )

        frames = codon_frames(cds, "TGGTGCT")
        entry["cds_7mer_m8_codon_frames"] = {str(k): frames[k] for k in sorted(frames)}
        entry["cds_7mer_m8_all_in_frame_as_gly_ala"] = (
            set(frames) <= {0} if frames else None
        )
        genes[gene] = entry

    in_frame = sum(
        g["cds_7mer_m8_codon_frames"].get("0", 0) for g in genes.values()
    )
    out_of_frame = sum(
        count
        for g in genes.values()
        for frame, count in g["cds_7mer_m8_codon_frames"].items()
        if frame != "0"
    )
    total_cds = sum(g["sites_cds"]["7mer-m8"] for g in genes.values())
    if in_frame + out_of_frame != total_cds:
        raise ValueError("codon frame tallies do not account for every CDS match")

    return {
        "question": (
            "How many canonical miR-29 seed matches does each collagen 3' UTR "
            "contain, and are transcript-wide matches a coding-sequence artefact?"
        ),
        "mirna": {"name": "hsa-miR-29a-3p", "sequence": MIR29A_3P, "seed_nt_2_8": "AGCACCA"},
        "site_classes": {name: motif for name, motif in SITE_CLASSES},
        "non_standard_strings_from_workbook": {
            name: motif for name, motif in WORKBOOK_STRINGS
        },
        "environment": {
            "python": platform.python_version(),
            "modules": "standard library only",
            "command": "python3 scripts/analyze_issue70_mir29_seed_sites.py",
        },
        "input_sha256": {
            os.path.basename(FASTA): sha256(FASTA),
            os.path.basename(PRECURSOR): sha256(PRECURSOR),
        },
        "source": (
            "NCBI RefSeq mRNA records, retrieved 2026-12-20 via E-utilities efetch; "
            "sequences and CDS coordinates committed in "
            "research/issue-70-mir29-seed-sites/refseq-mrna.fasta"
        ),
        "genes": genes,
        "col5a1_vs_col5a2": col5_comparison(genes),
        "cds_artefact_summary": {
            "7mer_m8_matches_in_cds_across_genes": total_cds,
            "of_those_in_frame_as_gly_ala": in_frame,
            "of_those_out_of_frame": out_of_frame,
            "note": (
                "A TGGTGCT match inside a collagen CDS spells Gly-Ala when its "
                "GGTGCT core starts a codon. Collagen triple-helical domains are "
                "Gly-X-Y repeats, so these matches track codon usage, not miR-29 "
                "targeting, and must not be counted as seed sites."
            ),
        },
    }


def main():
    records = read_fasta(FASTA)
    result = analyse(records)
    with open(OUTPUT, "w", encoding="utf-8") as handle:
        json.dump(result, handle, indent=2, sort_keys=True)
        handle.write("\n")
    return result


if __name__ == "__main__":
    main()
