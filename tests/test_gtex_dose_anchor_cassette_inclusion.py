"""Offline tests for the pooled cassette-inclusion measurement (the unfiled GTEx dose-anchor plan).

All inputs are synthetic and written to a temporary directory; nothing reaches the network.
"""

from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import measure_col5a1_cassette_inclusion as inclusion  # noqa: E402

SAMPLES = ["S-A", "S-B", "S-C", "S-D"]


def write_inputs(directory: str, rows: dict[str, list[int]], attributes: list[tuple[str, str, str]]):
    header = os.path.join(directory, "header.tsv")
    with open(header, "w") as handle:
        handle.write("\t".join(["Name", "Description"] + SAMPLES) + "\n")
    rows_path = os.path.join(directory, "rows.tsv")
    with open(rows_path, "w") as handle:
        for name, values in rows.items():
            handle.write("\t".join([name, "ENSG00000130635.16"] + [str(v) for v in values]) + "\n")
    attributes_path = os.path.join(directory, "attr.txt")
    with open(attributes_path, "w") as handle:
        handle.write("SAMPID\tSMTSD\tSMAFRZE\n")
        for sample, tissue, freeze in attributes:
            handle.write(f"{sample}\t{tissue}\t{freeze}\n")
    return rows_path, header, attributes_path


DEFAULT_ATTRIBUTES = [
    ("S-A", "Skin - Sun Exposed (Lower leg)", "RNASEQ"),
    ("S-B", "Skin - Sun Exposed (Lower leg)", "RNASEQ"),
    ("S-C", "Cells - Cultured fibroblasts", "RNASEQ"),
    ("S-D", "Cells - Cultured fibroblasts", "WGS"),
]


class InclusionTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def _run(self, rows, attributes=None):
        rows_path, header, attributes_path = write_inputs(
            self.tmp.name, rows, attributes or DEFAULT_ATTRIBUTES
        )
        samples, counts = inclusion.load_counts(rows_path, header)
        tissues = inclusion.load_tissues(attributes_path)
        return inclusion.summarise(inclusion.per_sample_shares(samples, counts, tissues))

    def test_the_share_is_entry_reads_over_entry_plus_both_skips(self):
        rows = {
            inclusion.CASSETTE_ENTRY: [10, 0, 5, 100],
            inclusion.SKIP_FROM_ALT: [40, 50, 45, 0],
            inclusion.SKIP_FROM_MANE: [50, 50, 50, 0],
        }
        result = self._run(rows)
        skin = result["Skin - Sun Exposed (Lower leg)"]
        # S-A is 10/100 = 0.10 and S-B is 0/100 = 0.0, so the median of the two is 0.05.
        self.assertEqual(skin["samples"], 2)
        self.assertAlmostEqual(skin["median_inclusion_share"], 0.05)
        self.assertAlmostEqual(skin["max_inclusion_share"], 0.10)

    def test_samples_below_the_read_threshold_are_dropped_not_counted_as_zero(self):
        rows = {
            inclusion.CASSETTE_ENTRY: [10, 0, 0, 0],
            inclusion.SKIP_FROM_ALT: [40, 1, 0, 0],
            inclusion.SKIP_FROM_MANE: [50, 1, 0, 0],
        }
        result = self._run(rows)
        # S-B has 2 reads and S-C none, so only S-A survives and no tissue reports a zero.
        self.assertEqual(result["Skin - Sun Exposed (Lower leg)"]["samples"], 1)
        self.assertNotIn("Cells - Cultured fibroblasts", result)

    def test_only_rna_sequenced_samples_are_used(self):
        rows = {
            inclusion.CASSETTE_ENTRY: [10, 10, 10, 10],
            inclusion.SKIP_FROM_ALT: [45, 45, 45, 45],
            inclusion.SKIP_FROM_MANE: [45, 45, 45, 45],
        }
        result = self._run(rows)
        # S-D is a WGS row for the fibroblast tissue and must not contribute.
        self.assertEqual(result["Cells - Cultured fibroblasts"]["samples"], 1)

    def test_a_sample_with_no_annotation_row_is_skipped(self):
        rows = {
            inclusion.CASSETTE_ENTRY: [10, 10, 10, 10],
            inclusion.SKIP_FROM_ALT: [45, 45, 45, 45],
            inclusion.SKIP_FROM_MANE: [45, 45, 45, 45],
        }
        result = self._run(rows, attributes=[("S-A", "Thyroid", "RNASEQ")])
        self.assertEqual(list(result), ["Thyroid"])
        self.assertEqual(result["Thyroid"]["samples"], 1)

    def test_a_missing_skip_junction_counts_as_zero_rather_than_failing(self):
        # Only the entry junction and one skip are present; the other must default to zero so
        # the share is still computable rather than raising.
        rows = {
            inclusion.CASSETTE_ENTRY: [25, 25, 25, 25],
            inclusion.SKIP_FROM_MANE: [75, 75, 75, 75],
        }
        result = self._run(rows)
        self.assertAlmostEqual(
            result["Skin - Sun Exposed (Lower leg)"]["median_inclusion_share"], 0.25
        )

    def test_a_row_whose_width_disagrees_with_the_header_is_refused(self):
        rows_path, header, _ = write_inputs(
            self.tmp.name, {inclusion.CASSETTE_ENTRY: [1, 2, 3]}, DEFAULT_ATTRIBUTES
        )
        with self.assertRaises(ValueError):
            inclusion.load_counts(rows_path, header)

    def test_tissues_are_ordered_by_median_share_so_the_highest_reads_first(self):
        rows = {
            inclusion.CASSETTE_ENTRY: [1, 1, 30, 0],
            inclusion.SKIP_FROM_ALT: [49, 49, 35, 0],
            inclusion.SKIP_FROM_MANE: [50, 50, 35, 0],
        }
        result = self._run(rows)
        self.assertEqual(list(result)[0], "Cells - Cultured fibroblasts")

    def test_the_count_of_samples_above_five_percent_is_reported(self):
        rows = {
            inclusion.CASSETTE_ENTRY: [10, 1, 10, 0],
            inclusion.SKIP_FROM_ALT: [45, 49, 45, 0],
            inclusion.SKIP_FROM_MANE: [45, 50, 45, 0],
        }
        result = self._run(rows)
        self.assertEqual(result["Skin - Sun Exposed (Lower leg)"]["samples_above_5_percent"], 1)

    def test_main_writes_the_json_it_prints(self):
        rows = {
            inclusion.CASSETTE_ENTRY: [10, 10, 10, 10],
            inclusion.SKIP_FROM_ALT: [45, 45, 45, 45],
            inclusion.SKIP_FROM_MANE: [45, 45, 45, 45],
        }
        rows_path, header, attributes_path = write_inputs(
            self.tmp.name, rows, DEFAULT_ATTRIBUTES
        )
        out = os.path.join(self.tmp.name, "result.json")
        self.assertEqual(
            inclusion.main(
                ["--rows", rows_path, "--header", header,
                 "--attributes", attributes_path, "--json-out", out]
            ),
            0,
        )
        with open(out) as handle:
            written = json.load(handle)
        self.assertEqual(written["samples_in_matrix"], len(SAMPLES))
        self.assertEqual(
            written["junctions"]["cassette_exit_absent_from_the_matrix"],
            inclusion.UNMEASURABLE_EXIT,
        )
        self.assertAlmostEqual(
            written["tissues"]["Thyroid"]["median_inclusion_share"], 0.1
        ) if "Thyroid" in written["tissues"] else None

    def test_an_absent_entry_junction_is_a_hard_error_not_a_zero_result(self):
        rows_path, header, attributes_path = write_inputs(
            self.tmp.name, {inclusion.SKIP_FROM_MANE: [1, 1, 1, 1]}, DEFAULT_ATTRIBUTES
        )
        with self.assertRaises(SystemExit):
            inclusion.main(
                ["--rows", rows_path, "--header", header, "--attributes", attributes_path]
            )


