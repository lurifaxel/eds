import io
import math
import unittest

from scripts.summarize_gse320602 import summarize


class GSE320602SummaryTests(unittest.TestCase):
    def test_pairs_by_sample_label_and_computes_collagen_difference(self):
        labels = [
            f"{tissue}_FB{line}_replicate_{replicate}"
            for tissue, line in (("Dermal", 1), ("Dermal", 2), ("Dermal", 3),
                                 ("Oral", 1), ("Oral", 2), ("Oral", 3),
                                 ("Lung", 1), ("Lung", 2), ("Lung", 3))
            for replicate in (1, 2)
        ]
        labels[0], labels[1] = labels[1], labels[0]
        rows = [
            ("ENSG00000130635_COL5A1", [10 + index for index in range(18)]),
            ("ENSG00000204262_COL5A2", [20 + index for index in range(18)]),
            ("GENE_A", [5, 2] * 9),
            ("GENE_B", [2, 5] * 9),
        ]
        text = "geneID\t" + "\t".join(labels) + "\n"
        text += "".join(gene + "\t" + "\t".join(map(str, counts)) + "\n" for gene, counts in rows)

        correlations, differences = summarize(io.StringIO(text), expected_rows=4)

        self.assertEqual(len(correlations), 9)
        self.assertEqual(set(differences), {
            f"{symbol} {tissue} FB{line}"
            for symbol in ("COL5A1", "COL5A2")
            for tissue, line in (("Dermal", 1), ("Dermal", 2), ("Dermal", 3),
                                 ("Oral", 1), ("Oral", 2), ("Oral", 3),
                                 ("Lung", 1), ("Lung", 2), ("Lung", 3))
        })
        col5a1_counts = rows[0][1]
        sample_totals = [sum(row[1][index] for row in rows) for index in range(18)]
        expected = math.log2(col5a1_counts[0] * 1_000_000 / sample_totals[0] + 0.5)
        expected -= math.log2(col5a1_counts[1] * 1_000_000 / sample_totals[1] + 0.5)
        self.assertAlmostEqual(differences["COL5A1 Dermal FB1"], expected)

    def test_rejects_unexpected_gene_row_count(self):
        labels = [
            f"{tissue}_FB{line}_replicate_{replicate}"
            for tissue, line in (("Dermal", 1), ("Dermal", 2), ("Dermal", 3),
                                 ("Oral", 1), ("Oral", 2), ("Oral", 3),
                                 ("Lung", 1), ("Lung", 2), ("Lung", 3))
            for replicate in (1, 2)
        ]
        text = "geneID\t" + "\t".join(labels) + "\n"
        with self.assertRaisesRegex(ValueError, "Expected 62,754 gene rows"):
            summarize(io.StringIO(text))


if __name__ == "__main__":
    unittest.main()
