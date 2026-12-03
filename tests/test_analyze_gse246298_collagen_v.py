import gzip
import tempfile
import unittest
from pathlib import Path

from scripts.analyze_gse246298_collagen_v import (
    median_ratio_size_factors,
    read_expression,
    summarize,
)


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

    def test_median_ratio_size_factors_preserve_sample_scale(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "counts.tsv.gz"
            samples = [f"sample-{i}" for i in range(1, 10)]
            with gzip.open(path, "wt") as output:
                output.write("\t" + "\t".join(samples) + "\n")
                for gene, multiplier in (("g1", 1), ("g2", 2), ("g3", 3)):
                    output.write(gene + "\t" + "\t".join(str(multiplier * i) for i in range(1, 10)) + "\n")
            observed_samples, factors, positive_genes = median_ratio_size_factors(path)
            self.assertEqual(observed_samples, samples)
            self.assertEqual(positive_genes, 3)
            self.assertAlmostEqual(factors[0] / factors[1], 0.5)


if __name__ == "__main__":
    unittest.main()
