"""Offline tests for the COL5A1 reference latent-splice-site scan (issue #205).

No test reaches the network or loads a model: the scan's arithmetic — masking exons, taking
percentiles, and pairing an acceptor with the best donor at pseudoexon spacing — is tested on
small arrays whose answers can be read by eye.
"""

from __future__ import annotations

import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import scan_col5a1_pseudoexon_sites as scan  # noqa: E402


class ExonMaskTests(unittest.TestCase):
    def test_positions_inside_an_exon_are_not_intronic(self):
        mask = scan.intronic_mask(100, 10, [(103, 105)])
        self.assertEqual(list(mask), [True] * 3 + [False] * 3 + [True] * 4)

    def test_an_exon_overlapping_the_start_is_clipped_not_wrapped(self):
        mask = scan.intronic_mask(100, 5, [(90, 101)])
        self.assertEqual(list(mask), [False, False, True, True, True])

    def test_an_exon_overlapping_the_end_is_clipped(self):
        mask = scan.intronic_mask(100, 5, [(103, 400)])
        self.assertEqual(list(mask), [True, True, True, False, False])

    def test_an_exon_entirely_outside_the_window_changes_nothing(self):
        mask = scan.intronic_mask(100, 5, [(900, 950)])
        self.assertTrue(mask.all())

    def test_a_single_base_exon_masks_one_position(self):
        mask = scan.intronic_mask(100, 4, [(102, 102)])
        self.assertEqual(list(mask), [True, True, False, True])

    def test_every_exon_in_the_list_is_applied(self):
        mask = scan.intronic_mask(100, 10, [(101, 101), (108, 109)])
        self.assertEqual(list(mask), [True, False] + [True] * 6 + [False, False])


class PercentileTests(unittest.TestCase):
    def test_the_percentile_counts_the_population_strictly_below(self):
        population = np.array([0.0, 1.0, 2.0, 3.0])
        self.assertEqual(scan.percentile_of(2.0, population), 50.0)

    def test_a_value_below_everything_is_the_zeroth_percentile(self):
        self.assertEqual(scan.percentile_of(-1.0, np.array([0.0, 1.0])), 0.0)

    def test_a_value_above_everything_is_the_hundredth(self):
        self.assertEqual(scan.percentile_of(9.0, np.array([0.0, 1.0])), 100.0)

    def test_ties_do_not_count_as_below(self):
        # A near-zero score in a sea of identical zeros must not be reported as extreme.
        population = np.zeros(1000)
        self.assertEqual(scan.percentile_of(0.0, population), 0.0)


