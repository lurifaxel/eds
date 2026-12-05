#!/usr/bin/env python3
"""Run an explicitly approved Modal smoke stage through its local preflight."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from decimal import Decimal
from pathlib import Path
from typing import Callable

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.modal_smoke_common import (
    CPU_CLIENT_TIMEOUT_SECONDS,
    CPU_STARTUP_TIMEOUT_SECONDS,
    CPU_TIMEOUT_SECONDS,
    GPU_CLIENT_TIMEOUT_SECONDS,
    GPU_STARTUP_TIMEOUT_SECONDS,
    GPU_TIMEOUT_SECONDS,
    MODEL_ID,
    MODEL_REVISION,
    OUTPUT_ROOT,
    CPU_PAYLOAD,
    GPU_PROMPT,
    extract_result_marker,
    new_run_id,
    require_successful_cpu_manifest,
    sha256_text,
    supported_image_builder,
    validate_billing_summary,
    validate_run_id,
    write_json_atomic,
)


def _read_cli(run: Callable, command: list[str]) -> str:
    result = run(command, capture_output=True, text=True, timeout=20, check=False)
    if result.returncode != 0:
        raise RuntimeError(f"Read-only Modal preflight failed: {command[1]}")
    return result.stdout.strip()


def _billing_summary(run: Callable) -> dict:
    raw = _read_cli(run, ["modal", "billing", "summary", "--for", "this month", "--json"])
    try:
        return validate_billing_summary(json.loads(raw))
    except (json.JSONDecodeError, ValueError) as exc:
        raise RuntimeError(f"Invalid Modal billing summary: {exc}") from exc


def _account_preflight(run: Callable) -> dict:
    sdk_version = _read_cli(run, ["modal", "--version"])
    if sdk_version != "modal client version: 1.7.0":
        raise RuntimeError(f"Expected pinned Modal CLI 1.7.0, found {sdk_version}")
    profile = _read_cli(run, ["modal", "profile", "current"])
    profiles = json.loads(_read_cli(run, ["modal", "profile", "list", "--json"]))
    active_profile = next((row for row in profiles if row.get("active") is True), None)
    if (active_profile is None or profile != "lurifaxel"
            or active_profile.get("name") != "lurifaxel"
            or active_profile.get("workspace") != "lurifaxel"):
        raise RuntimeError("Smoke is restricted to the verified lurifaxel profile and workspace")
    workspace_settings = json.loads(_read_cli(
        run, ["modal", "workspace", "settings", "list", "--json"]
    ))
    environments = json.loads(_read_cli(run, ["modal", "environment", "list", "--json"]))
    active = next((row for row in environments if row.get("active") == "True"), None)
    if active is None or active.get("name") != "main":
        raise RuntimeError("Smoke is restricted to the verified main Modal environment")
    environment_version = active.get("image_builder_version")
    workspace_version = next(
        (row.get("value") for row in workspace_settings
         if row.get("setting") == "image-builder-version"),
        None,
    )
    effective_version = environment_version or workspace_version
    if not effective_version or not supported_image_builder(effective_version):
        raise RuntimeError(
            f"Active environment {active['name']} inherits unsupported image builder "
            f"{effective_version!r}; owner must update settings before any smoke"
        )
    return {
        "modal_cli": sdk_version,
        "active_profile": active_profile["name"],
        "workspace": active_profile["workspace"],
        "active_environment": active["name"],
        "image_builder_version": effective_version,
    }


def main(
    argv: list[str] | None = None,
    run: Callable = subprocess.run,
    output_root: Path = OUTPUT_ROOT,
) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=("cpu", "gpu"), required=True)
    parser.add_argument("--confirm-cpu-smoke", action="store_true")
    parser.add_argument("--confirm-gpu-smoke", action="store_true")
    parser.add_argument("--cpu-result-manifest", type=Path)
    args = parser.parse_args(argv)

    if args.stage == "cpu" and not args.confirm_cpu_smoke:
        parser.error("CPU smoke requires --confirm-cpu-smoke after separate approval")
    if args.stage == "gpu":
        if not args.confirm_gpu_smoke:
            parser.error("GPU smoke requires --confirm-gpu-smoke after separate approval")
        if args.cpu_result_manifest is None:
            parser.error("GPU smoke requires --cpu-result-manifest from a successful CPU stage")
        require_successful_cpu_manifest(args.cpu_result_manifest)

    account = _account_preflight(run)
    billing_before = _billing_summary(run)
    stage = args.stage
    run_id = validate_run_id(new_run_id(stage))
    stage_timeout = CPU_TIMEOUT_SECONDS if stage == "cpu" else GPU_TIMEOUT_SECONDS
    startup_timeout = CPU_STARTUP_TIMEOUT_SECONDS if stage == "cpu" else GPU_STARTUP_TIMEOUT_SECONDS
    client_timeout = CPU_CLIENT_TIMEOUT_SECONDS if stage == "cpu" else GPU_CLIENT_TIMEOUT_SECONDS
    manifest_path = Path(output_root) / run_id / "manifest.json"
    input_sha256 = sha256_text(GPU_PROMPT if stage == "gpu" else CPU_PAYLOAD)
    manifest = {
        "status": "submitted",
        "stage": stage,
        "run_id": run_id,
        "account_preflight": account,
        "billing_summary_before": billing_before,
        "model_id": MODEL_ID if stage == "gpu" else None,
        "model_revision": MODEL_REVISION if stage == "gpu" else None,
        "synthetic_input_sha256": input_sha256,
        "max_new_tokens": 16 if stage == "gpu" else 0,
        "function_timeout_seconds": stage_timeout,
        "startup_timeout_seconds": startup_timeout,
        "client_timeout_seconds": client_timeout,
        "persistent_volume": False,
        "automatic_retries": 0,
        "result_returned": False,
    }
    write_json_atomic(manifest_path, manifest)
    runner_file = ROOT / ("scripts/modal_cpu_smoke.py" if stage == "cpu" else "scripts/modal_cellgemma_gpu_smoke.py")
    approval_flag = "--confirm-cpu-smoke" if stage == "cpu" else "--confirm-gpu-smoke"
    command = [
        "modal", "run", "--profile", "lurifaxel", "--env", "main",
        str(runner_file), "--run-id", run_id, approval_flag,
    ]
    env = os.environ.copy()
    env.pop("MODAL_IS_REMOTE", None)
    env["EDS_MODAL_SMOKE_APPROVED"] = "1"
    try:
        result = run(command, cwd=ROOT, env=env, capture_output=True, text=True,
                     check=False, timeout=client_timeout)
        returned = extract_result_marker(result.stdout or "")
        returned_ok = (
            returned is not None
            and returned.get("stage") == stage
            and returned.get("run_id") == run_id
            and returned.get("result_returned") is True
            and returned.get("synthetic_input_sha256") == input_sha256
        )
        if result.returncode != 0 or not returned_ok:
            manifest.update({"status": "failed", "error": "Modal did not return a successful smoke result"})
            if result.returncode != 0:
                manifest["modal_exit_code"] = result.returncode
        else:
            manifest.update(returned)
            manifest.update({"status": "succeeded", "result_returned": True})
    except subprocess.TimeoutExpired:
        manifest.update({"status": "client_timeout", "error": "Local Modal client timeout; inspect workspace usage before any rerun"})
    except OSError as exc:
        manifest.update({"status": "failed", "error": f"{type(exc).__name__}: {exc}"})
    try:
        manifest["billing_summary_after"] = _billing_summary(run)
        if manifest["status"] == "succeeded":
            before_cost = Decimal(billing_before["metered_cost"])
            after_cost = Decimal(manifest["billing_summary_after"]["metered_cost"])
            delta = after_cost - before_cost
            manifest["billing_visibility"] = "delta_observed" if delta > 0 else "no_delta_observed"
            if delta > 0:
                manifest["workspace_metered_cost_delta"] = str(delta)
            else:
                manifest["billing_visibility_note"] = (
                    "Execution result is valid; billing summaries can be delayed or rounded."
                )
    except Exception as exc:
        manifest["billing_summary_after_error"] = f"{type(exc).__name__}: {exc}"
        if manifest["status"] == "succeeded":
            manifest["billing_visibility"] = "summary_unavailable"
    write_json_atomic(manifest_path, manifest)
    print(f"Smoke manifest: {manifest_path}")
    return 0 if manifest["status"] == "succeeded" else 1


if __name__ == "__main__":
    raise SystemExit(main())
