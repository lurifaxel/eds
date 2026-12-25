from tests.local_integration import local_integration
import unittest
from pathlib import Path

from scripts import analyze_issue_148_dermal_subtype as analysis


class Issue148DermalSubtypeTests(unittest.TestCase):
    @local_integration
    def test_spatial_sample_pairs_are_three_matched_donors(self):
        samples = analysis.parse_soft_samples(analysis.DATA / "GSE109822_family.soft.gz")
        mapped = analysis.parse_gse109822(samples)
        self.assertEqual(len(mapped), 6)
        self.assertEqual({row["donor"] for row in mapped}, {"1", "2", "3"})
        self.assertEqual(sum(row["compartment"] == "papillary" for row in mapped), 3)
        self.assertEqual(sum(row["compartment"] == "reticular" for row in mapped), 3)

    @local_integration
    def test_array_metadata_stop_and_accession_correction(self):
        samples = analysis.parse_soft_samples(analysis.DATA / "GSE104318_family.soft.gz")
        mapped, missing = analysis.parse_gse104318_metadata(samples)
        self.assertEqual(len(mapped), 17)
        self.assertEqual(missing, ["Patient 3_single cells_rep1"])
        actual = next(row for row in mapped if row["accession"] == "GSM2795172")
        self.assertEqual((actual["donor_label"], actual["condition"], actual["replicate_label"]),
                         ("3", "clusters", "1"))

    @local_integration
    def test_direct_platform_mapping_and_spatial_fixed_panel(self):
        platform = analysis.parse_platform(analysis.DATA / "GPL24052_family.soft.gz")
        self.assertIn("1289", platform.values())
        self.assertIn("1290", platform.values())
        observations, summaries = analysis.analyze_spatial(analysis.DATA / "GSE109822_dermis.csv.gz")
        self.assertEqual(len(observations), 21)
        summary = {row["gene"]: row for row in summaries}
        self.assertEqual(summary["COL5A1"]["positive_pairs"], 3)
        self.assertEqual(summary["COL5A2"]["positive_pairs"], 3)
        self.assertEqual(summary["COL5A1"]["papillary_higher_positive_pairs"], 2)
        self.assertEqual(summary["COL5A2"]["papillary_higher_positive_pairs"], 2)
        self.assertEqual(summary["COL11A2"]["positive_pairs"], 0)
        self.assertEqual(summary["COL11A2"]["pairs_with_zero_reported_value"], 3)

    @local_integration
    def test_single_cell_data_are_one_donor_only(self):
        rows = analysis.single_cell_metadata()
        self.assertEqual([row["cells"] for row in rows], [92, 92])
        self.assertTrue(all(row["donor_count"] == 1 for row in rows))
        self.assertTrue(all(row["COL5A1_direct_feature"] and row["COL5A2_direct_feature"] for row in rows))

    def test_donor_level_output_stays_in_ignored_data_path(self):
        self.assertEqual(analysis.PRIVATE_OUTPUT.parent, analysis.DATA)
        self.assertTrue(analysis.PRIVATE_OUTPUT.is_relative_to(analysis.DATA))
        self.assertFalse((analysis.OUTPUT / "GSE109822-donor-values.tsv").exists())


if __name__ == "__main__":
    unittest.main()
