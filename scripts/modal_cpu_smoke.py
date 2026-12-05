"""Single-call CPU-only Modal preflight smoke."""

from __future__ import annotations

import hashlib
import json
import os
import platform
import re

CPU_PAYLOAD = "eds-modal-smoke-cpu-synthetic-v1"


def validate_run_id(run_id: str) -> str:
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,80}", run_id):
        raise ValueError("Invalid smoke run ID")
    return run_id

if os.environ.get("EDS_MODAL_SMOKE_APPROVED") == "1" or os.environ.get("MODAL_IS_REMOTE") == "1":
    import modal

    app = modal.App("eds-cellgemma-smoke-cpu")

    @app.function(cpu=0.125, memory=128, timeout=60, startup_timeout=60,
                  retries=0, max_containers=1)
    def cpu_smoke(payload: str) -> dict:
        if payload != CPU_PAYLOAD:
            raise ValueError("Unexpected CPU smoke input")
        return {
            "stage": "cpu",
            "python": platform.python_version(),
            "synthetic_input_sha256": hashlib.sha256(payload.encode()).hexdigest(),
            "checkpointed": False,
            "result_returned": True,
        }

    @app.local_entrypoint()
    def main(run_id: str, confirm_cpu_smoke: bool = False) -> None:
        validate_run_id(run_id)
        if not confirm_cpu_smoke:
            raise SystemExit("CPU smoke requires explicit stage approval")
        result = cpu_smoke.remote(CPU_PAYLOAD)
        print("EDS_MODAL_SMOKE_RESULT=" + json.dumps({"run_id": run_id, **result}), flush=True)
else:
    app = None
