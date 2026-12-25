from tests.local_integration import local_integration
import csv
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "research/gse246562-results"


def read_csv(name):
    with (RESULTS / name).open(newline="", encoding="utf-8") as source:
        return list(csv.DictReader(source))


class GSE246562AnalysisOutputTests(unittest.TestCase):
    def test_run_uses_separate_paired_donor_models(self):
        info = (RESULTS / "run-info.txt").read_text(encoding="utf-8")
        self.assertIn("design ~ donor + stiffness", info)
        self.assertIn("DESeq2 1.38.3", info)
        self.assertEqual(len(read_csv("sample-map.csv")), 12)
        qc = read_csv("library-qc.csv")
        self.assertEqual(len(qc), 12)
        self.assertEqual({row["group"] for row in qc}, {"normal", "keloid"})

    def test_both_direct_targets_and_full_panel_are_retained(self):
        expected = {"COL5A1", "COL5A2"}
        for group in ("normal", "keloid"):
            rows = read_csv(f"{group}-panel-results.csv")
            self.assertEqual(len(rows), 29)
            targets = [row for row in rows if row["role"] == "primary target"]
            self.assertEqual({row["panel_symbol"] for row in targets}, expected)
            donor_rows = read_csv(f"{group}-donor-effects.csv")
            self.assertEqual(len(donor_rows), 87)
            for gene in expected:
                self.assertEqual(sum(row["symbol"] == gene for row in donor_rows), 3)

    @local_integration
    def test_cache_contains_one_fit_and_contrast_per_population(self):
        cache = RESULTS / "cache"
        self.assertGreaterEqual(len(list(cache.glob("model-normal-*.rds"))), 1)
        self.assertGreaterEqual(len(list(cache.glob("model-keloid-*.rds"))), 1)
        self.assertGreaterEqual(len(list(cache.glob("contrast-normal-*.rds"))), 1)
        self.assertGreaterEqual(len(list(cache.glob("contrast-keloid-*.rds"))), 1)


if __name__ == "__main__":
    unittest.main()
