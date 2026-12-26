"""Offline tests for the COL5A1 saturation scanner (issue #205).

No model is loaded and no network call is made. What is tested is the part that decides
whether a long scan is correct and survivable: which variants are planned, what the cache
does, and how a gain is summarised from reference and alternative score arrays.
"""

from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import saturate_col5a1_candidate_windows as sat  # noqa: E402


class PlanTests(unittest.TestCase):
    def test_three_alternatives_are_planned_per_position(self):
        plan = sat.planned_variants("ACGT", 100, 101, 101)
        self.assertEqual(plan, [(101, "A"), (101, "G"), (101, "T")])

    def test_the_reference_base_is_never_planned_as_its_own_alternative(self):
        plan = sat.planned_variants("AAAA", 100, 100, 103)
        self.assertEqual(len(plan), 12)
        self.assertTrue(all(alt != "A" for _, alt in plan))

    def test_the_interval_is_closed_at_both_ends(self):
        plan = sat.planned_variants("ACGT", 100, 100, 103)
        self.assertEqual(sorted({p for p, _ in plan}), [100, 101, 102, 103])

    def test_positions_are_read_against_the_window_start_not_the_interval(self):
        # Position 105 of a window starting at 100 is the sixth base, "T".
        plan = sat.planned_variants("AAAAATAAAA", 100, 105, 105)
        self.assertEqual(sorted(alt for _, alt in plan), ["A", "C", "G"])


class CacheTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.path = os.path.join(self.dir.name, "cache.jsonl")

    def test_a_missing_cache_is_empty_rather_than_an_error(self):
        self.assertEqual(sat.load_cache(os.path.join(self.dir.name, "absent.jsonl")), {})

    def test_records_round_trip_through_the_cache(self):
        records = [{"position": 7, "alt": "C", "donor_gain": 0.5}]
        sat.append_cache(self.path, records)
        loaded = sat.load_cache(self.path)
        self.assertEqual(loaded["7C"]["donor_gain"], 0.5)

    def test_appending_keeps_earlier_records(self):
        sat.append_cache(self.path, [{"position": 1, "alt": "A"}])
        sat.append_cache(self.path, [{"position": 2, "alt": "C"}])
        self.assertEqual(sorted(sat.load_cache(self.path)), ["1A", "2C"])

    def test_blank_lines_in_the_cache_are_skipped(self):
        with open(self.path, "w") as handle:
            handle.write(json.dumps({"position": 1, "alt": "A"}) + "\n\n")
        self.assertEqual(list(sat.load_cache(self.path)), ["1A"])

    def test_a_position_and_an_alternative_together_make_the_key(self):
        # Keying on position alone would collide across the three alternatives and silently
        # throw away two thirds of a saturation scan.
        self.assertNotEqual(sat.variant_key(100, "A"), sat.variant_key(100, "C"))
        self.assertEqual(sat.variant_key(100, "A"), "100A")

    def test_appending_nothing_does_not_create_a_file(self):
        sat.append_cache(self.path, [])
        self.assertFalse(os.path.exists(self.path))


class SummaryTests(unittest.TestCase):
    """A gain is the largest increase within the report radius, with its position."""

    def _arrays(self, n=21):
        return (np.zeros(n), np.zeros(n), np.zeros(n), np.zeros(n))

    def test_a_created_donor_is_reported_with_its_position(self):
        ref_acc, ref_don, alt_acc, alt_don = self._arrays()
        alt_don[12] = 0.9
        out = sat.summarise_variant(1010, "C", "T", 1000, ref_acc, ref_don, alt_acc, alt_don)
        self.assertAlmostEqual(out["donor_gain"], 0.9)
        self.assertEqual(out["donor_gain_position"], 1012)
        self.assertAlmostEqual(out["acceptor_gain"], 0.0)

    def test_a_lost_site_is_reported_as_a_loss_not_a_negative_gain(self):
        ref_acc, ref_don, alt_acc, alt_don = self._arrays()
        ref_acc[5] = 0.8
        out = sat.summarise_variant(1010, "C", "T", 1000, ref_acc, ref_don, alt_acc, alt_don)
        self.assertAlmostEqual(out["acceptor_loss"], 0.8)
        self.assertLessEqual(out["acceptor_gain"], 0.0)

    def test_the_radius_is_clipped_at_the_start_of_the_array(self):
        # A variant whose window is truncated must not index before zero.
        ref_acc, ref_don, alt_acc, alt_don = self._arrays(5)
        alt_don[0] = 0.4
        out = sat.summarise_variant(1000, "C", "T", 1000, ref_acc, ref_don, alt_acc, alt_don)
        self.assertAlmostEqual(out["donor_gain"], 0.4)
        self.assertEqual(out["donor_gain_position"], 1000)

    def test_the_radius_is_clipped_at_the_end_of_the_array(self):
        ref_acc, ref_don, alt_acc, alt_don = self._arrays(5)
        alt_acc[4] = 0.3
        out = sat.summarise_variant(1004, "C", "T", 1000, ref_acc, ref_don, alt_acc, alt_don)
        self.assertAlmostEqual(out["acceptor_gain"], 0.3)
        self.assertEqual(out["acceptor_gain_position"], 1004)

    def test_the_reference_and_alternative_bases_are_carried_through(self):
        ref_acc, ref_don, alt_acc, alt_don = self._arrays()
        out = sat.summarise_variant(1010, "G", "A", 1000, ref_acc, ref_don, alt_acc, alt_don)
        self.assertEqual((out["ref"], out["alt"], out["position"]), ("G", "A", 1010))

    def test_a_gain_outside_the_radius_is_not_reported(self):
        # The array here is wider than the radius, so a distant change must be excluded.
        n = 2 * sat.REPORT_RADIUS + 41
        ref_acc, ref_don = np.zeros(n), np.zeros(n)
        alt_acc, alt_don = np.zeros(n), np.zeros(n)
        alt_don[0] = 0.95  # 70 bases upstream of the variant at index 70
        first = 1000
        out = sat.summarise_variant(
            first + 70, "C", "T", first, ref_acc, ref_don, alt_acc, alt_don
        )
        self.assertAlmostEqual(out["donor_gain"], 0.0)


if __name__ == "__main__":
    unittest.main()
