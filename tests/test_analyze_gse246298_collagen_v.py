import gzip
import tempfile
import unittest
from pathlib import Path

from scripts.analyze_gse246298_collagen_v import read_expression, summarize


class GSE246298CollagenVTests(unittest.TestCase):
    def test_single_gene_rows_are_read_directly(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "counts.tsv.gz"
            with gzip.open(path, "wt") as output:
                output.write("\tSF520-1\tSF520-2\tSF520-3\tSF521-1\tSF521-2\tSF521-3\tSF558-1\tSF558-2\tSF558-3\n")
                output.write("COL5A1\t1\t9\t3\t1\t9\t3\t1\t9\t3\n")
                output.write("COL5A2\t9\t3\t7\t9\t3\t7\t9\t3\t7\n")
            samples, values = read_expression(path, ("COL5A1", "COL5A2"))
            self.assertEqual(len(samples), 9)
            result = summarize(samples, values, values)
            self.assertLess(result["COL5A1"]["fibrosis_azd4547"]["difference_vs_fibrosis_dmso_log2"], 0)
            self.assertGreater(result["COL5A2"]["fibrosis_azd4547"]["difference_vs_fibrosis_dmso_log2"], 0)

    def test_missing_direct_target_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "counts.tsv.gz"
            with gzip.open(path, "wt") as output:
                output.write("\t" + "\t".join(f"sample-{i}" for i in range(9)) + "\n")
                output.write("COL5A1\t" + "\t".join("1" for _ in range(9)) + "\n")
            with self.assertRaisesRegex(ValueError, "Missing direct target rows"):
                read_expression(path, ("COL5A1", "COL5A2"))


if __name__ == "__main__":
    unittest.main()
