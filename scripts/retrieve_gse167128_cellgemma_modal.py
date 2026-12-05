#!/usr/bin/env python3
"""Retrieve committed Modal generation checkpoints without starting inference."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable

MODEL_ID = "google/cellgemma-e4b"
MODEL_REVISION = "6212145e0131d3744171739ea5232afc6aaa7c76"
VOLUME_NAME = "eds-cellgemma-model-cache-v2"
LOCAL_OUTPUT_ROOT = Path(__file__).resolve().parents[1] / "research/gse167128-results/modal-cellgemma-runs"
PROMPT_CASES = {
    "RNAtagTest4/d13": "36764402695366a228ba9d2136ec821603366cee8c89d7f84fdce81234bce759",
    "RNAtagTest5/d37": "f58d13e1765123d12a69a4488dae67687ff9b3826e38c1b79b120c1743e19125",
    "RNAtagTest6/pair_10": "9f04e6fc2c1b0d2c2ea5cae88cac4c340ebd6102df5199568c9c7f7e7e6bf9fc",
}


def validate_run_id(run_id: str) -> str:
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,80}", run_id):
        raise ValueError("run_id may contain only letters, numbers, underscores, and hyphens")
    return run_id


def case_filename(case_id: str) -> str:
    return case_id.replace("/", "_") + ".json"


def sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def _write_json_atomic(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".partial")
    temporary.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    temporary.replace(path)


def validate_recovered_run(source: Path, output_root: Path, run_id: str) -> Path:
    run_id = validate_run_id(run_id)
    source = Path(source)
    run_manifest_path = source / "run_manifest.json"
    run_manifest = json.loads(run_manifest_path.read_text(encoding="utf-8"))
    if (run_manifest.get("run_id") != run_id
            or run_manifest.get("model_id") != MODEL_ID
            or run_manifest.get("model_revision") != MODEL_REVISION
            or run_manifest.get("status") not in {"running", "failed", "generation_complete"}):
        raise ValueError("Recovered run manifest does not match the requested pinned run")

    cap_status = {}
    case_counts = {}
    for cap in (80, 8192):
        cap_dir = source / f"cap_{cap}"
        manifest = json.loads((cap_dir / "generation_manifest.json").read_text(encoding="utf-8"))
        if (manifest.get("run_id") != run_id
                or manifest.get("model_id") != MODEL_ID
                or manifest.get("model_revision") != MODEL_REVISION
                or manifest.get("max_new_tokens") != cap
                or manifest.get("status") not in {"running", "failed", "complete"}):
            raise ValueError(f"Cap {cap} recovery manifest is invalid")
        outputs = manifest.get("outputs", [])
        case_ids = [row.get("case_id") for row in outputs]
        if case_ids != [case_id for case_id in PROMPT_CASES if case_id in case_ids]:
            raise ValueError(f"Cap {cap} contains unexpected, duplicate, or unordered cases")
        if manifest["status"] == "complete" and case_ids != list(PROMPT_CASES):
            raise ValueError(f"Cap {cap} is marked complete but lacks all frozen cases")
        for row in outputs:
            case_id = row["case_id"]
            if (row.get("prompt_sha256") != PROMPT_CASES[case_id]
                    or row.get("response_sha256") != sha256_text(row.get("response", ""))
                    or row.get("max_new_tokens") != cap):
                raise ValueError(f"Cap {cap} has an invalid checkpoint for {case_id}")
            if json.loads((cap_dir / case_filename(case_id)).read_text(encoding="utf-8")) != row:
                raise ValueError(f"Cap {cap} checkpoint file does not match its manifest")
        cap_status[str(cap)] = manifest["status"]
        case_counts[str(cap)] = len(outputs)

    complete = all(status == "complete" for status in cap_status.values())
    target = Path(output_root) / run_id
    if target.exists():
        raise FileExistsError(f"Refusing to overwrite recovered outputs: {target}")
    shutil.copytree(source, target)
    remote_status = run_manifest["status"]
    if complete:
        run_manifest["status"] = "generation_complete"
        _write_json_atomic(target / "run_manifest.json", run_manifest)
    _write_json_atomic(target / "recovery_manifest.json", {
        "status": "recovered_complete" if complete else "partial_recovered",
        "run_id": run_id,
        "retrieved_utc": datetime.now(timezone.utc).isoformat(),
        "cap_status": cap_status,
        "case_counts": case_counts,
        "scoring_allowed": complete,
        "remote_run_status": remote_status,
    })
    return target


def main(argv: list[str] | None = None, run: Callable = subprocess.run) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--confirm-volume-read", action="store_true")
    parser.add_argument("run_id")
    args = parser.parse_args(argv)
    if not args.confirm_volume_read:
        parser.error("No Modal command started. Pass --confirm-volume-read after separate approval.")
    run_id = validate_run_id(args.run_id)
    output_root = LOCAL_OUTPUT_ROOT
    output_root.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="cellgemma-modal-recovery-") as temporary:
        staged = Path(temporary) / run_id
        run(["modal", "volume", "get", VOLUME_NAME, f"runs/{run_id}", str(staged)], check=True)
        result = validate_recovered_run(staged, output_root, run_id)
    pending_path = output_root / ".pending" / f"{run_id}.json"
    if pending_path.exists():
        pending = json.loads(pending_path.read_text(encoding="utf-8"))
        pending.update({"status": "recovered", "local_path": str(result)})
        _write_json_atomic(pending_path, pending)
    print(f"Recovered checkpoints are at {result}")
    print("Partial recoveries remain unevaluable until both token caps contain all three cases.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
