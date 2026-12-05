import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

os.environ.pop("EDS_MODAL_SMOKE_APPROVED", None)
os.environ.pop("MODAL_IS_REMOTE", None)

from scripts.launch_modal_cellgemma_smoke import _account_preflight, main
from scripts.modal_smoke_common import CPU_PAYLOAD, GPU_PROMPT, require_successful_cpu_manifest, sha256_text

BILLING_BEFORE = {
    "metered_cost": "0.00011506",
    "billed_cost": "0E-8",
    "adjustments": {"credits": "0E-8"},
    "metered_cost_breakdown": {"volumes": "0.00011506"},
}
BILLING_AFTER = {
    **BILLING_BEFORE,
    "metered_cost": "0.00031506",
    "metered_cost_breakdown": {"volumes": "0.00031506"},
}


def result(stdout="", returncode=0):
    return SimpleNamespace(stdout=stdout, stderr="", returncode=returncode)


def fake_cli(profile="lurifaxel", workspace="lurifaxel", builder="2026.10", environment="main"):
    billing_calls = 0
    def run(command, **kwargs):
        nonlocal billing_calls
        if command[1:] == ["--version"]:
            return result("modal client version: 1.7.0")
        if command[1:3] == ["profile", "current"]:
            return result(profile)
        if command[1:4] == ["profile", "list", "--json"]:
            return result(json.dumps([
                {"name": profile, "workspace": workspace, "active": True},
                {"name": "staffli", "workspace": "staffli", "active": False},
            ]))
        if command[1:4] == ["workspace", "settings", "list"]:
            return result(json.dumps([{"setting": "image-builder-version", "value": builder}]))
        if command[1:4] == ["environment", "list", "--json"]:
            return result(json.dumps([{
                "name": environment, "image_builder_version": None, "active": "True"
            }]))
        if command[1:3] == ["billing", "summary"]:
            billing_calls += 1
            summary = BILLING_BEFORE if billing_calls == 1 else BILLING_AFTER
            return result(json.dumps(summary))
        if command[0:2] == ["modal", "run"]:
            run_id = command[command.index("--run-id") + 1]
            marker = {
                "stage": "cpu", "run_id": run_id, "result_returned": True,
                "synthetic_input_sha256": sha256_text(CPU_PAYLOAD),
            }
            return result("EDS_MODAL_SMOKE_RESULT=" + json.dumps(marker))
        raise AssertionError(f"Unexpected command: {command}")
    return run


