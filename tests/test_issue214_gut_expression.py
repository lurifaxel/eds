"""Offline tests for the gut collagen V expression comparison (issue #214).

unittest, so `python3 -m unittest discover -s tests` runs them.
"""
import gzip
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import analyze_gut_collagen_v_expression as g  # noqa: E402

ALL_TISSUES = (list(g.SKIN_REFERENCE) + list(g.PRIMARY) + list(g.SECONDARY) + [g.FIBROBLAST])


class BandTests(unittest.TestCase):
    def test_bands_are_exhaustive_with_no_gap(self):
        for ratio in (0.0, 0.05, 0.10, 0.1000001, 0.18, 0.2499999, 0.25, 0.9, 5.0):
            self.assertIn(g.classify(ratio), ("supports", "does_not_support", "inconclusive"))

    def test_reading_at_the_boundaries(self):
        cases = [(0.25, "supports"), (0.6, "supports"), (0.10, "does_not_support"),
                 (0.0, "does_not_support"), (0.11, "inconclusive"), (0.24, "inconclusive"),
                 (0.17, "inconclusive")]
        for ratio, reading in cases:
            with self.subTest(ratio=ratio):
                self.assertEqual(g.classify(ratio), reading)

    def test_the_middle_is_inconclusive_not_resolved(self):
        """The lesson of #205: a gap between bands must be named, not leaned on."""
        self.assertEqual(g.classify(0.15), "inconclusive")


class DesignTests(unittest.TestCase):
    def test_skin_reference_is_the_mean_of_both_skin_tissues(self):
        values = {"Skin_Sun_Exposed_Lower_leg": 100.0, "Skin_Not_Sun_Exposed_Suprapubic": 60.0}
        self.assertEqual(g.skin_reference(values), 80.0)

    def test_primary_and_secondary_sets_do_not_overlap(self):
        self.assertFalse(set(g.PRIMARY) & set(g.SECONDARY))

    def test_omentum_is_secondary_only(self):
        self.assertIn("Adipose_Visceral_Omentum", g.SECONDARY)
        self.assertNotIn("Adipose_Visceral_Omentum", g.PRIMARY)

    def test_the_junction_is_secondary_because_it_is_muscularis_propria(self):
        self.assertIn("Esophagus_Gastroesophageal_Junction", g.SECONDARY)
        self.assertNotIn("Esophagus_Gastroesophageal_Junction", g.PRIMARY)


class ReaderTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.tmp = Path(self._tmp.name)

    def write(self, rows, tissues=None, header_prefix=("Name", "Description"), ragged=False):
        tissues = ALL_TISSUES if tissues is None else tissues
        path = self.tmp / "med.gct.gz"
        with gzip.open(path, "wt") as handle:
            handle.write("#1.2\n1\t2\n")
            handle.write("\t".join(list(header_prefix) + list(tissues)) + "\n")
            for gene, values in rows.items():
                if ragged:
                    values = values[:-1]
                handle.write(f"{gene}.9\tX\t" + "\t".join(str(v) for v in values) + "\n")
        return path

    def rows(self, col5a1, col5a2=None, col1a1=None, col3a1=None):
        n = len(ALL_TISSUES)
        def fill(**by_tissue):
            return [by_tissue.get(t, 1) for t in ALL_TISSUES]
        return {g.GENES["COL5A1"]: fill(**col5a1),
                g.GENES["COL5A2"]: fill(**(col5a2 or {})),
                g.GENES["COL1A1"]: fill(**(col1a1 or {})),
                g.GENES["COL3A1"]: fill(**(col3a1 or {}))}

    def test_reads_and_analyses_a_synthetic_table(self):
        rows = self.rows(
            {"Skin_Sun_Exposed_Lower_leg": 100, "Skin_Not_Sun_Exposed_Suprapubic": 100, "Stomach": 30},
            {"Skin_Sun_Exposed_Lower_leg": 200, "Skin_Not_Sun_Exposed_Suprapubic": 200, "Stomach": 10},
            {"Skin_Sun_Exposed_Lower_leg": 1000, "Skin_Not_Sun_Exposed_Suprapubic": 1000, "Stomach": 500})
        table = g.read_median_tpm(self.write(rows), expected_sha256=None)
        out = g.analyse(table, ("Stomach",))
        self.assertAlmostEqual(out["COL5A1"]["tissues"]["Stomach"]["ratio_to_skin"], 0.30)
        self.assertEqual(out["COL5A1"]["tissues"]["Stomach"]["reading"], "supports")
        self.assertEqual(out["COL5A2"]["tissues"]["Stomach"]["reading"], "does_not_support")
        self.assertAlmostEqual(out["COL5A1"]["tissues"]["Stomach"]["col5a1_to_col1a1"], 0.06)

    def test_each_gene_is_read_against_its_own_skin_level(self):
        rows = self.rows(
            {"Skin_Sun_Exposed_Lower_leg": 10, "Skin_Not_Sun_Exposed_Suprapubic": 10, "Stomach": 5},
            {"Skin_Sun_Exposed_Lower_leg": 1000, "Skin_Not_Sun_Exposed_Suprapubic": 1000, "Stomach": 5})
        out = g.analyse(g.read_median_tpm(self.write(rows), expected_sha256=None), ("Stomach",))
        self.assertEqual(out["COL5A1"]["tissues"]["Stomach"]["reading"], "supports")
        self.assertEqual(out["COL5A2"]["tissues"]["Stomach"]["reading"], "does_not_support")

    def test_a_wrong_checksum_is_refused_before_anything_is_read(self):
        path = self.write(self.rows({}))
        with self.assertRaises(ValueError) as caught:
            g.read_median_tpm(path, expected_sha256="0" * 64)
        self.assertIn("checksum mismatch", str(caught.exception))

    def test_the_default_checksum_is_enforced(self):
        """A synthetic file cannot slip through the default, frozen-checksum path."""
        with self.assertRaises(ValueError):
            g.read_median_tpm(self.write(self.rows({})))

    def test_a_row_of_the_wrong_width_is_refused(self):
        with self.assertRaises(ValueError) as caught:
            g.read_median_tpm(self.write(self.rows({}), ragged=True), expected_sha256=None)
        self.assertIn("fields", str(caught.exception))

    def test_a_missing_tissue_column_is_refused(self):
        tissues = [t for t in ALL_TISSUES if t != "Stomach"]
        rows = {gene: [1] * len(tissues) for gene in g.GENES.values()}
        with self.assertRaises(ValueError) as caught:
            g.read_median_tpm(self.write(rows, tissues=tissues), expected_sha256=None)
        self.assertIn("Stomach", str(caught.exception))

    def test_duplicate_tissue_headers_are_refused(self):
        """A repeated tissue name would let one column silently overwrite another."""
        tissues = list(ALL_TISSUES) + ["Stomach"]
        rows = {gene: [1] * len(tissues) for gene in g.GENES.values()}
        with self.assertRaises(ValueError) as caught:
            g.read_median_tpm(self.write(rows, tissues=tissues), expected_sha256=None)
        self.assertIn("duplicate", str(caught.exception))

    def test_unexpected_leading_columns_are_refused(self):
        with self.assertRaises(ValueError):
            g.read_median_tpm(self.write(self.rows({}), header_prefix=("Gene", "Desc")),
                              expected_sha256=None)

    def test_a_missing_gene_fails_loudly(self):
        rows = {g.GENES["COL5A1"]: [1] * len(ALL_TISSUES)}
        with self.assertRaises(ValueError):
            g.read_median_tpm(self.write(rows), expected_sha256=None)

    def test_a_zero_skin_reference_does_not_divide_by_zero(self):
        rows = {k: [0] * len(ALL_TISSUES) for k in g.GENES.values()}
        out = g.analyse(g.read_median_tpm(self.write(rows), expected_sha256=None), ("Stomach",))
        self.assertIsNone(out["COL5A1"]["tissues"]["Stomach"]["ratio_to_skin"])


if __name__ == "__main__":
    unittest.main()
