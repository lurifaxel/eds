"""Offline tests for the resumable full-saturation driver (issue #205).

The driver's whole purpose is that a 53-hour scan can be stopped and resumed without losing
or repeating work, so what is tested here is the bookkeeping: how the gene is cut into
blocks, when a block counts as finished, and what progress is reported. No model is loaded.
"""

from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import run_full_col5a1_saturation as driver  # noqa: E402


class BlockTests(unittest.TestCase):
    def test_blocks_tile_the_interval_without_gaps_or_overlap(self):
        walk = driver.blocks(100, 109, size=4)
        self.assertEqual(walk, [(100, 103), (104, 107), (108, 109)])

    def test_the_last_block_is_truncated_not_extended_past_the_gene(self):
        walk = driver.blocks(1, 10, size=4)
        self.assertEqual(walk[-1], (9, 10))

    def test_an_interval_shorter_than_one_block_is_a_single_block(self):
        self.assertEqual(driver.blocks(5, 7, size=100), [(5, 7)])

    def test_a_single_position_is_one_block(self):
        self.assertEqual(driver.blocks(5, 5, size=10), [(5, 5)])

    def test_blocks_are_in_genomic_order(self):
        walk = driver.blocks(1000, 5000, size=700)
        self.assertEqual(walk, sorted(walk))


class PlanTests(unittest.TestCase):
    def test_three_variants_are_planned_per_kept_position(self):
        planned = driver.plan_block("ACGTACGT", 100, (100, 103), lambda p: True)
        self.assertEqual(planned, 12)

    def test_positions_the_filter_rejects_are_not_planned(self):
        planned = driver.plan_block("ACGTACGT", 100, (100, 103), lambda p: p != 101)
        self.assertEqual(planned, 9)

    def test_a_block_with_nothing_kept_plans_nothing(self):
        self.assertEqual(driver.plan_block("ACGT", 100, (100, 103), lambda p: False), 0)


class ProgressTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)

    def _write(self, block_start: int, records: list[tuple[int, str]]):
        path = driver.shard_path(self.dir.name, block_start)
        with open(path, "w") as handle:
            for position, alt in records:
                handle.write(json.dumps({"position": position, "alt": alt}) + "\n")

    def test_a_block_with_no_shard_is_not_complete(self):
        self.assertFalse(driver.block_is_complete(self.dir.name, (100, 103), 3))

    def test_a_block_is_complete_once_its_shard_holds_every_planned_variant(self):
        self._write(100, [(100, "A"), (100, "C"), (100, "G")])
        self.assertTrue(driver.block_is_complete(self.dir.name, (100, 103), 3))

    def test_a_partly_scored_block_is_not_complete(self):
        self._write(100, [(100, "A")])
        self.assertFalse(driver.block_is_complete(self.dir.name, (100, 103), 3))

    def test_progress_counts_scored_variants_across_shards(self):
        self._write(100, [(100, "A"), (100, "C")])
        self._write(200, [(200, "T")])
        report = driver.progress(self.dir.name, {(100, 199): 4, (200, 299): 1})
        self.assertEqual(report["scored_variants"], 3)
        self.assertEqual(report["planned_variants"], 5)
        self.assertAlmostEqual(report["fraction"], 0.6)
        self.assertEqual(report["blocks_complete"], 1)

    def test_an_over_full_shard_does_not_inflate_progress_past_its_plan(self):
        # A shard may hold variants the current plan excludes, for instance from an earlier
        # run with --include-exonic. Counting those would report more than 100% complete.
        self._write(100, [(100, "A"), (100, "C"), (100, "G"), (101, "A")])
        report = driver.progress(self.dir.name, {(100, 199): 3})
        self.assertEqual(report["scored_variants"], 3)
        self.assertAlmostEqual(report["fraction"], 1.0)

    def test_progress_on_an_untouched_cache_is_zero_not_an_error(self):
        report = driver.progress(self.dir.name, {(100, 199): 10})
        self.assertEqual(report["scored_variants"], 0)
        self.assertEqual(report["fraction"], 0.0)

    def test_the_remaining_estimate_uses_the_measured_rate(self):
        report = driver.progress(self.dir.name, {(100, 199): 10})
        self.assertAlmostEqual(
            report["estimated_hours_remaining"], 10 * driver.SECONDS_PER_VARIANT / 3600.0
        )

    def test_an_empty_plan_reports_complete_rather_than_dividing_by_zero(self):
        report = driver.progress(self.dir.name, {})
        self.assertEqual(report["fraction"], 1.0)

    def test_each_block_gets_its_own_shard_file(self):
        self.assertNotEqual(
            driver.shard_path(self.dir.name, 100), driver.shard_path(self.dir.name, 200)
        )


if __name__ == "__main__":
    unittest.main()


class SupportedRangeTests(unittest.TestCase):
    """A sequence with only 5,000 bases of flank cannot saturate its own first positions."""

    def test_the_supported_range_excludes_the_report_radius_at_each_edge(self):
        import saturate_col5a1_candidate_windows as sat

        length = 2 * driver.CONTEXT_HALF + 1000
        low, high = driver.supported_range("A" * length, 1000)
        self.assertEqual(low, 1000 + driver.CONTEXT_HALF + sat.REPORT_RADIUS)
        self.assertEqual(high, 1000 + length - 1 - driver.CONTEXT_HALF - sat.REPORT_RADIUS)

    def test_a_fifty_base_wider_flank_recovers_exactly_the_missing_positions(self):
        import saturate_col5a1_candidate_windows as sat

        narrow = driver.supported_range("A" * 213120, 134636724)
        wide = driver.supported_range("A" * 213220, 134636674)
        self.assertEqual(narrow[0] - wide[0], sat.REPORT_RADIUS)
        self.assertEqual(wide[1] - narrow[1], sat.REPORT_RADIUS)

    def test_the_narrow_window_cannot_reach_the_gene_start(self):
        # The exact gap the end-to-end run hit: the gene starts at 134,641,724 and the
        # sequence fetched with 5,000-base flanks supports only from 50 bases later.
        low, _ = driver.supported_range("A" * 213120, 134636724)
        self.assertGreater(low, 134641724)
        self.assertEqual(low, 134641774)

    def test_the_wide_window_reaches_both_ends_of_the_gene(self):
        low, high = driver.supported_range("A" * 213220, 134636674)
        self.assertLessEqual(low, 134641724)
        self.assertGreaterEqual(high, 134844843)