class ModalSmokeLauncherTests(unittest.TestCase):
    def test_requires_stage_approval_before_any_cli_call(self):
        calls = []
        with self.assertRaises(SystemExit):
            main(["--stage", "cpu"], run=lambda *a, **k: calls.append(a))
        self.assertEqual([], calls)

    def test_requires_exact_active_profile_and_workspace(self):
        with self.assertRaisesRegex(RuntimeError, "lurifaxel profile"):
            _account_preflight(fake_cli(profile="staffli", workspace="staffli"))
        with self.assertRaisesRegex(RuntimeError, "lurifaxel profile"):
            _account_preflight(fake_cli(profile="lurifaxel", workspace="other"))

    def test_rejects_unsupported_builder_before_modal_run(self):
        calls = []
        def run(command, **kwargs):
            calls.append(command)
            return fake_cli(builder="2023.12")(command, **kwargs)
        with self.assertRaisesRegex(RuntimeError, "unsupported image builder"):
            main(["--stage", "cpu", "--confirm-cpu-smoke"], run=run)
        self.assertFalse(any(command[1:2] == ["run"] for command in calls))

    def test_requires_pre_run_billing_visibility(self):
        calls = []
        def run(command, **kwargs):
            calls.append(command)
            if command[1:3] == ["billing", "summary"]:
                return result("unavailable", returncode=1)
            return fake_cli()(command, **kwargs)
        with self.assertRaisesRegex(RuntimeError, "preflight failed"):
            main(["--stage", "cpu", "--confirm-cpu-smoke"], run=run)
        self.assertFalse(any(command[1:2] == ["run"] for command in calls))

    def test_rejects_empty_pre_run_billing_summary(self):
        cli = fake_cli()
        def run(command, **kwargs):
            if command[1:3] == ["billing", "summary"]:
                return result("{}")
            return cli(command, **kwargs)
        with self.assertRaisesRegex(RuntimeError, "missing usage fields"):
            main(["--stage", "cpu", "--confirm-cpu-smoke"], run=run)

    def test_requires_the_verified_main_environment(self):
        with self.assertRaisesRegex(RuntimeError, "main Modal environment"):
            _account_preflight(fake_cli(environment="staging"))

    def test_gpu_requires_successful_cpu_manifest_before_cli(self):
        calls = []
        with tempfile.TemporaryDirectory() as temp_dir:
            manifest = Path(temp_dir) / "cpu.json"
            manifest.write_text(json.dumps({"stage": "cpu", "status": "failed"}))
            with self.assertRaisesRegex(ValueError, "successful CPU smoke"):
                main(["--stage", "gpu", "--confirm-gpu-smoke",
                      "--cpu-result-manifest", str(manifest)],
                     run=lambda *a, **k: calls.append(a))
        self.assertEqual([], calls)

    def test_cpu_smoke_writes_manifest_and_returns_success_marker(self):
        run_calls = []
        cli = fake_cli()
        def run(command, **kwargs):
            if command[1] == "run":
                run_calls.append(command)
            return cli(command, **kwargs)
        with tempfile.TemporaryDirectory() as temp_dir:
            code = main(["--stage", "cpu", "--confirm-cpu-smoke"],
                        run=run, output_root=Path(temp_dir))
            self.assertEqual(0, code)
            manifests = list(Path(temp_dir).glob("*/manifest.json"))
            self.assertEqual(1, len(manifests))
            data = json.loads(manifests[0].read_text())
            self.assertEqual("succeeded", data["status"])
            self.assertTrue(data["result_returned"])
            self.assertEqual("lurifaxel", data["account_preflight"]["workspace"])
            self.assertEqual(BILLING_BEFORE, data["billing_summary_before"])
            self.assertEqual("0.00020000", data["workspace_metered_cost_delta"])
            self.assertFalse(data["persistent_volume"])
            self.assertEqual(0, data["automatic_retries"])
            self.assertEqual("succeeded", require_successful_cpu_manifest(manifests[0])["status"])

        self.assertEqual(1, len(run_calls))
        self.assertEqual(["--profile", "lurifaxel", "--env", "main"], run_calls[0][2:6])

    def test_post_run_billing_unavailable_does_not_fail_returned_result(self):
        cli = fake_cli()
        billing_calls = 0
        def run(command, **kwargs):
            nonlocal billing_calls
            if command[1:3] == ["billing", "summary"]:
                billing_calls += 1
                if billing_calls == 2:
                    return result("{}", returncode=0)
            return cli(command, **kwargs)
        with tempfile.TemporaryDirectory() as temp_dir:
            code = main(["--stage", "cpu", "--confirm-cpu-smoke"],
                        run=run, output_root=Path(temp_dir))
            manifest = json.loads(next(Path(temp_dir).glob("*/manifest.json")).read_text())
            self.assertEqual("succeeded", manifest["status"])
            self.assertEqual("summary_unavailable", manifest["billing_visibility"])
            self.assertTrue(manifest["result_returned"])
            self.assertIn("billing_summary_after_error", manifest)
            self.assertEqual(0, code)

    def test_post_run_billing_timeout_does_not_fail_returned_result(self):
        cli = fake_cli()
        billing_calls = 0
        def run(command, **kwargs):
            nonlocal billing_calls
            if command[1:3] == ["billing", "summary"]:
                billing_calls += 1
                if billing_calls == 2:
                    raise subprocess.TimeoutExpired(command, timeout=20)
            return cli(command, **kwargs)
        with tempfile.TemporaryDirectory() as temp_dir:
            code = main(["--stage", "cpu", "--confirm-cpu-smoke"],
                        run=run, output_root=Path(temp_dir))
            manifest = json.loads(next(Path(temp_dir).glob("*/manifest.json")).read_text())
            self.assertEqual(0, code)
            self.assertEqual("succeeded", manifest["status"])
            self.assertEqual("summary_unavailable", manifest["billing_visibility"])
            self.assertTrue(manifest["result_returned"])
            self.assertIn("TimeoutExpired", manifest["billing_summary_after_error"])

    def test_delayed_or_rounded_billing_does_not_fail_returned_smoke_result(self):
        cli = fake_cli()
        def run(command, **kwargs):
            if command[1:3] == ["billing", "summary"]:
                return result(json.dumps(BILLING_BEFORE))
            return cli(command, **kwargs)
        with tempfile.TemporaryDirectory() as temp_dir:
            code = main(["--stage", "cpu", "--confirm-cpu-smoke"],
                        run=run, output_root=Path(temp_dir))
            self.assertEqual(0, code)
            manifest = json.loads(next(Path(temp_dir).glob("*/manifest.json")).read_text())
            self.assertEqual("succeeded", manifest["status"])
            self.assertEqual("no_delta_observed", manifest["billing_visibility"])
            self.assertIn("delayed or rounded", manifest["billing_visibility_note"])
            self.assertTrue(manifest["result_returned"])

    def test_rejects_mismatched_returned_stage_manifest(self):
        cli = fake_cli()
        def run(command, **kwargs):
            if command[0:2] == ["modal", "run"]:
                return result('EDS_MODAL_SMOKE_RESULT={"stage":"gpu","result_returned":true}')
            return cli(command, **kwargs)
        with tempfile.TemporaryDirectory() as temp_dir:
            code = main(["--stage", "cpu", "--confirm-cpu-smoke"],
                        run=run, output_root=Path(temp_dir))
            self.assertEqual(1, code)
            manifest = json.loads(next(Path(temp_dir).glob("*/manifest.json")).read_text())
            self.assertEqual("failed", manifest["status"])
            self.assertFalse(manifest["result_returned"])

    def test_malformed_result_marker_still_records_billing_and_failure(self):
        cli = fake_cli()
        def run(command, **kwargs):
            if command[0:2] == ["modal", "run"]:
                return result("EDS_MODAL_SMOKE_RESULT={truncated")
            return cli(command, **kwargs)
        with tempfile.TemporaryDirectory() as temp_dir:
            code = main(["--stage", "cpu", "--confirm-cpu-smoke"],
                        run=run, output_root=Path(temp_dir))
            self.assertEqual(1, code)
            manifest = json.loads(next(Path(temp_dir).glob("*/manifest.json")).read_text())
            self.assertEqual("failed", manifest["status"])
            self.assertEqual(BILLING_AFTER, manifest["billing_summary_after"])

    def test_modal_smoke_modules_do_not_import_modal_without_approval(self):
        root = Path(__file__).parents[1]
        env = os.environ.copy()
        env.pop("EDS_MODAL_SMOKE_APPROVED", None)
        env.pop("MODAL_IS_REMOTE", None)
        env.pop("PYTHONPATH", None)
        for module in ("scripts.modal_cpu_smoke", "scripts.modal_cellgemma_gpu_smoke"):
            code = (
                "import sys; sys.meta_path.insert(0, type('BlockModal', (), "
                "{'find_spec': lambda self, fullname, *args: "
                "(_ for _ in ()).throw(AssertionError('Modal imported')) "
                "if fullname == 'modal' else None})()); import " + module
            )
            subprocess.run([sys.executable, "-c", code], cwd=root, env=env, check=True)

    def test_smoke_modules_import_without_the_repository_package(self):
        root = Path(__file__).parents[1]
        env = os.environ.copy()
        env.pop("EDS_MODAL_SMOKE_APPROVED", None)
        env.pop("MODAL_IS_REMOTE", None)
        env.pop("PYTHONPATH", None)
        with tempfile.TemporaryDirectory() as temp_dir:
            isolated = Path(temp_dir)
            for name in ("modal_cpu_smoke.py", "modal_cellgemma_gpu_smoke.py"):
                source = root / "scripts" / name
                target = isolated / name
                target.write_bytes(source.read_bytes())
                subprocess.run([sys.executable, "-I", str(target)], cwd=isolated,
                               env=env, check=True)

    def test_synthetic_gpu_prompt_has_no_dataset_prompt_dependency(self):
        self.assertIn("SYNTHETIC_SMOKE_ONLY", GPU_PROMPT)
        self.assertNotIn("GSE167128", GPU_PROMPT)

    def test_cpu_manifest_validator_requires_result_returned(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "manifest.json"
            path.write_text(json.dumps({
                "stage": "cpu", "status": "succeeded", "result_returned": False
            }))
            with self.assertRaises(ValueError):
                require_successful_cpu_manifest(path)

    def test_cpu_manifest_gate_accepts_legacy_returned_result_with_unconfirmed_billing(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "manifest.json"
            path.write_text(json.dumps({
                "stage": "cpu", "status": "result_returned_usage_unconfirmed",
                "result_returned": True,
            }))
            self.assertEqual("result_returned_usage_unconfirmed",
                             require_successful_cpu_manifest(path)["status"])

    def test_cpu_manifest_gate_does_not_require_post_run_billing(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "manifest.json"
            path.write_text(json.dumps({
                "stage": "cpu", "status": "succeeded", "result_returned": True,
                "billing_visibility": "no_delta_observed",
            }))
            self.assertEqual("succeeded", require_successful_cpu_manifest(path)["status"])

    def test_cpu_manifest_gate_accepts_billing_delay(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "manifest.json"
            path.write_text(json.dumps({
                "stage": "cpu", "status": "succeeded", "result_returned": True,
                "billing_summary_before": BILLING_BEFORE,
                "billing_summary_after": BILLING_BEFORE,
                "billing_visibility": "no_delta_observed",
            }))
            self.assertEqual("succeeded", require_successful_cpu_manifest(path)["status"])

    def test_billing_summary_rejects_empty_or_nonnumeric_breakdown(self):
        from scripts.modal_smoke_common import validate_billing_summary
        for summary in ({}, {**BILLING_BEFORE,
                              "metered_cost_breakdown": {"compute": "not-a-number"}}):
            with self.subTest(summary=summary), self.assertRaises(ValueError):
                validate_billing_summary(summary)


if __name__ == "__main__":
    unittest.main()