class PairingTests(unittest.TestCase):
    """An acceptor is paired with the best donor at pseudoexon spacing downstream of it."""

    def setUp(self):
        self.n = 40
        self.acceptors = np.zeros(self.n, dtype="float32")
        self.donors = np.zeros(self.n, dtype="float32")
        self.intronic = np.ones(self.n, dtype=bool)

    def _pair(self, lo=9, hi=19):
        return scan.best_downstream_donor(
            self.acceptors, self.donors, self.intronic, lo, hi
        )

    def test_a_donor_in_range_is_paired_and_located(self):
        self.acceptors[5] = 0.4
        self.donors[20] = 0.5  # 16 bases downstream, inside the 10-to-20 window
        products, best, where = self._pair()
        self.assertAlmostEqual(float(products[5]), 0.2, places=5)
        self.assertEqual(int(where[5]), 20)
        self.assertAlmostEqual(float(best[5]), 0.5, places=5)

    def test_a_donor_too_close_is_not_paired(self):
        self.acceptors[5] = 0.4
        self.donors[10] = 0.9  # only 5 bases downstream
        products, _, _ = self._pair()
        self.assertEqual(float(products[5]), 0.0)

    def test_a_donor_too_far_is_not_paired(self):
        self.acceptors[5] = 0.4
        self.donors[35] = 0.9  # 30 bases downstream
        products, _, _ = self._pair()
        self.assertEqual(float(products[5]), 0.0)

    def test_an_upstream_donor_is_not_paired(self):
        self.acceptors[25] = 0.4
        self.donors[10] = 0.9
        products, _, _ = self._pair()
        self.assertEqual(float(products[25]), 0.0)

    def test_the_strongest_donor_in_range_wins(self):
        self.acceptors[5] = 1.0
        self.donors[16] = 0.3
        self.donors[22] = 0.8
        self.donors[24] = 0.1
        products, best, where = self._pair()
        self.assertAlmostEqual(float(best[5]), 0.8, places=5)
        self.assertEqual(int(where[5]), 22)

    def test_an_exonic_donor_is_excluded_from_pairing(self):
        self.acceptors[5] = 1.0
        self.donors[20] = 0.9
        self.intronic[20] = False
        products, best, _ = self._pair()
        self.assertEqual(float(best[5]), 0.0)
        self.assertEqual(float(products[5]), 0.0)

    def test_an_exonic_acceptor_is_excluded_from_pairing(self):
        self.acceptors[5] = 1.0
        self.donors[20] = 0.9
        self.intronic[5] = False
        products, best, _ = self._pair()
        self.assertAlmostEqual(float(best[5]), 0.9, places=5)  # the donor is still intronic
        self.assertEqual(float(products[5]), 0.0)  # but the pair is not offered

    def test_pairing_never_reads_past_the_end_of_the_array(self):
        self.acceptors[-1] = 1.0
        self.donors[:] = 0.5
        products, best, where = self._pair()
        self.assertEqual(float(best[-1]), 0.0)
        self.assertEqual(int(where[-1]), -1)

    def test_the_known_pseudoexon_spacing_is_inside_the_default_window(self):
        length = (
            scan.KNOWN_PSEUDOEXON["donor_position"]
            - scan.KNOWN_PSEUDOEXON["acceptor_position"]
            + 1
        )
        self.assertEqual(length, 139)
        self.assertGreaterEqual(length, scan.MIN_PSEUDOEXON_LENGTH)
        self.assertLessEqual(length, scan.MAX_PSEUDOEXON_LENGTH)

    def test_the_default_offsets_admit_both_ends_of_the_length_window(self):
        # The script passes lo = min - 1 and hi = max - 1 because a pseudoexon of length L
        # puts its donor L - 1 bases after its acceptor.
        n = scan.MAX_PSEUDOEXON_LENGTH + 10
        acceptors = np.zeros(n, dtype="float32")
        donors = np.zeros(n, dtype="float32")
        intronic = np.ones(n, dtype=bool)
        acceptors[0] = 1.0
        donors[scan.MIN_PSEUDOEXON_LENGTH - 1] = 0.7
        donors[scan.MAX_PSEUDOEXON_LENGTH - 1] = 0.6
        products, best, where = scan.best_downstream_donor(
            acceptors, donors, intronic,
            scan.MIN_PSEUDOEXON_LENGTH - 1, scan.MAX_PSEUDOEXON_LENGTH - 1,
        )
        self.assertAlmostEqual(float(best[0]), 0.7, places=5)
        self.assertEqual(int(where[0]) - 0 + 1, scan.MIN_PSEUDOEXON_LENGTH)


class ScanLoopTests(unittest.TestCase):
    """The windowed scan must cover every position exactly once, in order."""

    class FakeModel:
        """Returns a probability equal to the position's index within the scored piece."""

        def __init__(self, scale):
            self.scale = scale
            self.calls = []

        def predict(self, encoded, verbose=0):
            length = encoded.shape[1] - scan.CONTEXT
            self.calls.append(encoded.shape[1])
            out = np.zeros((1, length, 3), dtype="float32")
            out[0, :, 1] = np.arange(length) * self.scale
            out[0, :, 2] = np.arange(length) * self.scale * 2
            return out

    def test_every_position_is_scored_once_and_chunks_are_contiguous(self):
        seq = "A" * (scan.CONTEXT + 12)
        model = self.FakeModel(1.0)
        acceptors, donors = scan_quiet(seq, [model], chunk=5)
        self.assertEqual(len(acceptors), 12)
        # Three chunks of 5, 5 and 2 scored positions, each restarting its own index.
        self.assertEqual(list(acceptors), [0, 1, 2, 3, 4, 0, 1, 2, 3, 4, 0, 1])
        self.assertEqual(model.calls, [scan.CONTEXT + 5, scan.CONTEXT + 5, scan.CONTEXT + 2])

    def test_the_models_are_averaged(self):
        seq = "A" * (scan.CONTEXT + 4)
        acceptors, donors = scan_quiet(seq, [self.FakeModel(1.0), self.FakeModel(3.0)], chunk=4)
        self.assertEqual(list(acceptors), [0, 2, 4, 6])
        self.assertEqual(list(donors), [0, 4, 8, 12])

    def test_a_sequence_shorter_than_the_context_is_refused(self):
        with self.assertRaises(ValueError):
            scan_quiet("A" * scan.CONTEXT, [self.FakeModel(1.0)], chunk=4)


def scan_quiet(seq, models, chunk):
    return scan.scan_reference(seq, models, chunk=chunk, log=lambda *a, **k: None)


if __name__ == "__main__":
    unittest.main()
