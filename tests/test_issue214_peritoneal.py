import unittest

try:
    import numpy as np
    from scipy.sparse import coo_matrix
    from scripts.analyze_gse130888_peritoneum import (
        CONTROLS, FIBRO, MESO, TARGETS, inspect_matrix, summarize,
    )
except ImportError:
    np = None


@unittest.skipIf(np is None, "Install issue 214 numpy and scipy dependencies")
class PeritonealTests(unittest.TestCase):
    def fixture(self):
        names = list(FIBRO + MESO + CONTROLS + TARGETS + ("PTPRC", "PECAM1", "MT-CO1"))
        names += [f"FILL{i}" for i in range(210)]
        values = np.zeros((len(names), 50), dtype=int)
        values[-210:, :] = 1
        for gene in FIBRO:
            values[names.index(gene), :25] = 1
        for gene in MESO:
            values[names.index(gene), 25:] = 1
        for gene in CONTROLS:
            values[names.index(gene), :] = 1
        values[names.index(TARGETS[0]), :25] = 1
        features = [[str(i), name] for i, name in enumerate(names)]
        barcodes = [[str(i)] for i in range(50)]
        return coo_matrix(values), features, barcodes

    def test_groups_and_detection(self):
        result = inspect_matrix(*self.fixture())
        self.assertEqual(result["fibroblast"]["cells"], 25)
        self.assertEqual(result["mesothelial"]["cells"], 25)
        self.assertEqual(result["fibroblast"]["detection"]["COL5A1"], 1)
        self.assertEqual(result["mesothelial"]["detection"]["COL5A1"], 0)
        self.assertEqual(summarize([result] * 3)["fibroblast"]["COL5A1"]["median_interval"], [1, 1])

    def test_reject_duplicate_barcodes(self):
        matrix, features, barcodes = self.fixture()
        barcodes[1] = barcodes[0]
        with self.assertRaisesRegex(ValueError, "Duplicate barcodes"):
            inspect_matrix(matrix, features, barcodes)

    def test_reject_ambiguous_feature(self):
        matrix, features, barcodes = self.fixture()
        features[-1][1] = "COL5A1"
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            inspect_matrix(matrix, features, barcodes)

    def test_reject_inadequate_group(self):
        matrix, features, barcodes = self.fixture()
        matrix = matrix.tolil()
        matrix[0:len(FIBRO), :25] = 0
        with self.assertRaisesRegex(ValueError, "Fewer than 20"):
            inspect_matrix(matrix.tocoo(), features, barcodes)

    def test_reject_noninteger_counts(self):
        matrix, features, barcodes = self.fixture()
        matrix.data = matrix.data.astype(float)
        matrix.data[0] = 0.5
        with self.assertRaisesRegex(ValueError, "not integers"):
            inspect_matrix(matrix, features, barcodes)


if __name__ == "__main__":
    unittest.main()
