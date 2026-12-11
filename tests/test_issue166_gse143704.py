import csv
import gzip
import tempfile
import unittest
from pathlib import Path

from scripts.analyze_issue166_gse143704 import summarize


class GSE143704SummaryTests(unittest.TestCase):
    def test_summarizes_fixed_targets_by_donor_and_source_state(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            metadata = root / "metadata.tsv.gz"
            raw = root / "raw.tsv.gz"
            output = root / "derived"
            cells = ["c1", "c2", "c3", "c4"]

            with gzip.open(metadata, "wt", newline="") as handle:
                writer = csv.writer(handle, delimiter="\t")
                writer.writerow(["", "sampleID", "nFeature_RNA", "nCount_RNA", "percent_mito", "cell_annotation", "10x_chemistry"])
                writer.writerow(["c1", "d1", 1400, 1000, 0.02, "PAX7+ DLK1+ MuSCs and progenitors", "V2"])
                writer.writerow(["c2", "d1", 1500, 1000, 0.02, "PAX7+ DLK1+ MuSCs and progenitors", "V2"])
                writer.writerow(["c3", "d2", 1300, 2000, 0.02, "PAX7+ DLK1+ MuSCs and progenitors", "V3"])
                writer.writerow(["c4", "d2", 1300, 2000, 0.02, "PAX7low MYF5+ MuSCs and progenitors", "V3"])

            with gzip.open(raw, "wt", newline="") as handle:
                writer = csv.writer(handle, delimiter="\t")
                writer.writerow([""] + cells)
                writer.writerow(["CALCR", 1, 0, 0, 2])
                writer.writerow(["COL5A1", 0, 1, 2, 0])
                writer.writerow(["COL5A2", 3, 0, 1, 0])
                writer.writerow(["PAX7", 2, 2, 1, 1])
                writer.writerow(["MYF5", 0, 0, 1, 3])
                writer.writerow(["DLK1", 1, 0, 1, 0])

            donor_path, summary_path = summarize(metadata, raw, output)
            with donor_path.open(newline="") as handle:
                donor_rows = list(csv.DictReader(handle, delimiter="\t"))
            with summary_path.open(newline="") as handle:
                summary_rows = list(csv.DictReader(handle, delimiter="\t"))

            d1 = next(row for row in donor_rows if row["state"].startswith("PAX7+") and row["donor"] == "d1")
            self.assertEqual(d1["CALCR_counts"], "1")
            self.assertEqual(d1["CALCR_detected_cells"], "1")
            self.assertEqual(float(d1["CALCR_CPM"]), 500.0)
            q_state = next(row for row in summary_rows if row["state"].startswith("PAX7+"))
            self.assertEqual(q_state["donors_with_cells"], "2")
            self.assertEqual(q_state["CALCR_donors_detected"], "1")

    def test_rejects_mismatched_metadata_cells(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            metadata = root / "metadata.tsv.gz"
            raw = root / "raw.tsv.gz"
            with gzip.open(metadata, "wt") as handle:
                handle.write("\tsampleID\tnFeature_RNA\tnCount_RNA\tpercent_mito\tcell_annotation\t10x_chemistry\n")
                handle.write("c1\td1\t1000\t100\t0.01\tPAX7+ DLK1+ MuSCs and progenitors\tV2\n")
            with gzip.open(raw, "wt") as handle:
                handle.write("\tc2\nCALCR\t1\nCOL5A1\t1\nCOL5A2\t1\n")
            with self.assertRaisesRegex(ValueError, "do not match metadata"):
                summarize(metadata, raw, root / "out")


if __name__ == "__main__":
    unittest.main()
