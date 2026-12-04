import json
import tempfile
import unittest
from pathlib import Path

import numpy as np

from scripts.statistical_gse167128_decoder import (
    apply_rank_lookup,
    apply_ridge,
    fit_rank_lookup,
    fit_ridge,
    fit_train_only_artifacts,
    load_artifact,
    parse_signed_tokens,
    reconstruct_from_tokens,
    token_features,
)


class StatisticalDecoderTests(unittest.TestCase):
    def test_fit_functions_reproduce_expected_training_statistics(self):
        features = np.array([[1, 0], [1, 0], [0, 0], [0, 1]], dtype=np.float32)
        targets = np.array([2, -4, 3, -1], dtype=np.float32)
        table, fallback = fit_rank_lookup(features, targets)
        np.testing.assert_allclose(apply_rank_lookup(features, table, fallback), [3, 3, -3, -1])
        state = fit_ridge(features, np.ones(4), targets)
        x = np.column_stack((features, np.ones(4))).astype(np.float64)
        mean = x.mean(axis=0)
        scale = x.std(axis=0)
        scale[scale == 0] = 1.0
        design = np.column_stack((np.ones(len(x)), (x - mean) / scale))
        penalty = np.eye(design.shape[1]) * 10.0
        penalty[0, 0] = 0.0
        reference_coefficients = np.linalg.solve(design.T @ design + penalty, design.T @ targets.astype(np.float64))
        for observed, expected in zip(state, (mean, scale, reference_coefficients)):
            np.testing.assert_allclose(observed, expected, rtol=0, atol=1e-12)
        np.testing.assert_allclose(
            apply_ridge(features, np.ones(4), state),
            (design @ reference_coefficients).astype(np.float32),
            rtol=0,
            atol=1e-7,
        )

    def test_parser_uses_filtered_order_ranks_and_reports_duplicates(self):
        parsed = parse_signed_tokens("+a -B +A +NOT_A_GENE +", ["A", "B"])
        self.assertEqual([x["gene"] for x in parsed["up"]], ["A", "A"])
        self.assertEqual([x["gene"] for x in parsed["down"]], ["B"])
        self.assertEqual(parsed["unknown"], ["+NOT_A_GENE"])
        self.assertEqual(parsed["malformed"], ["+"])
        self.assertEqual(parsed["duplicates"], ["+A"])
        features, indices = token_features(parsed)
        self.assertEqual(features[:, 1].tolist(), [0.0, 1.0, 0.0])
        self.assertEqual(features[:, 2].tolist(), [2.0, 2.0, 2.0])
        self.assertEqual(indices.tolist(), [0, 0, 1])

    def test_truncated_smoke_output_keeps_absent_collagen_unknown(self):
        genes = np.array(["COL5A1", "COL5A2", "A", "B"])
        artifact = {
            "genes": genes,
            "mean_delta_global": np.zeros(4, dtype=np.float32),
            "rank_direction": np.array([0, 1]),
            "rank_zero_based": np.array([0, 0]),
            "rank_absolute_effect": np.array([0.2, 0.3]),
            "rank_fallback": np.array([0.2, 0.3]),
            "ridge_feature_mean": np.zeros(13),
            "ridge_feature_scale": np.ones(13),
            "ridge_coefficients": np.zeros(14),
        }
        response = "+A -B"
        result = reconstruct_from_tokens(response, np.ones(4), artifact, "rank_to_effect", truncated=True)
        self.assertEqual(result["collagen_v"]["COL5A1"]["status"], "unknown_due_to_truncation")
        self.assertEqual(result["collagen_v"]["COL5A2"]["status"], "unknown_due_to_truncation")
        self.assertTrue(np.all(result["predicted_expression"] >= 0))
        empty = reconstruct_from_tokens("", np.ones(4), artifact, "ridge", truncated=False)
        self.assertEqual(empty["collagen_v"]["COL5A1"]["status"], "baseline_only_no_residual_token")
        with self.assertRaises(TypeError):
            reconstruct_from_tokens("", np.ones(4), artifact, "ridge")

    def test_recorded_cellgemma_smoke_tokens_parse_without_model_loading(self):
        import json

        smoke_path = Path(__file__).parents[1] / "research/cellgemma-smoke-result.json"
        smoke = json.loads(smoke_path.read_text())
        parsed = parse_signed_tokens(smoke["response"], ["COL5A1", "COL5A2", "HSP90B1", "MDM2"])
        self.assertEqual(len(parsed["up"]), 1)
        self.assertEqual(len(parsed["down"]), 1)
        self.assertEqual(parsed["unknown"], [
            token for token in smoke["signed_tokens"] if token[1:].upper() not in {"COL5A1", "COL5A2", "HSP90B1", "MDM2"}
        ])

    def test_artifact_fits_locked_train_only_and_reuses_matching_artifact(self):
        with tempfile.TemporaryDirectory() as directory:
            data_path = Path(directory) / "input.npz"
            output_path = Path(directory) / "decoder.npz"
            np.savez_compressed(
                data_path,
                genes=np.array(["COL5A1", "COL5A2"]),
                condition_splits=np.array(["train", "test"]),
                instance_condition_indices=np.array([0, 0, 1]),
                features=np.array([[1, 0] + [0] * 10, [0, 0] + [0] * 10, [1, 0] + [0] * 10], dtype=np.float32),
                instance_baselines=np.array([1.0, 1.0, 1.0]),
                instance_target_deltas=np.array([2.0, -2.0, 1000.0]),
                mean_delta_global=np.array([0.1, 0.2], dtype=np.float32),
            )
            metadata = fit_train_only_artifacts(data_path, output_path)
            artifact = load_artifact(output_path)
            self.assertEqual(metadata["training_instance_count"], 2)
            self.assertNotEqual(float(artifact["rank_fallback"][1]), 1000.0)
            reused = fit_train_only_artifacts(data_path, output_path)
            self.assertTrue(reused["reused_existing_artifact"])
            saved = json.loads(output_path.with_suffix(".json").read_text())
            self.assertEqual(saved["split_policy"], metadata["split_policy"])
            sidecar_path = data_path.with_suffix(".json")
            sidecar_path.write_text(json.dumps({"output_npz_sha256": metadata["preprocessing_sha256"], "note": "updated"}))
            refreshed = fit_train_only_artifacts(data_path, output_path)
            self.assertNotIn("reused_existing_artifact", refreshed)
            self.assertNotEqual(refreshed["preprocessing_metadata_sha256"], metadata["preprocessing_metadata_sha256"])


if __name__ == "__main__":
    unittest.main()
