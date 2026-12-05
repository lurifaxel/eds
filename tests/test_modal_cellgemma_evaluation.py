import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

try:
    import numpy as np
except ImportError:
    np = None

from scripts.run_gse167128_cellgemma_modal import (
    CAPS,
    MODEL_ID,
    MODEL_REVISION,
    PROMPT_CASES,
    case_filename,
    load_frozen_prompts,
    sha256_text,
)


ROOT = Path(__file__).resolve().parents[1]


def write_json(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")


@unittest.skipIf(np is None, "Install NumPy to run the synthetic numerical regression")
class ModalCellGemmaEvaluationTests(unittest.TestCase):
    def test_documented_cli_writes_both_evaluations_and_null_correlation_difference(self):
        prompts = load_frozen_prompts()
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            run_dir = root / "modal-run"
            write_json(run_dir / "run_manifest.json", {
                "status": "generation_complete",
                "run_id": "synthetic-regression",
                "model_id": MODEL_ID,
                "model_revision": MODEL_REVISION,
            })
            for cap in CAPS:
                outputs = []
                for prompt in prompts:
                    response = "+COL5A1 -COL5A2"
                    record = {
                        "case_id": prompt["case_id"],
                        "prompt_sha256": prompt["prompt_sha256"],
                        "response": response,
                        "response_sha256": sha256_text(response),
                        "max_new_tokens": cap,
                        "generated_tokens": 2,
                        "truncated": False,
                        "generation_seconds": 0.1,
                    }
                    outputs.append(record)
                    write_json(run_dir / f"cap_{cap}" / case_filename(prompt["case_id"]), record)
                write_json(run_dir / f"cap_{cap}" / "generation_manifest.json", {
                    "status": "complete",
                    "run_id": "synthetic-regression",
                    "model_id": MODEL_ID,
                    "model_revision": MODEL_REVISION,
                    "max_new_tokens": cap,
                    "outputs": outputs,
                })

            genes = np.asarray(["COL5A1", "COL5A2", "FN1"])
            runs = np.asarray([case.split("/")[0] for case in PROMPT_CASES])
            conditions = np.asarray([case.split("/")[1] for case in PROMPT_CASES])
            preprocessing = root / "preprocessing.npz"
            np.savez_compressed(
                preprocessing,
                genes=genes,
                condition_runs=runs,
                condition_names=conditions,
                treatment_profiles=np.asarray([[1.2, 1.8, 1.6], [0.8, 2.1, 1.4], [1.3, 1.5, 1.8]], dtype=np.float32),
                control_profiles=np.asarray([[1.0, 2.0, 1.5]] * 3, dtype=np.float32),
                mean_delta_global=np.asarray([0.0, 0.0, 0.1], dtype=np.float32),
            )
            decoder = root / "decoder.npz"
            np.savez_compressed(
                decoder,
                genes=genes,
                mean_delta_global=np.asarray([0.0, 0.0, 0.1], dtype=np.float32),
                rank_direction=np.asarray([0, 1], dtype=np.int8),
                rank_zero_based=np.asarray([0, 0], dtype=np.int32),
                rank_absolute_effect=np.asarray([0.1, 0.1], dtype=np.float32),
                rank_fallback=np.asarray([0.1, 0.1], dtype=np.float32),
                ridge_feature_mean=np.zeros(13),
                ridge_feature_scale=np.ones(13),
                ridge_coefficients=np.zeros(14),
            )

            env = os.environ.copy()
            env.pop("PYTHONPATH", None)
            env.pop("EDS_CELLGEMMA_MODAL_APPROVED", None)
            env.pop("MODAL_IS_REMOTE", None)
            result = subprocess.run(
                [sys.executable, "scripts/evaluate_gse167128_cellgemma_modal.py", str(run_dir),
                 "--preprocessing", str(preprocessing), "--decoder", str(decoder)],
                cwd=ROOT,
                env=env,
                text=True,
                capture_output=True,
                check=False,
            )
            self.assertEqual(0, result.returncode, result.stderr)
            comparison = json.loads((run_dir / "local_comparison.json").read_text())
            self.assertEqual("exploratory; no confirmatory inference", comparison["status"])
            self.assertIsNone(comparison["higher_cap_minus_80"]["no_change"]["mean_condition_delta_pearson"])
            for cap in CAPS:
                evaluation = json.loads((run_dir / f"cap_{cap}" / "local_evaluation.json").read_text())
                self.assertEqual(3, len(evaluation["conditions"]))
                self.assertIn("cellgemma_ridge", evaluation["summary"])
                observed = evaluation["conditions"][0]["observed_collagen_v_delta"]
                self.assertEqual({"COL5A1", "COL5A2"}, set(observed))
                self.assertAlmostEqual(0.2, observed["COL5A1"])
                self.assertAlmostEqual(-0.2, observed["COL5A2"])


if __name__ == "__main__":
    unittest.main()
