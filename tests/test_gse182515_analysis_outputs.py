import csv
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "research/gse182515-results"


def read_csv(name):
    with (RESULTS / name).open(newline="", encoding="utf-8") as source:
        return list(csv.DictReader(source))


class GSE182515AnalysisOutputTests(unittest.TestCase):
    def test_analysis_records_single_model_and_nine_libraries(self):
        info = (RESULTS / "run-info.txt").read_text(encoding="utf-8")
        self.assertIn("DESeq2 1.38.3", info)
        self.assertIn("model ~ donor + condition", info)
        self.assertIn("retained_features 18523", info)
        self.assertIn("samples 9", info)
        sample_map = read_csv("sample-map.csv")
        self.assertEqual(len(sample_map), 9)
        self.assertEqual(len({(row["donor_alias"], row["condition"]) for row in sample_map}), 9)

    def test_collagen_v_targets_are_direct_and_uncertain(self):
        rows = read_csv("collagen-v-targets.csv")
        self.assertEqual(len(rows), 4)
        self.assertEqual({row["symbol"] for row in rows}, {"COL5A1", "COL5A2"})
        for row in rows:
            self.assertLess(float(row["ci_low"]), 0)
            self.assertGreater(float(row["ci_high"]), 0)
            self.assertGreater(float(row["padj"]), 0.05)

    def test_knockdown_and_normalization_checks_are_preserved(self):
        rows = read_csv("knockdown-targets.csv")
        by_key = {(row["contrast"], row["symbol"]): row for row in rows}
        self.assertLess(float(by_key[("foxf2", "FOXF2")]["log2FoldChange"]), -1.5)
        self.assertLess(float(by_key[("foxf2", "MKX")]["log2FoldChange"]), -0.3)
        self.assertLess(float(by_key[("mkx", "MKX")]["log2FoldChange"]), -1.0)
        ratios = read_csv("panel-donor-ratios.csv")
        self.assertEqual(len(ratios), 3 * 2 * 34)
        mkx_col5a2 = [row for row in ratios
                      if row["symbol"] == "COL5A2" and row["condition"] == "MKX"]
        self.assertEqual(len(mkx_col5a2), 3)
        self.assertTrue(all(float(row["library_size_cpm_log2_ratio"]) < 0
                            for row in mkx_col5a2))


if __name__ == "__main__":
    unittest.main()
