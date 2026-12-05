"""Local-only helpers for bounded Modal smoke tests."""

from __future__ import annotations

import hashlib
import json
import os
import re
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
OUTPUT_ROOT = ROOT / "research/modal-smoke-runs"
CPU_PAYLOAD = "eds-modal-smoke-cpu-synthetic-v1"
GPU_PROMPT = (
    "Predict residual expression changes for a synthetic fibroblast-like cell after the fictional "
    "non-biological perturbation SYNTHETIC_SMOKE_ONLY. Source: ACTB, GAPDH, RPLP0. "
    "Mean Global prediction: +ACTB. Return up to 16 signed gene symbols as +GENE or -GENE."
)
MODEL_ID = "google/cellgemma-e4b"
MODEL_REVISION = "6212145e0131d3744171739ea5232afc6aaa7c76"
MAX_NEW_TOKENS = 16
CPU_TIMEOUT_SECONDS = 60
GPU_TIMEOUT_SECONDS = 600
GPU_STARTUP_TIMEOUT_SECONDS = 600
CPU_STARTUP_TIMEOUT_SECONDS = 60
CPU_CLIENT_TIMEOUT_SECONDS = 300
GPU_CLIENT_TIMEOUT_SECONDS = 1800


def sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def write_json_atomic(path: Path, value: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".partial")
    temporary.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def new_run_id(stage: str) -> str:
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    suffix = hashlib.sha256(os.urandom(16)).hexdigest()[:8]
    return f"{stage}-{timestamp}-{suffix}"


def validate_run_id(run_id: str) -> str:
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,80}", run_id):
        raise ValueError("Invalid smoke run ID")
    return run_id


def supported_image_builder(version: str) -> bool:
    match = re.fullmatch(r"(\d{4})\.(\d{2})", version)
    return bool(match and tuple(map(int, match.groups())) > (2024, 10))


def require_successful_cpu_manifest(path: Path) -> dict[str, Any]:
    manifest = json.loads(Path(path).read_text(encoding="utf-8"))
    if (manifest.get("stage") != "cpu"
            or manifest.get("status") != "succeeded"
            or manifest.get("result_returned") is not True):
        raise ValueError("GPU smoke requires a successful CPU smoke result manifest")
    before = validate_billing_summary(manifest.get("billing_summary_before"))
    after = validate_billing_summary(manifest.get("billing_summary_after"))
    if Decimal(after["metered_cost"]) <= Decimal(before["metered_cost"]):
        raise ValueError("GPU smoke requires visible CPU-stage metered usage")
    return manifest


def _decimal_amount(value: Any) -> Decimal:
    if isinstance(value, bool) or not isinstance(value, (str, int, float)):
        raise ValueError("Modal billing summary has a nonnumeric amount")
    try:
        amount = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError("Modal billing summary has a nonnumeric amount") from exc
    if not amount.is_finite():
        raise ValueError("Modal billing summary has a nonnumeric amount")
    return amount


def _validate_numeric_breakdown(value: Any) -> bool:
    if isinstance(value, dict):
        return bool(value) and all(_validate_numeric_breakdown(item) for item in value.values())
    if isinstance(value, list):
        return bool(value) and all(_validate_numeric_breakdown(item) for item in value)
    _decimal_amount(value)
    return True


def validate_billing_summary(value: Any) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise ValueError("Missing Modal billing summary")
    if not all(key in value for key in (
        "metered_cost", "billed_cost", "adjustments", "metered_cost_breakdown"
    )):
        raise ValueError("Modal billing summary is missing usage fields")
    adjustments = value["adjustments"]
    if not isinstance(adjustments, dict) or "credits" not in adjustments:
        raise ValueError("Modal billing summary is missing credit usage")
    if (not isinstance(value["metered_cost_breakdown"], dict)
            or not _validate_numeric_breakdown(value["metered_cost_breakdown"])):
        raise ValueError("Modal billing summary has invalid usage breakdown")
    for raw in (value["metered_cost"], value["billed_cost"], adjustments["credits"]):
        _decimal_amount(raw)
    return value


def extract_result_marker(stdout: str) -> dict[str, Any] | None:
    prefix = "EDS_MODAL_SMOKE_RESULT="
    for line in reversed(stdout.splitlines()):
        if line.startswith(prefix):
            try:
                value = json.loads(line[len(prefix):])
            except json.JSONDecodeError:
                return None
            return value if isinstance(value, dict) else None
    return None
