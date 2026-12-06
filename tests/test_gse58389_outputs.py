import csv
import gzip
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUTS = ROOT / "research" / "outputs" / "gse58389"


class GSE58389OutputTests(unittest.TestCase):
    def test_manifest_records_paired_design_and_pinned_model(self):
        manifest = json.loads((OUTPUTS / "manifest.json").read_text())
        self.assertEqual(manifest["dataset"], "GSE58389")
        self.assertEqual(manifest["matrix_dimensions"], [62973, 40])
        self.assertEqual(manifest["donors"], 10)
        self.assertEqual(manifest["design_rank"], manifest["design_columns"])
        self.assertEqual(manifest["residual_degrees_of_freedom"], 27)
        self.assertEqual(manifest["unique_probes_after_replicate_spot_averaging"], 42545)
        self.assertEqual(manifest["limma_version"], "3.54.2")
        self.assertEqual(
            manifest["contrasts"],
            ["stretch_vs_static_5h", "stretch_vs_static_24h", "interaction_24h_minus_5h"],
        )
        self.assertTrue(all(len(value) == 64 for value in manifest["input_sha256"].values()))

    def test_targets_use_direct_probe_mappings_and_all_prespecified_contrasts(self):
        with (OUTPUTS / "target_probe_results.tsv").open() as handle:
            rows = list(csv.DictReader(handle, delimiter="\t"))
        self.assertEqual(len(rows), 21)
        expected = {
            "COL5A1": {"A_33_P3629678", "A_23_P83818", "A_33_P3383351"},
            "COL5A2": {"A_23_P33196"},
            "COL1A1": {"A_33_P3304668"},
            "COL1A2": {"A_24_P277934"},
            "COL3A1": {"A_24_P935491"},
        }
        observed = {gene: set() for gene in expected}
        for row in rows:
            observed[row["gene"]].add(row["probe"])
            self.assertIn(row["contrast"], {
                "stretch_vs_static_5h", "stretch_vs_static_24h", "interaction_24h_minus_5h"
            })
            estimate = float(row["logFC"])
            self.assertLessEqual(float(row["lower_95"]), estimate)
            self.assertGreaterEqual(float(row["upper_95"]), estimate)
        significant = {(r["gene"], r["contrast"]) for r in rows if float(r["adj.P.Val"]) < 0.05}
        self.assertEqual(significant, {
            ("COL5A2", "stretch_vs_static_24h"),
            ("COL1A2", "stretch_vs_static_5h"),
        })
        self.assertEqual(observed, expected)
        repeated_spots = {row["probe"]: row["feature_count"] for row in rows}
        self.assertEqual(repeated_spots["A_33_P3629678"], "2")
        self.assertEqual(repeated_spots["A_23_P33196"], "2")

    def test_all_target_donor_effects_are_present_once_per_probe_and_donor(self):
        with (OUTPUTS / "target_donor_effects.tsv").open() as handle:
            rows = list(csv.DictReader(handle, delimiter="\t"))
        self.assertEqual(len(rows), 70)
        self.assertEqual(len({(r["probe"], r["donor"]) for r in rows}), 70)
        self.assertTrue(all(r["subject"] for r in rows))

    def test_all_probe_file_contains_one_row_per_probe_and_contrast(self):
        with gzip.open(OUTPUTS / "probe_results.tsv.gz", "rt") as handle:
            reader = csv.DictReader(handle, delimiter="\t")
            count = 0
            seen = set()
            for row in reader:
                count += 1
                key = (row["probe"], row["contrast"])
                self.assertNotIn(key, seen)
                seen.add(key)
                self.assertGreaterEqual(float(row["adj.P.Val"]), 0.0)
                self.assertLessEqual(float(row["adj.P.Val"]), 1.0)
        self.assertEqual(count, 42545 * 3)


if __name__ == "__main__":
    unittest.main()
