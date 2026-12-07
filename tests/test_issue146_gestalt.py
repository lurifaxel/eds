import csv
import gzip
import tempfile
import unittest
from pathlib import Path

from scripts.extract_issue146_gestalt import _column_number, _parse_sample_matrix, _validate_crosswalk


class Issue146ExtractorTests(unittest.TestCase):
    def test_excel_column_number(self):
        self.assertEqual(_column_number("A1"), 1)
        self.assertEqual(_column_number("Z14"), 26)
        self.assertEqual(_column_number("AA1"), 27)
        self.assertEqual(_column_number("MUP83"), 9350)

    def test_parse_geo_donors(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "matrix.txt.gz"
            with gzip.open(path, "wt", newline="") as handle:
                writer = csv.writer(handle, delimiter="\t")
                writer.writerow(["!Sample_title"] + [f"SKIN_AGE{22+i}_{'M' if i%2 else 'F'}_GR1_Gt{i+1:03d}" for i in range(82)])
                writer.writerow(["!Sample_geo_accession"] + [f"GSM{i+1}" for i in range(82)])
            samples = _parse_sample_matrix(path)
        self.assertEqual(len(samples), 82)
        self.assertEqual(samples[0]["donor_id"], "GT001")
        self.assertEqual(samples[-1]["donor_id"], "GT082")

    def test_validate_crosswalk_requires_matching_age(self):
        samples = [
            {"sample_accession": f"GSM{i+1}", "sample_title": f"sample-{i+1}",
             "donor_id": f"GT{i+1:03d}", "age": str(22+i), "sex": "M" if i % 2 else "F",
             "geo_group_label": "1"}
            for i in range(82)
        ]
        values = [
            {"gene_symbol": "COL5A1", "protein_id": "CO5A1_HUMAN", "donor_id": f"GT{i+1:03d}",
             "age": str(22+i), "sex_code": "1" if i % 2 else "0", "race_code": "1", "bmi": "24"}
            for i in range(82)
        ]
        self.assertEqual(len(_validate_crosswalk(samples, values)), 82)
        values[0]["age"] = "99"
        with self.assertRaisesRegex(ValueError, "Age mismatch"):
            _validate_crosswalk(samples, values)


if __name__ == "__main__":
    unittest.main()
