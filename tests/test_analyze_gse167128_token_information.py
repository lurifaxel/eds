import unittest

import numpy as np

from scripts.analyze_gse167128_token_information import select_ranked_indices


class TokenInformationTests(unittest.TestCase):
    def test_selects_by_threshold_then_absolute_residual_with_directional_ranks(self):
        residual = np.asarray([0.8, -0.5, 0.3, -0.9, 0.1], dtype=np.float32)
        stats = {
            0: (0.01, 2.0),
            1: (0.04, -1.0),
            2: (0.08, 0.5),
            3: (0.20, -2.0),
            4: (float("nan"), 4.0),
        }
        ids = ["ENSG4", "ENSG3", "ENSG2", "ENSG1", "ENSG0"]

        indices, features = select_ranked_indices(residual, stats, 0.05, None, ids)

        self.assertEqual(indices.tolist(), [0, 1])
        self.assertEqual(features[:, 0].tolist(), [1.0, 0.0])
        self.assertEqual(features[:, 1].tolist(), [0.0, 0.0])
        self.assertEqual(features[:, 2].tolist(), [1.0, 1.0])
        self.assertEqual(features[:, 3].tolist(), [1.0, 1.0])

    def test_gene_cap_applies_across_both_directions_before_directional_ranking(self):
        residual = np.asarray([0.8, -0.5, 0.3, -0.9], dtype=np.float32)
        stats = {i: (0.01, 1.0) for i in range(4)}
        ids = ["ENSG4", "ENSG3", "ENSG2", "ENSG1"]

        indices, features = select_ranked_indices(residual, stats, 0.05, 2, ids)

        self.assertEqual(indices.tolist(), [0, 3])
        self.assertEqual(features[:, 0].tolist(), [1.0, 0.0])
        self.assertEqual(features[:, 2].tolist(), [1.0, 1.0])
        self.assertEqual(features[:, 3].tolist(), [1.0, 1.0])

    def test_empty_significant_list_returns_valid_empty_features(self):
        indices, features = select_ranked_indices(
            np.asarray([0.1], dtype=np.float32), {0: (0.9, 1.0)}, 0.05, None, ["ENSG1"]
        )

        self.assertEqual(indices.size, 0)
        self.assertEqual(features.shape, (0, 12))


if __name__ == "__main__":
    unittest.main()
