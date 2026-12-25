"""Offline checks with synthetic inputs only. The SpliceAI models are not loaded here."""

import tempfile
import unittest
from pathlib import Path

from scripts import predict_col5a1_intronic_splicing as splice


class SequenceHandlingTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def test_fasta_is_concatenated_and_upper_cased(self):
        path = self.root / "x.fa"
        path.write_text(">chr9:1-8\nacgt\nACGT\n")
        self.assertEqual(splice.read_fasta(str(path)), "ACGTACGT")

    def test_one_hot_encoding_shape_and_values(self):
        encoded = splice.one_hot("ACGTN")
        self.assertEqual(encoded.shape, (1, 5, 4))
        self.assertEqual(list(encoded[0, 0]), [1, 0, 0, 0])
        self.assertEqual(list(encoded[0, 3]), [0, 0, 0, 1])
        self.assertEqual(list(encoded[0, 4]), [0, 0, 0, 0])

    def test_reference_base_mismatch_is_refused(self):
        path = self.root / "x.fa"
        path.write_text(">w\n" + "A" * 10401 + "\n")
        with self.assertRaises(SystemExit):
            splice.main(
                [
                    "--fasta",
                    str(path),
                    "--window-start",
                    "1000",
                    "--variant-position",
                    "1100",
                    "--ref",
                    "C",
                    "--alt",
                    "T",
                ]
            )

    def test_short_window_is_refused(self):
        path = self.root / "x.fa"
        path.write_text(">w\n" + "C" * 500 + "\n")
        with self.assertRaises(SystemExit):
            splice.main(
                [
                    "--fasta",
                    str(path),
                    "--window-start",
                    "1000",
                    "--variant-position",
                    "1100",
                    "--ref",
                    "C",
                    "--alt",
                    "T",
                ]
            )

    def test_pseudoexon_length_arithmetic(self):
        # SpliceAI reports an acceptor at the first base of an exon and a donor at its
        # last base, so an inclusive span of 139 bases runs from 134754038 to 134754176.
        acceptor, donor = 134754038, 134754176
        self.assertEqual(donor - acceptor + 1, 139)


if __name__ == "__main__":
    unittest.main()
