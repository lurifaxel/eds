#!/usr/bin/env python3
"""Run the full COL5A1 saturation scan on Modal: 102 blocks in parallel, about half an hour.

The scan is 584,034 variants. On four vCPUs that is roughly 52 hours in one line, which no
session-bound machine holds. It is also *embarrassingly parallel*: the driver already cuts the
gene into independent 2,000-position blocks with one cache shard each, and nothing in a block
depends on any other. Handing each block to its own container turns 52 hours of waiting into
about 30 minutes.

**This file has not been run.** The container it is written from cannot reach modal.com, so the
API calls here are written from Modal's documented interface and are unverified. The parts that
can be checked offline — how the gene is split, and what the run should cost — are tested in
`tests/test_issue205_modal_estimate.py`. Expect to debug the decorators, not the arithmetic.

Cost, at Modal's published Functions rates of $0.0000131 per physical core-second and
$0.00000222 per GiB-second: about **$5 to $12** for the whole scan depending on whether the
measured throughput came from two or four physical cores, plus a few cents of container start-up.
Modal's Starter plan includes $30 of compute a month, so this should cost nothing out of pocket.

Usage:
    pip install modal && modal setup
    modal run scripts/modal_full_saturation.py            # the whole gene
    modal run scripts/modal_full_saturation.py --blocks 3 # three blocks, to check it works first
    modal volume get col5a1-saturation / ./data/issue-205-pseudoexon-scan/full

A prediction is not splicing. Nothing this scan outputs is a statement about any person.
"""

from __future__ import annotations

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

REPO = os.path.dirname(HERE)
DATA = "data/issue-205-pseudoexon-scan"

# Measured in this project: four vCPUs, five models, batch of 96.
SECONDS_PER_VARIANT = 0.318
# Modal's published Functions rates, read 2026-12-25.
USD_PER_CORE_SECOND = 0.0000131
USD_PER_GIB_SECOND = 0.00000222

GENE_START = 134641724
GENE_END = 134844843
WINDOW_START = 134636674  # the wide fetch, with 5,050-base flanks
BLOCK = 2000
CORES = 2  # physical cores per container, which Modal bills as 2 vCPU each
MEMORY_GIB = 4


def estimate_cost(
    variants: int,
    seconds_per_variant: float = SECONDS_PER_VARIANT,
    cores: int = CORES,
    memory_gib: int = MEMORY_GIB,
) -> dict:
    """What the scan should cost, and how long it takes spread over one container per block.

    CPU is billed per core-second, so splitting the work across containers does not change the
    CPU bill — only the wall-clock time. Memory is billed per GiB-second per container, so
    more containers each holding the model do cost more memory-seconds in total; that term is
    small, and it is included rather than waved away.
    """
    wall_seconds = variants * seconds_per_variant
    core_seconds = wall_seconds * cores
    cpu = core_seconds * USD_PER_CORE_SECOND
    memory = wall_seconds * memory_gib * USD_PER_GIB_SECOND
    return {
        "variants": variants,
        "serial_hours": wall_seconds / 3600.0,
        "cpu_usd": cpu,
        "memory_usd": memory,
        "total_usd": cpu + memory,
    }


def planned_blocks(block: int = BLOCK) -> list[tuple[int, int]]:
    from run_full_col5a1_saturation import blocks

    return blocks(GENE_START, GENE_END, block)


def _modal_app():
    """Built lazily so that importing this module never requires modal to be installed."""
    import modal

    image = (
        modal.Image.debian_slim(python_version="3.11")
        .pip_install("tensorflow-cpu==2.22.1", "spliceai==1.3.1", "numpy")
        .add_local_dir(os.path.join(REPO, "scripts"), remote_path="/work/scripts")
        .add_local_dir(os.path.join(REPO, DATA), remote_path="/work/inputs")
    )
    app = modal.App("col5a1-saturation", image=image)
    volume = modal.Volume.from_name("col5a1-saturation", create_if_missing=True)
    return modal, app, volume


modal, app, volume = (None, None, None)
# Only build the Modal objects when the modal CLI is driving this file. Testing for "modal"
# anywhere in argv[0] would match this file's own name and break a plain `python3` run.
_RUNNING_UNDER_MODAL = (
    os.path.basename(sys.argv[0]) in ("modal", "modal.exe")
    or bool(os.environ.get("MODAL_TASK_ID"))
)
if _RUNNING_UNDER_MODAL:
    modal, app, volume = _modal_app()

    @app.function(cpu=CORES, memory=MEMORY_GIB * 1024, timeout=60 * 60 * 3,
                  volumes={"/cache": volume})
    def scan_block(first: int, last: int) -> dict:
        """Saturate one block. Idempotent: an interrupted block resumes from its shard."""
        import sys as _sys

        _sys.path.insert(0, "/work/scripts")
        import saturate_col5a1_candidate_windows as sat

        shard = f"/cache/block_{first}.jsonl"
        sat.main(
            [
                "--fasta", "/work/inputs/col5a1_gene_window_wide.fa",
                "--window-start", str(WINDOW_START),
                "--from", str(first),
                "--to", str(last),
                "--cache", shard,
                "--reference-scores", "/work/inputs/reference_scores.npz",
                "--budget", "1000000",
            ]
        )
        volume.commit()
        return {"block": [first, last], "shard": shard}

    @app.local_entrypoint()
    def main(blocks: int = 0, block_size: int = BLOCK):
        todo = planned_blocks(block_size)
        if blocks:
            todo = todo[:blocks]
        print(f"{len(todo)} blocks; estimated total cost "
              f"${estimate_cost(584034)['total_usd']:.2f} for the whole gene")
        for result in scan_block.starmap(todo):
            print(result)


if __name__ == "__main__":
    import json

    print(json.dumps(estimate_cost(584034), indent=2))
