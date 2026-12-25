#!/usr/bin/env python3
"""Decide whether a GTEx splice junction path through COL5A1 is productive or not.

GTEx sQTL phenotypes are LeafCutter intron-excision ratios, named
``chr:start:end:cluster:gene``. The coordinates follow regtools' convention, in which
``start`` is the **last base of the upstream exon** and ``end`` is the **first base of the
downstream exon**; the intron itself is ``start+1 .. end-1``. That convention is verified
here rather than assumed, by checking that the intron begins ``GT`` and ends ``AG``.

Given two consecutive junctions that flank an unannotated exon, the script reconstructs the
sequence that the alternative path inserts into the MANE transcript, checks that the
insertion starts at a codon boundary, translates it, and reports the first in-frame stop.
An insertion with an early stop makes the path unproductive: transcripts taking it are
premature-termination substrates rather than protein. Which allele favours that path is
read from the sign of the sQTL slope, not from this script.

The assembly is GRCh38 throughout, matching GTEx v10 and the MANE transcript. Plus-strand genes
only: exon offsets are summed in ascending coordinate order and sequence is not
reverse-complemented, so a minus-strand gene would give a wrong frame without an error.

Usage:
    python3 scripts/analyze_col5a1_cassette_exon_frame.py \\
        --transcript ENST00000371817 \\
        --upstream-junction 134830176:134832742 \\
        --downstream-junction 134832891:134834971 \\
        --json-out data/gtex-dose-anchor-qtl/cassette_frame.json
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.request

ENSEMBL = "https://rest.ensembl.org"

_BASES = "TCAG"
_AMINO = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
CODON_TABLE = {
    a + b + c: _AMINO[i]
    for i, (a, b, c) in enumerate(
        (a, b, c) for a in _BASES for b in _BASES for c in _BASES
    )
}


def fetch_json(path: str) -> dict:
    with urllib.request.urlopen(f"{ENSEMBL}{path}") as response:
        return json.load(response)


def fetch_sequence(chrom: str, start: int, end: int) -> str:
    url = f"{ENSEMBL}/sequence/region/human/{chrom}:{start}..{end}?content-type=text/plain"
    with urllib.request.urlopen(url) as response:
        return response.read().decode().strip().upper()


def translate(sequence: str) -> str:
    return "".join(
        CODON_TABLE.get(sequence[i : i + 3], "X")
        for i in range(0, len(sequence) - len(sequence) % 3, 3)
    )


def cds_offset_at_exon_end(exons: list[dict], cds_start: int, cds_end: int, position: int):
    """Coding bases up to and including ``position``, which must be an annotated exon end."""
    total = 0
    for exon in sorted(exons, key=lambda e: e["start"]):
        coding_start = max(exon["start"], cds_start)
        coding_end = min(exon["end"], cds_end)
        if coding_end >= coding_start:
            total += coding_end - coding_start + 1
        if exon["end"] == position:
            return total
    return None


def coding_bases_before(exons: list[dict], cds_start: int, cds_end: int, position: int) -> int:
    """Coding bases of the transcript lying strictly before ``position`` on the plus strand."""
    total = 0
    for exon in sorted(exons, key=lambda e: e["start"]):
        coding_start = max(exon["start"], cds_start)
        coding_end = min(exon["end"], cds_end, position - 1)
        if coding_end >= coding_start:
            total += coding_end - coding_start + 1
    return total


def sibling_transcripts(gene_id: str) -> list[str]:
    """Protein-coding transcripts of the gene, so a mutually exclusive exon is not missed."""
    record = fetch_json(f"/lookup/id/{gene_id}?expand=1;content-type=application/json")
    return [
        transcript["id"]
        for transcript in record.get("Transcript", [])
        if transcript.get("biotype") == "protein_coding"
    ]


def donor_anchor(transcript_ids: list[str], donor_position: int):
    """Find a transcript whose exon ends exactly at ``donor_position``.

    Returns ``(transcript_id, coding_bases_through_that_exon)`` for the first match, or
    ``(None, None)``. A match means the alternative path leaves the coding sequence at an
    annotated boundary, so nothing upstream of the cassette is inserted.
    """
    for transcript_id in transcript_ids:
        record = fetch_json(f"/lookup/id/{transcript_id}?expand=1;content-type=application/json")
        if donor_position not in {exon["end"] for exon in record["Exon"]}:
            continue
        offset = cds_offset_at_exon_end(
            record["Exon"],
            record["Translation"]["start"],
            record["Translation"]["end"],
            donor_position,
        )
        return transcript_id, offset
    return None, None


def check_splice_dinucleotides(chrom: str, upstream_exon_end: int, downstream_exon_start: int) -> dict:
    """Confirm the regtools coordinate convention by reading the intron's own boundaries."""
    donor = fetch_sequence(chrom, upstream_exon_end + 1, upstream_exon_end + 2)
    acceptor = fetch_sequence(chrom, downstream_exon_start - 2, downstream_exon_start - 1)
    return {
        "intron": [upstream_exon_end + 1, downstream_exon_start - 1],
        "donor_dinucleotide": donor,
        "acceptor_dinucleotide": acceptor,
        "canonical": donor == "GT" and acceptor == "AG",
    }


