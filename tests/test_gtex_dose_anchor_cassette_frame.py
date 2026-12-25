"""Offline tests for the COL5A1 cassette-exon frame analysis (the unfiled GTEx dose-anchor plan).

The Ensembl calls are replaced with a small synthetic transcript and a synthetic genome,
so no test reaches the network. The synthetic genome is built so that the junctions used
in the tests really do begin GT and end AG, because the script checks that.
"""

from __future__ import annotations

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import analyze_col5a1_cassette_exon_frame as frame  # noqa: E402

# A toy gene on the plus strand. Exon 1 is coding from 100; exon 2 resumes at 400.
TRANSCRIPT = {
    "Exon": [
        {"start": 100, "end": 108},   # 9 coding bases, so the next exon starts in frame
        {"start": 400, "end": 420},
    ],
    "Translation": {"start": 100, "end": 420},
}

# A sibling protein-coding transcript whose first exon ends at 150 instead of 108, the same
# length, as COL5A1's mutually exclusive exon-64 pair does. A donor at 150 is therefore an
# annotated exon end of the gene even though it is not one of TRANSCRIPT's.
SIBLING = {
    "Exon": [
        {"start": 142, "end": 150},
        {"start": 400, "end": 420},
    ],
    "Translation": {"start": 142, "end": 420},
}

# A third transcript whose first exon ends at 151, giving 10 coding bases: an anchor that is
# *not* on a codon boundary, so the insertion cannot be translated in a defined frame.
OFF_FRAME_SIBLING = {
    "Exon": [
        {"start": 142, "end": 151},
        {"start": 400, "end": 420},
    ],
    "Translation": {"start": 142, "end": 420},
}

# A transcript whose last exon runs on past the annotated CDS end into a 3' UTR, which is what
# a real terminal exon looks like. Its native termination codon sits at 418-420.
TERMINAL_UTR = {
    "Exon": [
        {"start": 100, "end": 108},
        {"start": 400, "end": 450},
    ],
    "Translation": {"start": 100, "end": 420},
}

# A transcript whose coding sequence continues past the downstream exon into a further exon,
# so reading one exon does not settle whether a shifted frame terminates early.
INTERNAL_EXON = {
    "Exon": [
        {"start": 100, "end": 108},
        {"start": 400, "end": 420},
        {"start": 600, "end": 650},
    ],
    "Translation": {"start": 100, "end": 650},
}

# A transcript with a small coding exon between the donor and the acceptor, so a path that
# jumps straight from the donor to the acceptor *skips* four coding bases. Insertion length
# alone would then give the wrong frame.
SKIPPED_EXON = {
    "Exon": [
        {"start": 100, "end": 108},
        {"start": 300, "end": 303},   # four coding bases the path omits
        {"start": 400, "end": 450},
    ],
    "Translation": {"start": 100, "end": 420},
}

# A transcript carrying an exon that *contains* position 158, so a donor there is an
# alternative donor inside an annotated exon rather than an intronic one. The exon's coding
# bases up to 158 continue the frame; the intron between 109 and 149 is spliced out normally
# and must not be inserted.
ALT_DONOR_EXON = {
    "Exon": [
        {"start": 100, "end": 108},
        {"start": 150, "end": 161},
        {"start": 400, "end": 420},
    ],
    "Translation": {"start": 100, "end": 420},
}

GENE = {
    "Transcript": [
        {"id": "ENSTTEST", "biotype": "protein_coding"},
        {"id": "ENSTSIB", "biotype": "protein_coding"},
        {"id": "ENSTOFF", "biotype": "protein_coding"},
        {"id": "ENSTRI", "biotype": "retained_intron"},
    ]
}


class FakeGenome:
    """Returns a fixed base for every position, with named overrides."""

    def __init__(self, overrides: dict[int, str], filler: str = "A"):
        self.overrides = overrides
        self.filler = filler

    def __call__(self, chrom: str, start: int, end: int) -> str:
        return "".join(self.overrides.get(p, self.filler) for p in range(start, end + 1))


