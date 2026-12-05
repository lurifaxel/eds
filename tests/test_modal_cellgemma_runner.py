import ast
import json
import tempfile
import unittest
from pathlib import Path

from scripts.run_gse167128_cellgemma_modal import (
    CAPS,
    MODEL_REVISION,
    PROMPT_CASES,
    case_filename,
    load_frozen_prompts,
    require_remote_approval,
    sha256_text,
    validate_prompts,
    validate_run_id,
    write_local_outputs,
)


class ModalCellGemmaRunnerTests(unittest.TestCase):
    def test_loads_only_three_matching_frozen_prompts(self):
        prompts = load_frozen_prompts()

        self.assertEqual(list(PROMPT_CASES), [row["case_id"] for row in prompts])
        self.assertEqual({"case_id", "prompt", "prompt_sha256"}, set(prompts[0]))
        self.assertEqual(3, len(prompts))
        for row in prompts:
            self.assertEqual(PROMPT_CASES[row["case_id"]], sha256_text(row["prompt"]))

    def test_rejects_prompt_changes_extra_inputs_and_case_changes(self):
        rows = load_frozen_prompts()
        modified = [dict(row) for row in rows]
        modified[0]["prompt"] += " extra"
        with self.assertRaises(ValueError):
            validate_prompts(modified)

        extra_input = [dict(row) for row in rows]
        extra_input[0]["sample_matrix"] = "forbidden"
        with self.assertRaises(ValueError):
            validate_prompts(extra_input)

        with self.assertRaises(ValueError):
            validate_prompts(rows + [dict(rows[0])])

    def test_remote_execution_requires_explicit_approval(self):
        with self.assertRaises(SystemExit):
            require_remote_approval(False)
        require_remote_approval(True)

    def test_run_id_rejects_path_components(self):
        self.assertEqual("run-1_ok", validate_run_id("run-1_ok"))
        for value in ("../run", "", "has spaces"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                validate_run_id(value)

    def test_writes_separate_generation_manifests_without_scoring(self):
        prompts = load_frozen_prompts()
        result = {
            "status": "generation_complete",
            "run_id": "offline-test",
            "model_id": "google/cellgemma-e4b",
            "model_revision": MODEL_REVISION,
            "caps": {},
        }
        for cap in CAPS:
            outputs = [
                {
                    "case_id": row["case_id"],
                    "prompt_sha256": row["prompt_sha256"],
                    "response": "+GENE",
                    "response_sha256": sha256_text("+GENE"),
                    "max_new_tokens": cap,
                }
                for row in prompts
            ]
            result["caps"][str(cap)] = {
                "status": "complete",
                "max_new_tokens": cap,
                "outputs": outputs,
            }

        with tempfile.TemporaryDirectory() as temp_dir:
            run_dir = write_local_outputs(result, Path(temp_dir))
            for cap in CAPS:
                cap_dir = run_dir / f"cap_{cap}"
                manifest = json.loads((cap_dir / "generation_manifest.json").read_text())
                self.assertEqual(3, len(manifest["outputs"]))
                self.assertTrue((cap_dir / case_filename(prompts[0]["case_id"])).exists())
                self.assertFalse((cap_dir / "local_evaluation.json").exists())
            with self.assertRaises(FileExistsError):
                write_local_outputs(result, Path(temp_dir))

    def test_eval_script_is_local_and_runner_has_hard_execution_gates(self):
        root = Path(__file__).parents[1]
        evaluation = ast.parse((root / "scripts/evaluate_gse167128_cellgemma_modal.py").read_text())
        imported_modules = {
            node.module for node in ast.walk(evaluation) if isinstance(node, ast.ImportFrom)
        }
        self.assertNotIn("modal", imported_modules)
        self.assertIn("scripts.statistical_gse167128_decoder", imported_modules)

        runner_source = (root / "scripts/run_gse167128_cellgemma_modal.py").read_text()
        self.assertIn('gpu="A100-80GB"', runner_source)
        self.assertIn("retries=0", runner_source)
        self.assertIn("timeout=BATCH_BUDGET_SECONDS", runner_source)
        self.assertIn("max_containers=1", runner_source)
        self.assertIn("--confirm-cloud-run", runner_source)


if __name__ == "__main__":
    unittest.main()
