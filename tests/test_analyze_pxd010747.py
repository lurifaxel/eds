import io
import unittest

from scripts.analyze_pxd010747 import summarize


class PXD010747SummaryTests(unittest.TestCase):
    def setUp(self):
        samples = [
            f"NC_{condition}_{biological}_{technical}"
            for condition in ("CONTROL", "PDGF", "DTT", "PDGF_DTT")
            for biological in (1, 2, 3)
            for technical in ("A", "B", "C")
        ]
        rows = [
            ("P20908", True),
            ("P05997", True),
            ("BACKGROUND", True),
            ("[ RT-Cal protein ]", True),
            ("EXCLUDED", False),
        ]
        header = ["Row", "Peak Name", "Use", *samples]
        text = ",".join(header) + "\n"
        for index, (accession, use) in enumerate(rows):
            values = []
            for sample in samples:
                condition = sample.removeprefix("NC_").rsplit("_", 2)[0]
                multiplier = {"CONTROL": 1, "PDGF": 1.5, "DTT": 0.5, "PDGF_DTT": 0.75}[condition]
                if accession == "P20908":
                    value = 10 * multiplier
                elif accession == "P05997":
                    value = 20 * multiplier
                elif accession == "BACKGROUND":
                    value = 100 - 30 * multiplier
                elif accession == "[ RT-Cal protein ]":
                    value = 10
                else:
                    value = 900
                values.append(str(value))
            text += ",".join([str(index), accession, str(use).upper(), *values]) + "\n"
        self.data = text

    def test_normalizes_and_averages_technical_runs_within_culture(self):
        abundance, fold_change, metadata = summarize(io.StringIO(self.data))

        self.assertAlmostEqual(fold_change["COL5A1"]["PDGF"], 1.5)
        self.assertAlmostEqual(fold_change["COL5A1"]["DTT"], 0.5)
        self.assertAlmostEqual(fold_change["COL5A2"]["PDGF_DTT"], 0.75)
        self.assertEqual(len(abundance["COL5A1"]["CONTROL"]), 3)
        self.assertAlmostEqual(metadata["included_total_min"], metadata["included_total_max"])
        self.assertAlmostEqual(metadata["rt_cal_fraction_min"], 10 / 110)

    def test_rejects_missing_sample_columns(self):
        with self.assertRaisesRegex(ValueError, "Expected 36 samples"):
            summarize(io.StringIO("Row,Peak Name,Use\n"))


if __name__ == "__main__":
    unittest.main()