def canonical_overrides(junctions: list[tuple[int, int]]) -> dict[int, str]:
    """GT at each intron's first two bases and AG at its last two."""
    overrides: dict[int, str] = {}
    for exon_end, next_exon_start in junctions:
        overrides[exon_end + 1] = "G"
        overrides[exon_end + 2] = "T"
        overrides[next_exon_start - 2] = "A"
        overrides[next_exon_start - 1] = "G"
    return overrides


class FrameTests(unittest.TestCase):
    def setUp(self):
        self._json = frame.fetch_json
        self._seq = frame.fetch_sequence
        self.requested: list[str] = []

        def fake_json(path: str):
            self.requested.append(path)
            if "ENSTSIB" in path:
                return SIBLING
            if "ENSTOFF" in path:
                return OFF_FRAME_SIBLING
            if "ENSTUTR" in path:
                return TERMINAL_UTR
            if "ENSTMID" in path:
                return INTERNAL_EXON
            if "ENSTSKIP" in path:
                return SKIPPED_EXON
            if "ENSTALT" in path:
                return ALT_DONOR_EXON
            if "ENSG" in path:
                return GENE
            return TRANSCRIPT

        frame.fetch_json = fake_json
        self.addCleanup(self._restore)

    def _restore(self):
        frame.fetch_json = self._json
        frame.fetch_sequence = self._seq

    def _run(self, overrides, upstream=(150, 200), downstream=(230, 400), gene_id=None,
             transcript="ENSTTEST"):
        frame.fetch_sequence = FakeGenome(overrides)
        return frame.analyse(transcript, "9", upstream, downstream, gene_id=gene_id)

    def test_the_reported_intron_is_offset_by_one_from_the_junction_numbers(self):
        result = self._run(canonical_overrides([(150, 200), (230, 400)]))
        self.assertEqual(result["splice_site_check"]["upstream"]["intron"], [151, 199])
        self.assertEqual(result["splice_site_check"]["downstream"]["intron"], [231, 399])

    def test_the_convention_is_discriminating_and_the_other_reading_fails_on_it(self):
        # Build a genome in which GT..AG sits where the *other* convention would put it,
        # that is at the junction numbers themselves rather than one base inside. The
        # script must then report its own convention as non-canonical, which is how the
        # check can tell the two readings apart on real sequence.
        overrides = {150: "G", 151: "T", 199: "A", 200: "G"}
        result = self._run(overrides)
        self.assertFalse(result["splice_site_check"]["upstream"]["canonical"])
        self.assertEqual(result["splice_site_check"]["upstream"]["donor_dinucleotide"], "TA")

    def test_a_canonical_genome_under_this_convention_passes_the_check(self):
        result = self._run(canonical_overrides([(150, 200), (230, 400)]))
        self.assertTrue(result["splice_site_check"]["upstream"]["canonical"])
        self.assertTrue(result["splice_site_check"]["downstream"]["canonical"])

    def test_a_non_canonical_junction_is_reported_rather_than_hidden(self):
        result = self._run({})  # every base is A, so neither GT nor AG is present
        self.assertFalse(result["splice_site_check"]["upstream"]["canonical"])
        self.assertEqual(result["splice_site_check"]["upstream"]["donor_dinucleotide"], "AA")

    def test_a_sibling_transcript_ending_at_the_donor_removes_the_false_extension(self):
        # This is the COL5A1 case: the donor is not a MANE exon end but is the exon end of
        # another protein-coding transcript, so nothing upstream of the cassette is inserted.
        result = self._run(canonical_overrides([(150, 200), (230, 400)]), gene_id="ENSG0TEST")
        self.assertEqual(result["donor_anchor_transcript"], "ENSTSIB")
        self.assertTrue(result["donor_is_annotated_exon_end"])
        self.assertEqual([p["name"] for p in result["inserted_pieces"]], ["cassette_exon"])
        self.assertEqual(result["inserted_length"], 31)
        self.assertEqual(result["coding_bases_before_insertion"], 9)

    def test_a_donor_in_an_intron_of_every_transcript_is_left_unresolved(self):
        # 160 is in an intron of TRANSCRIPT and of both siblings. Reaching back to the last
        # annotated exon end and calling the stretch between them inserted would assume the
        # intron is retained, and a retained intron produces no junction at all.
        result = self._run(
            canonical_overrides([(160, 200), (230, 400)]), upstream=(160, 200), gene_id="ENSG0TEST"
        )
        self.assertIsNone(result["donor_anchor_transcript"])
        self.assertEqual(result["donor_anchor_kind"], "none")
        self.assertFalse(result["donor_is_annotated_exon_end"])
        self.assertIn("intron", result["donor_unresolved_reason"])
        self.assertIsNone(result["productive"])

    def test_an_unresolved_donor_inserts_no_manufactured_exon_extension(self):
        result = self._run(
            canonical_overrides([(160, 200), (230, 400)]), upstream=(160, 200), gene_id="ENSG0TEST"
        )
        self.assertEqual([p["name"] for p in result["inserted_pieces"]], ["cassette_exon"])
        self.assertFalse(result["insertion_starts_at_codon_boundary"])
        self.assertIsNone(result["translated_insertion"])

    def test_a_donor_inside_an_annotated_exon_uses_the_partial_exon_offset(self):
        # Exons 100-108 and 150-161, donor at 158: nine coding bases in the first exon and
        # nine through the second (150..158), so eighteen, a codon boundary. The intron
        # between them is spliced, not inserted.
        result = self._run(
            canonical_overrides([(108, 150), (158, 200), (230, 400)]),
            upstream=(158, 200),
            transcript="ENSTALT",
        )
        self.assertEqual(result["donor_anchor_kind"], "inside_annotated_exon")
        self.assertEqual(result["coding_bases_before_insertion"], 18)
        self.assertEqual([p["name"] for p in result["inserted_pieces"]], ["cassette_exon"])
        self.assertTrue(result["insertion_starts_at_codon_boundary"])
        self.assertIsNone(result["donor_unresolved_reason"])

    def test_a_donor_inside_an_exon_does_not_translate_the_intervening_intron(self):
        # The reproduction Codex gave: a stop-free cassette whose path preserves the frame.
        # Reading the intron back to the previous exon end would translate intronic bases and
        # could call the path unproductive on a stop that the spliced transcript never sees.
        overrides = canonical_overrides([(108, 150), (158, 200), (230, 400)])
        overrides.update({110: "T", 111: "A", 112: "A"})  # an intronic stop, if read
        result = self._run(overrides, upstream=(158, 200), transcript="ENSTALT")
        self.assertIsNone(result["first_stop_codon_in_insertion"])
        self.assertNotIn("upstream_exon_extension", [p["name"] for p in result["inserted_pieces"]])

    def test_without_a_gene_id_no_sibling_lookup_is_attempted(self):
        self._run(canonical_overrides([(150, 200), (230, 400)]))
        self.assertFalse(any("ENSG" in path for path in self.requested))

    def test_only_the_cassette_is_ever_inserted(self):
        # Whatever the donor turns out to sit on, the only genomic stretch the path is known
        # to add is the cassette itself. 200..230 is 31 bases.
        result = self._run(canonical_overrides([(150, 200), (230, 400)]))
        self.assertEqual([p["name"] for p in result["inserted_pieces"]], ["cassette_exon"])
        self.assertEqual(result["inserted_length"], 31)

    def test_no_extension_is_reported_when_the_donor_is_an_annotated_exon_end(self):
        result = self._run(canonical_overrides([(108, 200), (230, 400)]), upstream=(108, 200))
        self.assertEqual([p["name"] for p in result["inserted_pieces"]], ["cassette_exon"])

    def test_an_insertion_with_an_early_stop_is_called_unproductive(self):
        overrides = canonical_overrides([(108, 200), (230, 400)])
        # Make the cassette begin TGA, an immediate stop, starting at position 200.
        overrides.update({200: "T", 201: "G", 202: "A"})
        result = self._run(overrides, upstream=(108, 200))
        self.assertEqual(result["first_stop_codon_in_insertion"], 1)
        self.assertFalse(result["productive"])

    def test_an_insertion_with_no_stop_and_a_clean_frame_is_called_productive(self):
        # The cassette 200..232 is 33 bases, a multiple of three, so the downstream frame is
        # unshifted. The filler base A gives AAA (Lys) codons, with no stop anywhere.
        overrides = canonical_overrides([(108, 200), (232, 400)])
        result = self._run(overrides, upstream=(108, 200), downstream=(232, 400))
        self.assertEqual(result["inserted_length"] % 3, 0)
        self.assertIsNone(result["first_stop_codon_in_insertion"])
        self.assertTrue(result["downstream_frame_check"]["resolved"])
        self.assertTrue(result["productive"])

    def test_a_stop_straddling_the_junction_is_found_and_the_path_is_not_productive(self):
        # Codex finding: a 31-base cassette with no internal stop shifts the downstream frame
        # by one, and the codon straddling the junction can be a stop. Translating the
        # insertion alone would call this productive. Cassette 200..230 ends ...A A T and the
        # downstream exon opens A A, giving T-A-A across the boundary.
        overrides = canonical_overrides([(108, 200), (230, 400)])
        overrides[230] = "T"
        result = self._run(overrides, upstream=(108, 200), downstream=(230, 400))
        self.assertEqual(result["inserted_length"] % 3, 1)
        self.assertTrue(result["path_shifts_the_downstream_frame"])
        self.assertIsNone(result["first_stop_codon_in_insertion"])
        self.assertTrue(result["downstream_frame_check"]["stop_found_downstream_of_the_insertion"])
        # 30 A bases give ten AAA codons; codon 11 is T plus the downstream exon's opening AA.
        self.assertEqual(result["first_stop_codon_in_reconstructed_path"], 11)
        self.assertFalse(result["productive"])

    def test_the_transcripts_own_termination_codon_is_not_read_as_a_premature_stop(self):
        # Codex finding: a stop-free, frame-preserving cassette rejoining a terminal exon must
        # not be called unproductive just because that exon carries the native stop. Cassette
        # 200..232 is 33 bases; downstream coding 400..420 is 21; the native TAA is at 418-420,
        # the final codon, and the UTR at 421-450 is not translated at all.
        overrides = canonical_overrides([(108, 200), (232, 400)])
        overrides.update({418: "T", 419: "A", 420: "A"})
        result = self._run(
            overrides, upstream=(108, 200), downstream=(232, 400), transcript="ENSTUTR"
        )
        check = result["downstream_frame_check"]
        self.assertTrue(check["resolved"])
        self.assertTrue(check["reached_annotated_cds_end"])
        self.assertTrue(check["ends_at_the_annotated_termination_codon"])
        self.assertFalse(check["stop_found_downstream_of_the_insertion"])
        self.assertEqual(check["downstream_coding_read"], [400, 420])
        self.assertIsNone(result["first_stop_codon_in_reconstructed_path"])
        self.assertTrue(result["productive"])

    def test_a_stop_before_the_annotated_end_is_still_premature_in_a_terminal_exon(self):
        overrides = canonical_overrides([(108, 200), (232, 400)])
        overrides.update({403: "T", 404: "A", 405: "A", 418: "T", 419: "A", 420: "A"})
        result = self._run(
            overrides, upstream=(108, 200), downstream=(232, 400), transcript="ENSTUTR"
        )
        check = result["downstream_frame_check"]
        self.assertTrue(check["stop_found_downstream_of_the_insertion"])
        self.assertFalse(check["ends_at_the_annotated_termination_codon"])
        self.assertFalse(result["productive"])

    def test_coding_bases_the_path_skips_shift_the_frame_as_inserted_ones_do(self):
        # Codex finding: a stop-free 33-base cassette looks frame-neutral on length alone, but
        # the path jumps over an annotated four-base coding exon, so the remaining coding
        # sequence is shifted by one and the native stop is destroyed. Must not be productive.
        overrides = canonical_overrides([(108, 200), (232, 400)])
        overrides.update({418: "T", 419: "A", 420: "A"})
        result = self._run(
            overrides, upstream=(108, 200), downstream=(232, 400), transcript="ENSTSKIP"
        )
        self.assertEqual(result["inserted_length"] % 3, 0)
        self.assertEqual(result["annotated_coding_bases_skipped_by_the_path"], 4)
        self.assertTrue(result["path_shifts_the_downstream_frame"])
        check = result["downstream_frame_check"]
        self.assertEqual(check["frame_shift_at_the_downstream_acceptor"], 2)
        self.assertEqual(check["annotated_coding_offset_at_acceptor"], 13)
        self.assertEqual(check["reconstructed_coding_offset_at_acceptor"], 42)
        # Read in the shifted frame the native TAA lands as a stop at codon 18. It is not the
        # transcript's own termination codon, because the frame differs, so it counts as
        # premature and the path is not productive.
        self.assertTrue(check["stop_found_downstream_of_the_insertion"])
        self.assertFalse(check["ends_at_the_annotated_termination_codon"])
        self.assertFalse(result["productive"])

    def test_a_skip_induced_shift_with_no_stop_at_all_is_unresolved(self):
        # Same skipped exon, but nothing downstream reads as a stop in the shifted frame, so
        # the real termination is somewhere this script did not read.
        result = self._run(
            canonical_overrides([(108, 200), (232, 400)]),
            upstream=(108, 200),
            downstream=(232, 400),
            transcript="ENSTSKIP",
        )
        check = result["downstream_frame_check"]
        self.assertEqual(check["frame_shift_at_the_downstream_acceptor"], 2)
        self.assertFalse(check["stop_found_downstream_of_the_insertion"])
        self.assertFalse(check["resolved"])
        self.assertIsNone(result["productive"])

    def test_a_path_that_skips_nothing_reports_no_skipped_bases(self):
        result = self._run(
            canonical_overrides([(108, 200), (232, 400)]), upstream=(108, 200), downstream=(232, 400)
        )
        self.assertEqual(result["annotated_coding_bases_skipped_by_the_path"], 0)
        self.assertFalse(result["path_shifts_the_downstream_frame"])

    def test_a_shifted_frame_that_destroys_the_native_stop_is_unresolved_not_productive(self):
        # Codex finding: reaching the annotated CDS end does not settle a shifted frame. A
        # 31-base cassette shifts by one, so the native TAA at 418-420 is no longer read as a
        # codon and translation runs on into the 3' UTR, which this script does not read.
        overrides = canonical_overrides([(108, 200), (230, 400)])
        overrides.update({418: "T", 419: "A", 420: "A"})
        result = self._run(
            overrides, upstream=(108, 200), downstream=(230, 400), transcript="ENSTUTR"
        )
        check = result["downstream_frame_check"]
        self.assertEqual(check["frame_shift_at_the_downstream_acceptor"], 1)
        self.assertTrue(check["reached_annotated_cds_end"])
        self.assertFalse(check["ends_at_the_annotated_termination_codon"])
        self.assertFalse(check["resolved"])
        self.assertIn("3' UTR", check["reason"])
        self.assertIsNone(result["productive"])

    def test_a_shifted_frame_with_no_stop_in_the_exon_read_is_unresolved(self):
        # 31 bases shift the frame, and with no stop before this internal exon ends the first
        # stop lies in an exon this script did not read. That must be null, not productive.
        overrides = canonical_overrides([(108, 200), (230, 400)])
        result = self._run(
            overrides, upstream=(108, 200), downstream=(230, 400), transcript="ENSTMID"
        )
        check = result["downstream_frame_check"]
        self.assertFalse(check["reached_annotated_cds_end"])
        self.assertEqual(check["frame_shift_at_the_downstream_acceptor"], 1)
        self.assertFalse(check["stop_found_downstream_of_the_insertion"])
        self.assertFalse(check["resolved"])
        self.assertIn("not read here", check["reason"])
        self.assertIsNone(result["productive"])

    def test_productivity_is_unresolved_when_the_downstream_frame_cannot_be_read(self):
        # The downstream junction lands on no annotated exon, so the frame it returns to is
        # unknown. This must be null, not False and not True.
        result = self._run(
            canonical_overrides([(108, 200), (230, 405)]), upstream=(108, 200), downstream=(230, 405)
        )
        self.assertIsNone(result["first_stop_codon_in_insertion"])
        self.assertFalse(result["downstream_frame_check"]["resolved"])
        self.assertIsNone(result["productive"])

    def test_productivity_is_unresolved_when_the_insertion_is_off_the_codon_boundary(self):
        result = self._run(
            canonical_overrides([(151, 200), (230, 400)]), upstream=(151, 200), gene_id="ENSG0TEST"
        )
        self.assertFalse(result["insertion_starts_at_codon_boundary"])
        self.assertIsNone(result["productive"])

    def test_the_coding_offset_before_the_insertion_is_a_codon_boundary(self):
        result = self._run(canonical_overrides([(108, 200), (230, 400)]), upstream=(108, 200))
        self.assertEqual(result["coding_bases_before_insertion"], 9)
        self.assertTrue(result["insertion_starts_at_codon_boundary"])

    def test_an_insertion_off_the_codon_boundary_is_not_translated_or_called_productive(self):
        # Donor at 151 leaves 10 coding bases, so the insertion starts mid-codon and no
        # reading frame can be asserted. This must not collapse silently into "unproductive".
        result = self._run(
            canonical_overrides([(151, 200), (230, 400)]), upstream=(151, 200), gene_id="ENSG0TEST"
        )
        self.assertEqual(result["donor_anchor_transcript"], "ENSTOFF")
        self.assertEqual(result["coding_bases_before_insertion"], 10)
        self.assertFalse(result["insertion_starts_at_codon_boundary"])
        self.assertIsNone(result["translated_insertion"])
        self.assertIsNone(result["first_stop_codon_in_insertion"])
        self.assertIsNone(result["productive"])

    def test_a_downstream_junction_off_an_annotated_exon_is_flagged(self):
        result = self._run(canonical_overrides([(108, 200), (230, 405)]), upstream=(108, 200), downstream=(230, 405))
        self.assertFalse(result["rejoins_annotated_exon"])


