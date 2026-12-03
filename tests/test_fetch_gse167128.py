import csv
import gzip
from pathlib import Path
import tempfile
import unittest

from scripts.fetch_gse167128 import sha256_file, validate_files, write_analysis_counts


class FetchGSE167128Tests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.metadata = self.root / "metadata.tsv.gz"
        self.counts = self.root / "counts.csv.gz"

    def tearDown(self):
        self.temp.cleanup()

    def write_metadata(self, rows):
        with gzip.open(self.metadata, "wt", encoding="latin1", newline="") as output:
            writer = csv.DictWriter(
                output,
                fieldnames=["sampleID_demultiplexed", "cellType", "condition", "experiment", "totalCounts"],
                delimiter="\t",
            )
            writer.writeheader()
            writer.writerows(rows)

    def write_counts(self, header, rows):
        with gzip.open(self.counts, "wt", encoding="utf-8", newline="") as output:
            writer = csv.writer(output)
            writer.writerow(header)
            writer.writerows(rows)

    def test_validates_matching_integer_count_matrix(self):
        samples = ["runA_pool1_Tag01", "runA_pool1_Tag02"]
        rows = [
            {"sampleID_demultiplexed": sample, "cellType": "GM00942", "condition": "DMSOonly-control",
             "experiment": "runA", "totalCounts": "1000000"}
            for sample in samples
        ]
        self.write_metadata(rows)
        self.write_counts(["gene_id_ENSEMBL", *samples], [["ENSG00000130635", "1", "0"]])
        self.assertEqual(validate_files(self.metadata, self.counts),
                         {"samples": 2, "genes": 1, "repaired_split_rows": 0})

    def test_rejects_mismatched_sample_identifiers(self):
        self.write_metadata([{"sampleID_demultiplexed": "s1", "cellType": "GM00942", "condition": "DMSOonly-control",
                              "experiment": "runA", "totalCounts": "1000000"}])
        self.write_counts(["gene_id_ENSEMBL", "other"], [["ENSG00000130635", "1"]])
        with self.assertRaisesRegex(ValueError, "sample identifiers do not match"):
            validate_files(self.metadata, self.counts)

    def test_rejects_duplicate_gene_identifiers(self):
        self.write_metadata([{"sampleID_demultiplexed": "s1", "cellType": "GM00942", "condition": "DMSOonly-control",
                              "experiment": "runA", "totalCounts": "1000000"}])
        self.write_counts(["gene_id_ENSEMBL", "s1"], [["g1", "1"], ["g1", "2"]])
        with self.assertRaisesRegex(ValueError, "duplicated gene identifier"):
            validate_files(self.metadata, self.counts)

    def test_rejects_non_integer_counts(self):
        self.write_metadata([{"sampleID_demultiplexed": "s1", "cellType": "GM00942", "condition": "DMSOonly-control",
                              "experiment": "runA", "totalCounts": "1000000"}])
        self.write_counts(["gene_id_ENSEMBL", "s1"], [["g1", "1.5"]])
        with self.assertRaisesRegex(ValueError, "non-integer"):
            validate_files(self.metadata, self.counts)

    def test_repairs_a_split_physical_count_row(self):
        self.write_metadata([{"sampleID_demultiplexed": "s1", "cellType": "GM00942", "condition": "DMSOonly-control",
                              "experiment": "runA", "totalCounts": "1000000"}])
        with gzip.open(self.counts, "wt", encoding="utf-8", newline="") as output:
            output.write("gene_id_ENSEMBL,s1\ng1\n,0\n")
        self.assertEqual(validate_files(self.metadata, self.counts),
                         {"samples": 1, "genes": 1, "repaired_split_rows": 1})

    def test_analysis_matrix_is_deterministic(self):
        self.write_counts(["gene_id_ENSEMBL", "s1"], [["g1", "3"]])
        first = self.root / "first.csv.gz"
        second = self.root / "second.csv.gz"
        write_analysis_counts(self.counts, first)
        write_analysis_counts(self.counts, second)
        self.assertEqual(sha256_file(first), sha256_file(second))


if __name__ == "__main__":
    unittest.main()
