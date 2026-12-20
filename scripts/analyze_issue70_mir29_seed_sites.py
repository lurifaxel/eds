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
(UAGCACCAUCUGAAAUCGGUUA), whose seed is nucleotides 2-8, AGCACCA:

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

import json
import os
import re

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FASTA = os.path.join(HERE, "research", "issue-70-mir29-seed-sites", "refseq-mrna.fasta")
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
    6mer match. This assigns each genomic position to its strongest class and
    suppresses weaker matches that are fully contained in a stronger one, which
    is the convention used by research/col5a1-mir29-transcript-map.md for
    issue #75. Returns a list of (start, class, site) with start 1-based.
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
    core = cds.find("GGTGCT")
    frames = {}
    offset = motif.find("GGTGCT")
    if offset < 0:
        raise ValueError("motif does not contain the GGTGCT core: " + motif)
    index = cds.find(motif)
    while index != -1:
        frame = (index + offset) % 3
        frames[frame] = frames.get(frame, 0) + 1
        index = cds.find(motif, index + 1)
    del core
    return frames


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
            "positions_3utr_7mer_m8": find_positions(utr3, "TGGTGCT"),
        }
        for name, motif in SITE_CLASSES + WORKBOOK_STRINGS:
            entry["sites_3utr"][name] = count_overlapping(utr3, motif)
            entry["sites_full_mrna"][name] = count_overlapping(sequence, motif)
            entry["sites_cds"][name] = count_overlapping(cds, motif)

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

        frames = codon_frames(cds, "TGGTGCT")
        entry["cds_7mer_m8_codon_frames"] = {str(k): frames[k] for k in sorted(frames)}
        entry["cds_7mer_m8_all_in_frame_as_gly_ala"] = (
            set(frames) <= {0} if frames else None
        )
        genes[gene] = entry

    in_frame = sum(
        g["sites_cds"]["7mer-m8"]
        for g in genes.values()
        if g["cds_7mer_m8_codon_frames"].get("0")
    )
    total_cds = sum(g["sites_cds"]["7mer-m8"] for g in genes.values())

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
        "source": (
            "NCBI RefSeq mRNA records, retrieved 2026-12-20 via E-utilities efetch; "
            "sequences and CDS coordinates committed in "
            "research/issue-70-mir29-seed-sites/refseq-mrna.fasta"
        ),
        "genes": genes,
        "cds_artefact_summary": {
            "7mer_m8_matches_in_cds_across_genes": total_cds,
            "of_those_in_frame_as_gly_ala": in_frame,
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
