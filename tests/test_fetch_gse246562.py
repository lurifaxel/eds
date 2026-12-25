from tests.local_integration import local_integration
import csv
import gzip
import tempfile
import unittest
from pathlib import Path

from scripts.fetch_gse246562 import DATA_DIR, validate


class GSE246562AcquisitionTests(unittest.TestCase):
    @local_integration
    def test_public_inputs_have_verified_pairs_counts_and_direct_targets(self):
        manifest = validate(DATA_DIR)
        self.assertEqual(manifest["sample_count"], 12)
        self.assertEqual(manifest["feature_rows"], 31017)
        self.assertEqual(manifest["unique_ensembl_ids"], 30954)
        self.assertEqual(manifest["duplicated_ensembl_ids"], 58)
        self.assertEqual(manifest["sample_columns"]["N1 8kPa "]["gsm"], "GSM7871595")
        self.assertEqual(manifest["sample_columns"]["K3 214kPa "]["gsm"], "GSM7871606")

    def test_missing_source_files_fail_closed(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaisesRegex(ValueError, "Missing required input"):
                validate(Path(directory))


if __name__ == "__main__":
    unittest.main()
