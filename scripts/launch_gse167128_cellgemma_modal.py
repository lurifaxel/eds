#!/usr/bin/env python3
"""Authorize locally before invoking the Modal CLI for the one-off CellGemma run."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path
from typing import Callable

ROOT = Path(__file__).resolve().parents[1]


def main(
    argv: list[str] | None = None,
    run: Callable = subprocess.run,
    repo_root: Path = ROOT,
) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--confirm-cloud-run", action="store_true")
    args = parser.parse_args(argv)
    if not args.confirm_cloud_run:
        parser.error("No Modal process started. Review prerequisites, then pass --confirm-cloud-run.")
    os.environ.pop("EDS_CELLGEMMA_MODAL_APPROVED", None)
    os.environ.pop("MODAL_IS_REMOTE", None)
    if str(repo_root) not in sys.path:
        sys.path.insert(0, str(repo_root))
    from scripts.run_gse167128_cellgemma_modal import load_frozen_prompts

    load_frozen_prompts(repo_root)
    env = os.environ.copy()
    env["EDS_CELLGEMMA_MODAL_APPROVED"] = "1"
    command = [
        "modal", "run", str(ROOT / "scripts/run_gse167128_cellgemma_modal.py"),
        "--confirm-cloud-run",
    ]
    return run(command, cwd=ROOT, env=env, check=False).returncode


if __name__ == "__main__":
    raise SystemExit(main())
