import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from analyze_issue_147_gse185129 import EXPECTED_LIBRARIES, TARGETS, summarize


class Issue147SummaryTests(unittest.TestCase):
    def test_uses_matched_scramble_per_donor_and_keeps_sirnas_separate(self):
        samples = {
            gsm: {"donor": donor, "condition": condition}
            for gsm, (donor, condition) in EXPECTED_LIBRARIES.items()
        }
        values = {}
        for gsm, (donor, condition) in EXPECTED_LIBRARIES.items():
            base = float(donor * 10)
            shift = {
                "untreated": 0.25,
                "siScramble": 0.0,
                "siNrf2_1": -1.0,
                "siNrf2_2": 2.0,
                "siNrf2_3": 9.0,
            }[condition]
            values[gsm] = {
                symbol: {"value": base + shift, "raw": str(base + shift), "id": gene_id}
                for symbol, gene_id in TARGETS.items()
            }

        result = summarize(samples, values)
        for symbol in TARGETS:
            first = result[symbol]["contrasts_vs_matched_siScramble"]["siNrf2_1"]
            second = result[symbol]["contrasts_vs_matched_siScramble"]["siNrf2_2"]
            self.assertEqual(first["mean_paired_difference_submitted_scale"], -1.0)
            self.assertEqual(second["mean_paired_difference_submitted_scale"], 2.0)
            self.assertEqual(first["direction_concordance"], 0)
            self.assertEqual(second["direction_concordance"], 3)
            self.assertEqual(len(first["donor_effects"]), 3)
            self.assertEqual(first["donor_effects"][0]["control_gsm"], "GSM5606845")
            self.assertEqual(first["donor_effects"][1]["control_gsm"], "GSM5606850")
            self.assertEqual(first["donor_effects"][2]["control_gsm"], "GSM5606855")


if __name__ == "__main__":
    unittest.main()
