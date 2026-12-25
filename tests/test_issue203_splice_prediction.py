"""Offline checks with synthetic inputs only. The SpliceAI models are not loaded here."""

import tempfile
import unittest.mock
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

    def test_position_mapping_and_change_selection(self):
        """The scored positions must start half a context in from the window start.

        This is the line that fixes every genomic coordinate the report quotes, so it is
        exercised directly with a stub in place of the models.
        """
        import numpy as np

        path = self.root / "x.fa"
        window_start, length = 134748978, splice.CONTEXT + 401
        seq = ["A"] * length
        seq[134754178 - window_start] = "C"
        path.write_text(">w\n" + "".join(seq) + "\n")

        calls = []

        def fake_predict(models, sequence):
            calls.append(sequence)
            acceptor = np.zeros(401)
            donor = np.zeros(401)
            if len(calls) == 2:  # the variant sequence
                acceptor[134754038 - (window_start + splice.CONTEXT // 2)] = 0.43
                donor[134754176 - (window_start + splice.CONTEXT // 2)] = 0.87
                donor[0] = 0.005  # below the reporting threshold
            return acceptor, donor

        out = self.root / "out.json"
        with unittest.mock.patch.object(splice, "load_models", return_value=[]), \
             unittest.mock.patch.object(splice, "predict", fake_predict):
            splice.main(
                [
                    "--fasta", str(path),
                    "--window-start", str(window_start),
                    "--variant-position", "134754178",
                    "--ref", "C", "--alt", "T",
                    "--positions", "134754038", "134754176",
                    "--json-out", str(out),
                ]
            )

        import json

        payload = json.loads(out.read_text())
        acceptor_change = payload["top_acceptor_changes"][0]
        donor_change = payload["top_donor_changes"][0]
        self.assertEqual(acceptor_change["genomic_position"], 134754038)
        self.assertEqual(acceptor_change["distance_from_variant"], -140)
        self.assertEqual(donor_change["genomic_position"], 134754176)
        # Changes at or below 0.01 are filtered out, so the stubbed 0.005 is absent.
        self.assertEqual(len(payload["top_donor_changes"]), 1)
        # SpliceAI reports an acceptor at an exon's first base and a donor at its last,
        # so these two positions bound an internal exon of 139 bases.
        self.assertEqual(
            donor_change["genomic_position"] - acceptor_change["genomic_position"] + 1,
            139,
        )
        self.assertAlmostEqual(
            payload["absolute_scores_at_named_positions"]["134754176"]["alt_donor"], 0.87
        )


if __name__ == "__main__":
    unittest.main()
