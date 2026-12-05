import ast
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from pathlib import Path

os.environ.pop("EDS_CELLGEMMA_MODAL_APPROVED", None)
os.environ.pop("MODAL_IS_REMOTE", None)

from scripts.run_gse167128_cellgemma_modal import (
    CAPS,
    MODEL_REVISION,
    MODEL_ID,
    PROMPT_CASES,
    case_filename,
    deadline_expired,
    load_frozen_prompts,
    require_remote_approval,
    sha256_text,
    validate_prompts,
    validate_run_id,
    write_local_outputs,
)
from scripts.launch_gse167128_cellgemma_modal import main as launch_modal
from scripts.retrieve_gse167128_cellgemma_modal import (
    PROMPT_CASES as RECOVERY_PROMPT_CASES,
    main as retrieve_modal,
    validate_recovered_run,
)


class ModalCellGemmaRunnerTests(unittest.TestCase):
    def test_loads_only_three_matching_frozen_prompts(self):
        prompts = load_frozen_prompts()

        self.assertEqual(PROMPT_CASES, RECOVERY_PROMPT_CASES)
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

    def test_modal_launcher_gates_before_subprocess_and_sets_preflight_marker(self):
        calls = []

        def fake_run(command, **kwargs):
            calls.append((command, kwargs))
            return SimpleNamespace(returncode=0)

        with self.assertRaises(SystemExit):
            launch_modal([], run=fake_run)
        self.assertEqual([], calls)
        self.assertEqual(0, launch_modal(["--confirm-cloud-run"], run=fake_run))
        command, kwargs = calls[0]
        self.assertEqual("modal", command[0])
        self.assertIn("--confirm-cloud-run", command)
        self.assertEqual("1", kwargs["env"]["EDS_CELLGEMMA_MODAL_APPROVED"])

    def test_modal_launcher_rejects_missing_prompt_files_before_subprocess(self):
        calls = []
        with tempfile.TemporaryDirectory() as temp_dir:
            with self.assertRaises(FileNotFoundError):
                launch_modal(
                    ["--confirm-cloud-run"],
                    run=lambda *args, **kwargs: calls.append(args),
                    repo_root=Path(temp_dir),
                )
        self.assertEqual([], calls)

    def test_modal_launcher_rejects_modified_prompt_hash_before_subprocess(self):
        calls = []
        root = Path(__file__).parents[1]
        with tempfile.TemporaryDirectory() as temp_dir:
            repo = Path(temp_dir)
            for arm in (
                "cellgemma-pilot-50token-m5-isolated",
                "cellgemma-pilot-80token-m5-isolated",
            ):
                source = root / "research/gse167128-results" / arm
                target = repo / "research/gse167128-results" / arm
                shutil.copytree(source, target)
            prompt_file = (
                repo / "research/gse167128-results/cellgemma-pilot-50token-m5-isolated"
                / case_filename(next(iter(PROMPT_CASES)))
            )
            record = json.loads(prompt_file.read_text(encoding="utf-8"))
            record["prompt"] += " modified"
            prompt_file.write_text(json.dumps(record), encoding="utf-8")
            with self.assertRaises(ValueError):
                launch_modal(
                    ["--confirm-cloud-run"],
                    run=lambda *args, **kwargs: calls.append(args),
                    repo_root=repo,
                )
        self.assertEqual([], calls)

    def test_execution_deadline_expires_at_or_after_limit(self):
        self.assertFalse(deadline_expired(10, now=9.999))
        self.assertTrue(deadline_expired(10, now=10))
        self.assertTrue(deadline_expired(10, now=10.001))

    def test_volume_retrieval_requires_its_own_confirmation(self):
        calls = []
        with self.assertRaises(SystemExit):
            retrieve_modal(["run-1"], run=lambda *args, **kwargs: calls.append(args))
        self.assertEqual([], calls)

    def test_partial_volume_recovery_preserves_checkpoints_without_scoring(self):
        prompts = load_frozen_prompts()
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            remote_run = root / "remote-run"
            (remote_run / "cap_80").mkdir(parents=True)
            (remote_run / "cap_8192").mkdir()
            (remote_run / "run_manifest.json").write_text(json.dumps({
                "status": "failed",
                "run_id": "recover-test",
                "model_id": MODEL_ID,
                "model_revision": MODEL_REVISION,
            }))
            prompt = prompts[0]
            record = {
                "case_id": prompt["case_id"],
                "prompt_sha256": prompt["prompt_sha256"],
                "response": "+COL5A1",
                "response_sha256": sha256_text("+COL5A1"),
                "max_new_tokens": 80,
            }
            (remote_run / "cap_80" / case_filename(prompt["case_id"])).write_text(json.dumps(record))
            for cap, status, outputs in ((80, "failed", [record]), (8192, "running", [])):
                (remote_run / f"cap_{cap}" / "generation_manifest.json").write_text(json.dumps({
                    "status": status,
                    "run_id": "recover-test",
                    "model_id": MODEL_ID,
                    "model_revision": MODEL_REVISION,
                    "max_new_tokens": cap,
                    "outputs": outputs,
                }))
            recovered = validate_recovered_run(remote_run, root / "local", "recover-test")
            recovery = json.loads((recovered / "recovery_manifest.json").read_text())
            self.assertEqual("partial_recovered", recovery["status"])
            self.assertFalse(recovery["scoring_allowed"])
            self.assertEqual("failed", json.loads((recovered / "run_manifest.json").read_text())["status"])
            self.assertTrue((recovered / "cap_80" / case_filename(prompt["case_id"])).exists())
            if importlib.util.find_spec("numpy"):
                from scripts.evaluate_gse167128_cellgemma_modal import evaluate_run

                with self.assertRaisesRegex(ValueError, "incomplete"):
                    evaluate_run(recovered)

    def test_local_evaluator_import_does_not_initialize_modal(self):
        root = Path(__file__).parents[1]
        env = os.environ.copy()
        env.pop("EDS_CELLGEMMA_MODAL_APPROVED", None)
        env.pop("MODAL_IS_REMOTE", None)
        env.pop("PYTHONPATH", None)
        code = (
            "import sys; "
            "sys.meta_path.insert(0, type('BlockModal', (), {'find_spec': "
            "lambda self, fullname, *args: (_ for _ in ()).throw(AssertionError('Modal imported')) "
            "if fullname == 'modal' else None})()); "
            "import scripts.run_gse167128_cellgemma_modal"
        )
        subprocess.run([sys.executable, "-c", code], cwd=root, env=env, check=True)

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

        launcher_source = (root / "scripts/launch_gse167128_cellgemma_modal.py").read_text()
        self.assertIn("parser.error", launcher_source)
        self.assertIn("modal\", \"run", launcher_source)
        self.assertIn("requirements-modal-cellgemma-runtime.lock.txt", runner_source)


if __name__ == "__main__":
    unittest.main()