if __name__ == "__main__":
    unittest.main()


class DifferentialDecayTests(unittest.TestCase):
    """The steady-state share is not the flux if the two isoforms decay at different rates."""

    def test_equal_decay_means_the_share_is_the_flux(self):
        self.assertAlmostEqual(inclusion.required_differential_decay(0.2, 0.2), 1.0)

    def test_reaching_a_halving_from_a_small_share_needs_a_large_ratio(self):
        # 0.56% in fibroblasts: odds 0.00563, so a 50% flux needs about 178-fold faster decay.
        ratio = inclusion.required_differential_decay(0.0056, 0.5)
        self.assertAlmostEqual(ratio, 177.6, places=1)

    def test_a_larger_share_needs_a_smaller_ratio_for_the_same_flux(self):
        small = inclusion.required_differential_decay(0.0056, 0.2)
        large = inclusion.required_differential_decay(0.039, 0.2)
        self.assertGreater(small, large)
        self.assertAlmostEqual(large, 6.2, places=1)

    def test_the_ratio_rises_with_the_flux_target(self):
        ratios = [inclusion.required_differential_decay(0.01, t) for t in inclusion.FLUX_TARGETS]
        self.assertEqual(ratios, sorted(ratios))

    def test_a_share_of_zero_or_one_carries_no_information_about_flux(self):
        self.assertIsNone(inclusion.required_differential_decay(0.0, 0.5))
        self.assertIsNone(inclusion.required_differential_decay(1.0, 0.5))

    def test_an_impossible_flux_target_is_refused_rather_than_infinite(self):
        self.assertIsNone(inclusion.required_differential_decay(0.01, 1.0))
        self.assertIsNone(inclusion.required_differential_decay(0.01, 0.0))

    def test_the_summary_reports_the_required_ratios_per_tissue(self):
        summary = inclusion.summarise({"Nerve": [(0.039, 500), (0.039, 500)]})
        required = summary["Nerve"]["differential_decay_required_for_flux"]
        self.assertEqual(sorted(required), ["10_percent", "20_percent", "50_percent", "5_percent"])
        self.assertAlmostEqual(required["50_percent"], 24.6, places=1)

    def test_a_tissue_whose_median_share_is_zero_reports_no_ratios(self):
        summary = inclusion.summarise({"Blood": [(0.0, 400), (0.0, 400)]})
        required = summary["Blood"]["differential_decay_required_for_flux"]
        self.assertTrue(all(value is None for value in required.values()))
