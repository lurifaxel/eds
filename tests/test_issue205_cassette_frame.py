"""Offline tests for the COL5A1 cassette-exon frame analysis (issue #205).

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
        frame.fetch_json = lambda path: TRANSCRIPT
        self.addCleanup(self._restore)

    def _restore(self):
        frame.fetch_json = self._json
        frame.fetch_sequence = self._seq

    def _run(self, overrides, upstream=(150, 200), downstream=(230, 400)):
        frame.fetch_sequence = FakeGenome(overrides)
        return frame.analyse("ENSTTEST", "9", upstream, downstream)

    def test_the_junction_convention_is_checked_not_assumed(self):
        result = self._run(canonical_overrides([(150, 200), (230, 400)]))
        self.assertTrue(result["splice_site_check"]["upstream"]["canonical"])
        self.assertTrue(result["splice_site_check"]["downstream"]["canonical"])
        self.assertEqual(result["splice_site_check"]["upstream"]["intron"], [151, 199])

    def test_a_non_canonical_junction_is_reported_rather_than_hidden(self):
        result = self._run({})  # every base is A, so neither GT nor AG is present
        self.assertFalse(result["splice_site_check"]["upstream"]["canonical"])
        self.assertEqual(result["splice_site_check"]["upstream"]["donor_dinucleotide"], "AA")

    def test_the_insertion_spans_the_exon_extension_and_the_cassette(self):
        result = self._run(canonical_overrides([(150, 200), (230, 400)]))
        names = [piece["name"] for piece in result["inserted_pieces"]]
        self.assertEqual(names, ["upstream_exon_extension", "cassette_exon"])
        # 109..150 is the extension (42 bases) and 200..230 the cassette (31 bases).
        self.assertEqual(result["inserted_pieces"][0]["length"], 42)
        self.assertEqual(result["inserted_pieces"][1]["length"], 31)
        self.assertEqual(result["inserted_length"], 73)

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
        overrides = canonical_overrides([(108, 200), (230, 401)])
        result = self._run(overrides, upstream=(108, 200), downstream=(230, 401))
        # The filler base A gives codons AAA (Lys) and GCA/AAG around the overrides, none
        # of which is a stop, so this path is productive.
        self.assertIsNone(result["first_stop_codon_in_insertion"])
        self.assertTrue(result["productive"])

    def test_the_coding_offset_before_the_insertion_is_a_codon_boundary(self):
        result = self._run(canonical_overrides([(108, 200), (230, 400)]), upstream=(108, 200))
        self.assertEqual(result["coding_bases_before_insertion"], 9)
        self.assertTrue(result["insertion_starts_at_codon_boundary"])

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
