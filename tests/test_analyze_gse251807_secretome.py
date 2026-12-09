import csv
import tempfile
import unittest
from pathlib import Path

from scripts.analyze_gse251807_secretome import GENES, summarize


class GSE251807SecretomeTests(unittest.TestCase):
    def test_batch_matched_descriptive_ratios_and_aliases(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            soft = root / "family.soft"
            soft.write_text(
                "^SAMPLE = GSM1\n!Sample_title = DMEM_1\n"
                "!Sample_characteristics_ch1 = cell type: normal human dermal fibroblasts\n"
                "!Sample_characteristics_ch1 = treatment: NHDFs incubated with DMEM (controls)\n"
                "!Sample_characteristics_ch1 = batch: 1\n"
                "^SAMPLE = GSM2\n!Sample_title = EV_1\n"
                "!Sample_characteristics_ch1 = cell type: normal human dermal fibroblasts\n"
                "!Sample_characteristics_ch1 = treatment: NHDFs exposed to small extracellular vesicles\n"
                "!Sample_characteristics_ch1 = batch: 1\n"
                "^SAMPLE = GSM3\n!Sample_title = NEXO_1\n"
                "!Sample_characteristics_ch1 = cell type: normal human dermal fibroblasts\n"
                "!Sample_characteristics_ch1 = treatment: NHDFs exposed to non small extracellular vesicles\n"
                "!Sample_characteristics_ch1 = batch: 1\n"
            )
            matrix = root / "counts.csv"
            with matrix.open("w", newline="") as handle:
                writer = csv.writer(handle)
                writer.writerow(["", "DMEM_1", "EV_1", "NEXO_1"])
                for gene_id in GENES.values():
                    writer.writerow([gene_id, 10, 20, 5])
            result = summarize(soft, matrix)
            self.assertEqual(result["sample_count"], 3)
            self.assertEqual(result["batch_treatment_n"]["1"], {"DMEM": 1, "NsEV": 1, "sEV": 1})
            self.assertEqual(result["genes"]["COL5A1"]["1"]["sEV"]["ratio_of_means"], 2)
            self.assertEqual(result["genes"]["COL5A2"]["1"]["NsEV"]["ratio_of_means"], 0.5)

    def test_fails_when_a_matrix_sample_is_unmapped(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            soft = root / "family.soft"
            soft.write_text(
                "^SAMPLE = GSM1\n!Sample_title = DMEM_1\n"
                "!Sample_characteristics_ch1 = cell type: normal human dermal fibroblasts\n"
                "!Sample_characteristics_ch1 = treatment: NHDFs incubated with DMEM (controls)\n"
                "!Sample_characteristics_ch1 = batch: 1\n"
            )
            matrix = root / "counts.csv"
            with matrix.open("w", newline="") as handle:
                writer = csv.writer(handle)
                writer.writerow(["", "UNKNOWN_1"])
                writer.writerow([GENES["COL5A1"], 1])
            with self.assertRaisesRegex(ValueError, "Unrecognized GEO sample title"):
                summarize(soft, matrix)

    def test_rejects_duplicate_matrix_mapping(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            soft = root / "family.soft"
            sample = (
                "!Sample_characteristics_ch1 = cell type: normal human dermal fibroblasts\n"
                "!Sample_characteristics_ch1 = batch: 1\n"
            )
            soft.write_text(
                "^SAMPLE = GSM1\n!Sample_title = DMEM_1\n"
                "!Sample_characteristics_ch1 = treatment: NHDFs incubated with DMEM (controls)\n"
                + sample
                + "^SAMPLE = GSM2\n!Sample_title = EV_1\n"
                "!Sample_characteristics_ch1 = treatment: NHDFs exposed to small extracellular vesicles\n"
                + sample
            )
            matrix = root / "counts.csv"
            with matrix.open("w", newline="") as handle:
                writer = csv.writer(handle)
                writer.writerow(["", "DMEM_1", "DMEM_1"])
                for gene_id in GENES.values():
                    writer.writerow([gene_id, 10, 10])
            with self.assertRaisesRegex(ValueError, "Multiple matrix columns map"):
                summarize(soft, matrix)


if __name__ == "__main__":
    unittest.main()
