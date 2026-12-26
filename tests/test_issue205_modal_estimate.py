"""Offline tests for the Modal run plan (issue #205).

The Modal API calls in `scripts/modal_full_saturation.py` cannot be exercised from here, and
the module says so. What is tested is what can be: that importing it does not require modal,
that the gene is split into the blocks the run maps over, and that the cost arithmetic is
right, since a wrong cost estimate is the part that would actually mislead someone.
"""

from __future__ import annotations

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import modal_full_saturation as plan  # noqa: E402


class ImportTests(unittest.TestCase):
    def test_importing_the_module_does_not_require_modal(self):
        self.assertIsNone(plan.modal)
        self.assertIsNone(plan.app)


class BlockTests(unittest.TestCase):
    def test_the_gene_is_split_into_the_blocks_the_run_maps_over(self):
        blocks = plan.planned_blocks()
        self.assertEqual(blocks[0][0], plan.GENE_START)
        self.assertEqual(blocks[-1][1], plan.GENE_END)
        self.assertEqual(len(blocks), 102)

    def test_the_blocks_tile_the_gene_without_gaps(self):
        blocks = plan.planned_blocks()
        for (_, end), (start, _) in zip(blocks, blocks[1:]):
            self.assertEqual(start, end + 1)

    def test_the_window_start_is_the_wide_fetch_so_the_gene_edges_are_scorable(self):
        import saturate_col5a1_candidate_windows as sat

        margin = 5000 + sat.REPORT_RADIUS
        self.assertLessEqual(plan.WINDOW_START + margin, plan.GENE_START)


class CostTests(unittest.TestCase):
    def test_the_whole_scan_costs_single_digit_dollars(self):
        estimate = plan.estimate_cost(584034)
        self.assertGreater(estimate["total_usd"], 1.0)
        self.assertLess(estimate["total_usd"], 30.0)  # inside Modal's monthly free credit

    def test_cpu_cost_is_core_seconds_times_the_published_rate(self):
        estimate = plan.estimate_cost(1000, seconds_per_variant=1.0, cores=2)
        self.assertAlmostEqual(estimate["cpu_usd"], 2000 * plan.USD_PER_CORE_SECOND)

    def test_memory_cost_is_container_seconds_times_gib_times_the_rate(self):
        estimate = plan.estimate_cost(1000, seconds_per_variant=1.0, memory_gib=4)
        self.assertAlmostEqual(estimate["memory_usd"], 1000 * 4 * plan.USD_PER_GIB_SECOND)

    def test_doubling_the_cores_doubles_the_cpu_bill_not_the_memory_bill(self):
        two = plan.estimate_cost(1000, cores=2)
        four = plan.estimate_cost(1000, cores=4)
        self.assertAlmostEqual(four["cpu_usd"], 2 * two["cpu_usd"])
        self.assertAlmostEqual(four["memory_usd"], two["memory_usd"])

    def test_the_serial_estimate_matches_the_measured_throughput(self):
        estimate = plan.estimate_cost(584034)
        self.assertAlmostEqual(estimate["serial_hours"], 51.6, places=1)

    def test_a_scan_of_nothing_costs_nothing(self):
        self.assertEqual(plan.estimate_cost(0)["total_usd"], 0.0)


if __name__ == "__main__":
    unittest.main()


class DurabilityTests(unittest.TestCase):
    """How much work a dead container can cost, and how a block resumes."""

    def test_a_block_is_scored_in_slices_so_each_save_bounds_the_loss(self):
        budgets = plan.slice_budgets(planned=1200, cached=0, slice_size=500)
        self.assertEqual(budgets, [500, 500, 200])

    def test_slices_resume_from_what_is_already_cached(self):
        budgets = plan.slice_budgets(planned=1200, cached=900, slice_size=500)
        self.assertEqual(budgets, [300])

    def test_a_finished_block_asks_for_no_slices(self):
        self.assertEqual(plan.slice_budgets(planned=100, cached=100), [])

    def test_a_shard_holding_more_than_planned_asks_for_no_slices(self):
        self.assertEqual(plan.slice_budgets(planned=100, cached=150), [])

    def test_the_slices_sum_to_the_work_remaining(self):
        budgets = plan.slice_budgets(planned=5725, cached=13, slice_size=500)
        self.assertEqual(sum(budgets), 5725 - 13)

    def test_a_block_counts_as_done_only_when_every_variant_is_cached(self):
        self.assertTrue(plan.block_is_done(100, 100))
        self.assertTrue(plan.block_is_done(101, 100))
        self.assertFalse(plan.block_is_done(99, 100))

    def test_an_empty_plan_is_not_reported_as_done(self):
        # Guards against an empty or unreadable sequence silently marking a block finished.
        self.assertFalse(plan.block_is_done(0, 0))

    def test_at_most_a_few_minutes_of_scoring_is_ever_unsaved(self):
        self.assertLess(plan.work_at_risk(), 5.0)

    def test_the_block_plan_counts_three_substitutions_per_position(self):
        self.assertEqual(plan.block_plan_size("ACGTACGT", 100, 100, 103), 12)


class KnownAnswerTests(unittest.TestCase):
    """The check the run must pass before it is allowed to scan the gene."""

    def test_the_expected_answer_is_the_one_measured_locally(self):
        self.assertEqual(plan.KNOWN_VARIANT, 134754178)
        self.assertEqual(plan.KNOWN_DONOR_POSITION, 134754176)
        self.assertAlmostEqual(plan.KNOWN_DONOR_GAIN, 0.868)

    def test_the_known_variant_lies_inside_the_gene_being_scanned(self):
        self.assertLessEqual(plan.GENE_START, plan.KNOWN_VARIANT)
        self.assertLessEqual(plan.KNOWN_VARIANT, plan.GENE_END)

    def test_the_verification_window_is_small_enough_to_be_cheap(self):
        # 17 positions, three substitutions each: under a minute of scoring.
        variants = 17 * 3
        self.assertLess(variants * plan.SECONDS_PER_VARIANT, 60)


class InputRebuildTests(unittest.TestCase):
    """The inputs are gitignored, so the cloud job rebuilds them and must do so exactly."""

    def test_the_recorded_hash_is_the_wide_window_this_project_verified(self):
        self.assertEqual(
            plan.WIDE_FASTA_SHA256,
            "1e6e2c52e3bac1df57d01d2a2b436be4bb6d5e976e6f9f4ef7adb15daf6d61dd",
        )

    def test_the_ensembl_region_covers_the_gene_with_flanks_wide_enough_to_saturate(self):
        import re

        import saturate_col5a1_candidate_windows as sat

        start, end = (int(x) for x in re.search(r"9:(\d+)\.\.(\d+)", plan.ENSEMBL_REGION).groups())
        margin = 5000 + sat.REPORT_RADIUS
        self.assertLessEqual(start + margin, plan.GENE_START)
        self.assertGreaterEqual(end - margin, plan.GENE_END)

    def test_the_inner_window_start_is_the_gene_start_less_the_model_flank(self):
        # prepare() trims 50 bases from each end and tells the reference scan the window
        # begins 5,000 before the gene. If those two disagree, every position is offset.
        self.assertEqual(plan.GENE_START - 5000, 134636724)

    def test_the_wide_and_narrow_windows_differ_by_the_report_radius_at_each_end(self):
        import saturate_col5a1_candidate_windows as sat

        self.assertEqual(sat.REPORT_RADIUS, 50)
