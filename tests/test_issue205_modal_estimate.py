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