def parse_junction(text: str) -> tuple[int, int]:
    start, end = text.split(":")
    return int(start), int(end)


def analyse(
    transcript: str,
    chrom: str,
    upstream: tuple[int, int],
    downstream: tuple[int, int],
    gene_id: str | None = None,
) -> dict:
    record = fetch_json(f"/lookup/id/{transcript}?expand=1;content-type=application/json")
    exons = record["Exon"]
    cds_start = record["Translation"]["start"]
    cds_end = record["Translation"]["end"]

    up_exon_end, cassette_start = upstream
    cassette_end, down_exon_start = downstream

    anchors = {
        "upstream": check_splice_dinucleotides(chrom, up_exon_end, cassette_start),
        "downstream": check_splice_dinucleotides(chrom, cassette_end, down_exon_start),
    }

    annotated_exon_ends = {exon["end"] for exon in exons}
    annotated_exon_starts = {exon["start"] for exon in exons}
    rejoins_annotated_exon = down_exon_start in annotated_exon_starts

    # The donor must be placed on an annotated structure before anything can be translated.
    # Three cases, in order of how much they are actually known:
    #   1. it is the exon end of this transcript, or of another protein-coding transcript of
    #      the gene (a mutually exclusive exon pair looks like this);
    #   2. it lies *inside* an annotated exon, an alternative donor, so the coding offset runs
    #      through the partial exon and nothing upstream of the cassette is inserted;
    #   3. it lies in an intron of every annotated transcript, in which case the upstream exon
    #      boundary is unknown and the path is left unresolved. Treating the genomic stretch
    #      back to the previous exon end as inserted would assume the intron between them is
    #      retained, which produces no junction and so cannot be what junction data show.
    anchor_transcript: str | None = None
    anchor_kind = "none"
    coding_before: int | None = None
    if up_exon_end in annotated_exon_ends:
        anchor_transcript = transcript
        anchor_kind = "exon_end"
        coding_before = cds_offset_at_exon_end(exons, cds_start, cds_end, up_exon_end)
    elif gene_id:
        siblings = [t for t in sibling_transcripts(gene_id) if t != transcript]
        anchor_transcript, coding_before = donor_anchor(siblings, up_exon_end)
        if anchor_transcript is not None:
            anchor_kind = "exon_end_of_sibling"

    if anchor_transcript is None:
        containing = next(
            (
                exon
                for exon in exons
                if exon["start"] <= up_exon_end <= exon["end"]
            ),
            None,
        )
        if containing is not None:
            anchor_transcript = transcript
            anchor_kind = "inside_annotated_exon"
            # Coding bases through the exon, truncated at the donor.
            coding_before = coding_bases_before(
                exons, cds_start, cds_end, up_exon_end + 1
            )

    pieces: list[tuple[str, int, int]] = []
    pieces.append(("cassette_exon", cassette_start, cassette_end))

    inserted = ""
    piece_report = []
    for name, start, end in pieces:
        sequence = fetch_sequence(chrom, start, end)
        inserted += sequence
        piece_report.append({"name": name, "start": start, "end": end, "length": len(sequence)})

    in_frame_start = (
        anchor_transcript is not None
        and coding_before is not None
        and coding_before % 3 == 0
    )
    protein = translate(inserted) if in_frame_start else None
    stop_index = protein.find("*") if protein else -1

    # Whether the path preserves the downstream reading frame is decided by comparing the
    # coding offset the reconstructed path arrives at the downstream acceptor with the offset
    # the reference transcript has there. Insertion length alone is not enough: a path may
    # also *skip* or replace annotated coding exons between the donor and the acceptor, and
    # skipped bases shift the frame exactly as inserted ones do. Taking the difference covers
    # insertions, extensions, exon swaps and skips in one expression.
    annotated_offset_at_acceptor = coding_bases_before(
        exons, cds_start, cds_end, down_exon_start
    )
    reconstructed_offset_at_acceptor = (coding_before or 0) + len(inserted)
    skipped_coding_bases = (
        annotated_offset_at_acceptor - (coding_before or 0) if coding_before is not None else None
    )
    frame_shift = (
        reconstructed_offset_at_acceptor - annotated_offset_at_acceptor
    ) % 3

    # A shifted frame means the absence of a stop *inside* the insertion says nothing: the
    # first stop may be the codon that straddles the junction, or anything after it. Read on
    # into the downstream exon's coding sequence before calling any path productive.
    downstream_report: dict | None = None
    if in_frame_start and stop_index < 0:
        downstream_exon_end = next(
            (
                exon["end"]
                for exon in sorted(exons, key=lambda e: e["start"])
                if exon["start"] == down_exon_start
            ),
            None,
        )
        if downstream_exon_end is None:
            downstream_report = {
                "resolved": False,
                "reason": (
                    "the downstream junction does not land on an annotated exon of this "
                    "transcript, so the frame it returns to is unknown"
                ),
            }
        else:
            # Read only the *coding* part of the downstream exon. A terminal exon runs on
            # into the 3' UTR, and its native termination codon sits at the annotated CDS
            # end: translating past that point finds the transcript's normal stop and would
            # mislabel an otherwise intact path as unproductive.
            downstream_coding_end = min(downstream_exon_end, cds_end)
            reached_cds_end = downstream_coding_end == cds_end
            downstream = (
                fetch_sequence(chrom, down_exon_start, downstream_coding_end)
                if downstream_coding_end >= down_exon_start
                else ""
            )
            joined = translate(inserted + downstream)
            joined_stop = joined.find("*")
            # A stop as the final codon of a path that reaches the annotated CDS end is the
            # transcript's own termination codon, not a premature one — but only if the frame
            # is unshifted. In a shifted frame that codon is not the native stop, whatever it
            # reads as.
            normal_termination = (
                joined_stop >= 0
                and frame_shift == 0
                and reached_cds_end
                and joined_stop == len(joined) - 1
            )
            premature_stop = joined_stop >= 0 and not normal_termination
            # Only an unshifted frame is settled by a stop-free read. A shifted frame that
            # finds no stop is unresolved either way: if the annotated CDS end was reached, the
            # shift has destroyed the native termination codon and translation continues into
            # the 3' UTR, which is not read here; if it was not reached, the first stop lies in
            # an exon that was not read. Neither is a productive path, and neither is a
            # premature stop this script has seen.
            settled = premature_stop or frame_shift == 0
            downstream_report = {
                "resolved": settled,
                "frame_shift_at_the_downstream_acceptor": frame_shift,
                "annotated_coding_offset_at_acceptor": annotated_offset_at_acceptor,
                "reconstructed_coding_offset_at_acceptor": reconstructed_offset_at_acceptor,
                "annotated_coding_bases_skipped_by_the_path": skipped_coding_bases,
                "downstream_exon": [down_exon_start, downstream_exon_end],
                "downstream_coding_read": (
                    [down_exon_start, downstream_coding_end]
                    if downstream_coding_end >= down_exon_start
                    else None
                ),
                "reached_annotated_cds_end": reached_cds_end,
                "ends_at_the_annotated_termination_codon": normal_termination,
                "first_stop_codon_in_joined_sequence": (
                    joined_stop + 1 if joined_stop >= 0 else None
                ),
                "stop_found_downstream_of_the_insertion": premature_stop,
            }
            if not settled:
                downstream_report["reason"] = (
                    "the insertion shifts the frame and reads through the annotated "
                    "termination codon into the 3' UTR, which is not read here"
                    if reached_cds_end
                    else "the insertion shifts the frame and no stop appears before the end "
                    "of the downstream exon, so the first stop lies in an exon not read here"
                )
            if premature_stop:
                stop_index = joined_stop

    return {
        "transcript": transcript,
        "assembly": "GRCh38",
        "junction_convention": (
            "regtools: start is the last base of the upstream exon, end the first base "
            "of the downstream exon"
        ),
        "splice_site_check": anchors,
        "rejoins_annotated_exon": rejoins_annotated_exon,
        "donor_anchor_transcript": anchor_transcript,
        "donor_anchor_kind": anchor_kind,
        "donor_is_annotated_exon_end": anchor_kind in ("exon_end", "exon_end_of_sibling"),
        "donor_unresolved_reason": (
            None
            if anchor_transcript is not None
            else "the donor lies in an intron of every annotated transcript of the gene, so "
            "the upstream exon boundary, and with it the coding offset the path arrives "
            "with, is unknown"
        ),
        "coding_bases_before_insertion": coding_before,
        "insertion_starts_at_codon_boundary": in_frame_start,
        "inserted_pieces": piece_report,
        "inserted_length": len(inserted),
        "inserted_length_is_multiple_of_three": len(inserted) % 3 == 0,
        "translated_insertion": protein,
        "path_shifts_the_downstream_frame": bool(frame_shift),
        "annotated_coding_bases_skipped_by_the_path": skipped_coding_bases,
        "downstream_frame_check": downstream_report,
        "first_stop_codon_in_insertion": (
            (stop_index + 1)
            if stop_index >= 0 and stop_index < len(protein or "")
            else None
        ),
        "first_stop_codon_in_reconstructed_path": (stop_index + 1) if stop_index >= 0 else None,
        # ``productive`` is three-valued. None means not resolved: either the insertion does
        # not start on a codon boundary, or no stop was found but the downstream frame could
        # not be read. A path is only called productive once the reconstructed sequence,
        # junction-spanning codon included, has been translated without a stop.
        "productive": (
            None
            if not protein
            or (
                stop_index < 0
                and (downstream_report is None or not downstream_report.get("resolved"))
            )
            else stop_index < 0
        ),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--transcript", default="ENST00000371817")
    parser.add_argument(
        "--gene",
        default="ENSG00000130635",
        help="gene whose other protein-coding transcripts may supply the donor anchor; "
        "pass an empty string to anchor on --transcript alone",
    )
    parser.add_argument("--chrom", default="9")
    parser.add_argument("--upstream-junction", required=True, help="start:end, GRCh38")
    parser.add_argument("--downstream-junction", required=True, help="start:end, GRCh38")
    parser.add_argument("--json-out")
    args = parser.parse_args(argv)

    result = analyse(
        args.transcript,
        args.chrom,
        parse_junction(args.upstream_junction),
        parse_junction(args.downstream_junction),
        gene_id=args.gene or None,
    )
    text = json.dumps(result, indent=2)
    if args.json_out:
        with open(args.json_out, "w") as handle:
            handle.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