class TranslationTests(unittest.TestCase):
    def test_the_codon_table_covers_all_64_codons_with_three_stops(self):
        self.assertEqual(len(frame.CODON_TABLE), 64)
        self.assertEqual(sum(1 for aa in frame.CODON_TABLE.values() if aa == "*"), 3)

    def test_known_codons_translate_correctly(self):
        self.assertEqual(frame.CODON_TABLE["ATG"], "M")
        self.assertEqual(frame.CODON_TABLE["TGA"], "*")
        self.assertEqual(frame.CODON_TABLE["TAA"], "*")
        self.assertEqual(frame.CODON_TABLE["TAG"], "*")
        self.assertEqual(frame.CODON_TABLE["GGT"], "G")

    def test_a_trailing_partial_codon_is_dropped_rather_than_guessed(self):
        self.assertEqual(frame.translate("ATGGGTA"), "MG")

    def test_an_unexpected_character_becomes_x_rather_than_raising(self):
        self.assertEqual(frame.translate("ATGNNN"), "MX")


class JunctionParsingTests(unittest.TestCase):
    def test_a_junction_is_parsed_as_two_integers(self):
        self.assertEqual(frame.parse_junction("134830176:134832742"), (134830176, 134832742))

    def test_a_malformed_junction_is_refused(self):
        with self.assertRaises(ValueError):
            frame.parse_junction("134830176")


if __name__ == "__main__":
    unittest.main()
