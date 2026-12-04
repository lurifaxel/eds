import csv
import gzip
from pathlib import Path
import tempfile
import unittest

from scripts.audit_independent_fibroblast_datasets import (
    audit_counts,
    compact_sample_records,
    map_geo_samples,
    parse_series_matrix,
    retrieval_timestamp,
)


class IndependentFibroblastAuditTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def test_matrix_sample_metadata_are_joined_by_column(self):
        path = self.root / "matrix.gz"
        with gzip.open(path, "wt", newline="") as output:
            output.write('!Sample_geo_accession\t"GSM1"\t"GSM2"\n')
            output.write('!Sample_title\t"control"\t"treated"\n')
            output.write('!Sample_status\t"Public"\t"Public"\n')
            output.write('!Sample_characteristics_ch1\t"treatment: vehicle"\t"treatment: drug"\n')
            output.write('!Sample_characteristics_ch1\t"dose: 0"\t"dose: 1 uM"\n')
        records = parse_series_matrix(path)
        self.assertEqual(records["GSM1"]["title"], "control")
        self.assertEqual(records["GSM2"]["title"], "treated")
        self.assertEqual(records["GSM2"]["characteristics_ch1#2"], "dose: 1 uM")
        compact = compact_sample_records(records)
        self.assertEqual(compact["GSM2"]["characteristics_ch1#2"], "dose: 1 uM")
        self.assertNotIn("status", compact["GSM2"])

    def test_counts_report_direct_targets_and_empty_sample_columns(self):
        path = self.root / "counts.gz"
        with gzip.open(path, "wt", newline="") as output:
            writer = csv.writer(output)
            writer.writerow(["gene", "symbol", "control", "treated"])
            writer.writerow(["id1", "COL5A1", "4", ""])
            writer.writerow(["id2", "COL5A2", "8", "2"])
        result = audit_counts(path, ",", "symbol", {"COL5A1": "COL5A1", "COL5A2": "COL5A2"})
        self.assertEqual(result["gene_rows"], 2)
        self.assertEqual(result["target_rows"]["COL5A1"]["nonempty_sample_count"], 1)
        self.assertEqual(result["samples_with_missing_values"], {"treated": 1})

    def test_geo_titles_map_one_to_one_to_count_columns(self):
        records = {"GSM1": {"title": "17897X1 EPHB2-WT-1"}, "GSM2": {"title": "17897X2 EPHB2-WT-2"}}
        self.assertEqual(map_geo_samples(records, ["17897X1", "17897X2"], title_prefix=True),
                         {"GSM1": "17897X1", "GSM2": "17897X2"})
        with self.assertRaisesRegex(ValueError, "no count-matrix column"):
            map_geo_samples(records, ["17897X1", "other"], title_prefix=True)

    def test_changed_content_gets_current_retrieval_time(self):
        previous = {"sha256": "old-hash", "retrieved_utc": "2000-01-01T00:00:00Z"}
        self.assertEqual(retrieval_timestamp(previous, "old-hash", "2026-12-04T06:00:00Z"),
                         "2000-01-01T00:00:00Z")
        self.assertEqual(retrieval_timestamp(previous, "new-hash", "2026-12-04T06:00:00Z"),
                         "2026-12-04T06:00:00Z")


if __name__ == "__main__":
    unittest.main()
