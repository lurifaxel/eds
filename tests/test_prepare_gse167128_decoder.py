import unittest

from scripts.prepare_gse167128_decoder import condition_instances


class DecoderPreparationTests(unittest.TestCase):
    def test_oracle_features_use_directional_order_and_global_mean_task(self):
        rows = [
            {"run": "r1", "condition": "c1", "gene_id": "g1", "gene_symbol": "A"},
            {"run": "r1", "condition": "c1", "gene_id": "g2", "gene_symbol": "B"},
            {"run": "r1", "condition": "c1", "gene_id": "g3", "gene_symbol": "C"},
        ]
        keys = [("r1", "c1")]
        residuals = [[0.5, -0.3, 0.0]]
        baselines = [[2.0, 3.0, 4.0]]
        result = condition_instances(rows, keys, residuals, baselines, {"A": 0, "B": 1, "C": 2})
        features, controls, targets, genes, conditions, counts = result
        self.assertEqual(len(features), 2)
        self.assertEqual(features[0], [1.0, 0.0, 1.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0])
        self.assertEqual(features[1], [0.0, 0.0, 1.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0])
        self.assertEqual(controls, [2.0, 3.0])
        self.assertEqual(targets, [0.5, -0.3])
        self.assertEqual(genes, [0, 1])
        self.assertEqual(conditions, [0, 0])
        self.assertEqual(counts[keys[0]], 2)


if __name__ == "__main__":
    unittest.main()
