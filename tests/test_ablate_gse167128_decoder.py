import importlib.util
import unittest

for dependency in ['torch', 'numpy']:
    if importlib.util.find_spec(dependency) is None:
        raise unittest.SkipTest(f"Optional dependency {dependency} is required")


import numpy as np
import torch

from scripts.ablate_gse167128_decoder import (
    PANEL,
    checkpoint_matches_provenance,
    profile_results,
    retain_train_validation_rows,
    weighted_mse,
)


class DecoderAblationTests(unittest.TestCase):
    def test_checkpoint_resume_requires_matching_model_and_runtime_provenance(self):
        expected = {
            "model_code_sha256": "model-v1",
            "torch_version": str(torch.__version__),
            "python_version": "3.14.5",
        }
        self.assertTrue(checkpoint_matches_provenance({"checkpoint_provenance": expected}, expected))
        changed_model = {**expected, "model_code_sha256": "model-v2"}
        self.assertFalse(checkpoint_matches_provenance({"checkpoint_provenance": expected}, changed_model))
        changed_runtime = {**expected, "torch_version": "2.16.0"}
        self.assertFalse(checkpoint_matches_provenance({"checkpoint_provenance": expected}, changed_runtime))

    def test_asymmetric_loss_preserves_reference_weighting_and_symmetric_control(self):
        predicted = torch.tensor([2.0, 2.0])
        target = torch.tensor([1.0, 3.0])

        self.assertAlmostEqual(float(weighted_mse(predicted, target, 50.0)), 25.5)
        self.assertAlmostEqual(float(weighted_mse(predicted, target, 1.0)), 1.0)

    def test_profile_evaluation_returns_validation_conditions_only(self):
        genes = list(PANEL) + ["COL5A1", "COL5A2"]
        zeros = np.zeros((3, len(genes)), dtype=np.float32)
        treatment = zeros.copy()
        treatment[1] = 0.1
        treatment[2] = 999.0
        data = {
            "treatment_profiles": treatment,
            "control_profiles": zeros,
            "condition_baselines": zeros,
        }

        rows = profile_results(
            data,
            zeros,
            "decoder",
            ["train", "validation", "test"],
            [("run", "train"), ("run", "validation"), ("run", "test")],
            genes,
        )

        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["condition"], "validation")
        self.assertAlmostEqual(rows[0]["delta_rmse"], 0.1)

    def test_partition_filter_excludes_test_conditions_and_instances(self):
        conditions, instances, remapped = retain_train_validation_rows(
            ["train", "validation", "test"], np.asarray([0, 1, 2, 2])
        )

        self.assertEqual(conditions.tolist(), [0, 1])
        self.assertEqual(instances.tolist(), [True, True, False, False])
        self.assertEqual(remapped.tolist(), [0, 1])


if __name__ == "__main__":
    unittest.main()
