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

TOTAL_VARIANTS = 584034  # intronic positions against MANE, three substitutions each

# The answer this run must reproduce before it is trusted: the variant the minigene assay
# tested, and the donor gain this project measured for it locally.
KNOWN_VARIANT = 134754178
KNOWN_DONOR_POSITION = 134754176
KNOWN_DONOR_GAIN = 0.868

# The inputs are gitignored, as this repository requires of raw data, so a fresh checkout does
# not have them. Rather than ask whoever runs this to reproduce a 51-second TensorFlow job
# locally, the first Modal function rebuilds them in the volume from their public source and
# checks the sequence against the hash this project recorded.
ENSEMBL_REGION = (
    "https://rest.ensembl.org/sequence/region/human/9:134636674..134849893:1"
    "?coord_system_version=GRCh38"
)
WIDE_FASTA_SHA256 = "1e6e2c52e3bac1df57d01d2a2b436be4bb6d5e976e6f9f4ef7adb15daf6d61dd"
INPUTS = "/cache/inputs"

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


SLICE = 500  # variants scored between saves, so a lost container costs about three minutes


def block_plan_size(seq: str, window_start: int, first: int, last: int) -> int:
    """How many variants a block holds, which is how completion is judged."""
    from saturate_col5a1_candidate_windows import planned_variants

    return len(planned_variants(seq, window_start, first, last))


def block_is_done(cached: int, planned: int) -> bool:
    return planned > 0 and cached >= planned


def slice_budgets(planned: int, cached: int, slice_size: int = SLICE) -> list[int]:
    """The per-slice budgets needed to finish a block, one save between each.

    Returned as a list rather than looped inline so that the durability behaviour — how much
    work is at risk when a container dies — can be checked without Modal.
    """
    remaining = max(planned - cached, 0)
    budgets = []
    while remaining > 0:
        step = min(slice_size, remaining)
        budgets.append(step)
        remaining -= step
    return budgets


def work_at_risk(slice_size: int = SLICE,
                 seconds_per_variant: float = SECONDS_PER_VARIANT) -> float:
    """Minutes of scoring lost if a container dies at the worst possible moment."""
    return slice_size * seconds_per_variant / 60.0



def planned_blocks(block: int = BLOCK) -> list[tuple[int, int]]:
    from run_full_col5a1_saturation import blocks

    return blocks(GENE_START, GENE_END, block)


def _modal_app():
    """Built lazily so that importing this module never requires modal to be installed."""
    import modal

    image = (
        modal.Image.debian_slim(python_version="3.11")
        .pip_install("tensorflow-cpu==2.22.1", "spliceai==1.3.1", "numpy")
        .pip_install("requests")
        .add_local_dir(os.path.join(REPO, "scripts"), remote_path="/work/scripts")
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

    @app.function(cpu=CORES, memory=MEMORY_GIB * 1024, timeout=60 * 30,
                  volumes={"/cache": volume})
    def prepare() -> dict:
        """Build the scan's inputs in the volume, once, from their public source.

        Fetches the gene window with 5,050-base flanks from Ensembl, checks it against the
        SHA-256 this project recorded — a silently different reference would invalidate every
        score downstream — and runs the 41-pass reference scan over all 203,120 gene
        positions. Idempotent: if both files are already in the volume it does nothing.
        """
        import hashlib
        import os as _os
        import sys as _sys

        _sys.path.insert(0, "/work/scripts")

        _os.makedirs(INPUTS, exist_ok=True)
        volume.reload()
        fasta = f"{INPUTS}/col5a1_gene_window_wide.fa"
        scores = f"{INPUTS}/reference_scores.npz"
        if _os.path.exists(fasta) and _os.path.exists(scores):
            return {"prepared": True, "reused": True}

        if not _os.path.exists(fasta):
            import requests

            response = requests.get(
                ENSEMBL_REGION, headers={"Content-Type": "text/x-fasta"}, timeout=300
            )
            response.raise_for_status()
            text = response.text
            sequence = "".join(
                line.strip() for line in text.splitlines() if not line.startswith(">")
            ).upper()
            digest = hashlib.sha256(sequence.encode()).hexdigest()
            if digest != WIDE_FASTA_SHA256:
                raise RuntimeError(
                    f"the fetched sequence hashes to {digest}, not the recorded "
                    f"{WIDE_FASTA_SHA256}; every score would be against a different "
                    "reference, so nothing is written"
                )
            with open(fasta, "w") as handle:
                handle.write(text)
            volume.commit()

        import scan_col5a1_pseudoexon_sites as scan

        # The reference scan covers the gene itself; the fasta carries 5,050-base flanks, so
        # the scan is pointed at the inner window the earlier run used.
        narrow = f"{INPUTS}/col5a1_gene_window.fa"
        sequence = scan.read_fasta(fasta)
        with open(narrow, "w") as handle:
            handle.write(">inner\n" + sequence[50:-50] + "\n")
        scan.main(
            [
                "--fasta", narrow,
                "--window-start", str(GENE_START - 5000),
                "--gene-start", str(GENE_START),
                "--gene-end", str(GENE_END),
                "--npy-out", scores,
                "--json-out", f"{INPUTS}/reference_scan.json",
            ]
        )
        volume.commit()
        return {"prepared": True, "reused": False}

    @app.function(
        cpu=CORES,
        memory=MEMORY_GIB * 1024,
        timeout=60 * 60 * 3,
        retries=modal.Retries(max_retries=3, backoff_coefficient=2.0, initial_delay=10.0),
        volumes={"/cache": volume},
    )
    def scan_block(first: int, last: int) -> dict:
        """Saturate one block, saving every SLICE variants.

        Two things make this survivable. The shard file is append-only and keyed by position
        and base, so a block that dies part-way resumes from what it already has rather than
        starting over. And the volume is committed after every slice, because writes to a
        Modal volume are not durable until committed: without that, a container killed at
        minute 29 of 30 would lose all of it. The cost is a commit every few minutes, which
        is nothing against the work it protects.
        """
        import sys as _sys

        _sys.path.insert(0, "/work/scripts")
        import saturate_col5a1_candidate_windows as sat

        shard = f"/cache/block_{first}.jsonl"
        volume.reload()  # pick up a previous attempt's work before deciding what is left
        seq = sat.read_fasta(f"{INPUTS}/col5a1_gene_window_wide.fa")
        planned = block_plan_size(seq, WINDOW_START, first, last)
        cached = len(sat.load_cache(shard))
        if block_is_done(cached, planned):
            return {"block": [first, last], "scored": cached, "planned": planned,
                    "resumed_complete": True}

        for budget in slice_budgets(planned, cached):
            sat.main(
                [
                    "--fasta", f"{INPUTS}/col5a1_gene_window_wide.fa",
                    "--window-start", str(WINDOW_START),
                    "--from", str(first),
                    "--to", str(last),
                    "--cache", shard,
                    "--reference-scores", f"{INPUTS}/reference_scores.npz",
                    "--budget", str(budget),
                ]
            )
            volume.commit()

        cached = len(sat.load_cache(shard))
        return {"block": [first, last], "scored": cached, "planned": planned,
                "complete": block_is_done(cached, planned)}

    @app.function(cpu=CORES, memory=MEMORY_GIB * 1024, timeout=60 * 30,
                  volumes={"/cache": volume})
    def verify() -> dict:
        """Re-derive a known answer on Modal before trusting it with the whole gene.

        The window around the variant the minigene assay tested is rescored from scratch, in
        a throwaway cache, and checked against what this project measured locally: that
        variant ranking first of all 303 substitutions, with a donor gain of +0.868 at
        chr9:134,754,176. A run that cannot reproduce that is misconfigured, and better
        found out in thirty cheap seconds than after half an hour of scoring.
        """
        import json as _json
        import sys as _sys

        _sys.path.insert(0, "/work/scripts")
        import saturate_col5a1_candidate_windows as sat

        out = "/tmp/verify.json"
        sat.main(
            [
                "--fasta", f"{INPUTS}/col5a1_gene_window_wide.fa",
                "--window-start", str(WINDOW_START),
                "--from", str(KNOWN_VARIANT - 8), "--to", str(KNOWN_VARIANT + 8),
                "--cache", "/tmp/verify.jsonl",
                "--reference-scores", f"{INPUTS}/reference_scores.npz",
                "--budget", "100", "--json-out", out,
            ]
        )
        top = _json.load(open(out))["top_by_gain"][0]
        agrees = (
            top["position"] == KNOWN_VARIANT
            and top["alt"] == "T"
            and abs(top["donor_gain"] - KNOWN_DONOR_GAIN) < 0.01
            and top["donor_gain_position"] == KNOWN_DONOR_POSITION
        )
        return {"top": top, "expected_gain": KNOWN_DONOR_GAIN, "agrees": agrees}

    @app.function(volumes={"/cache": volume})
    def status() -> dict:
        """How far the scan has got, read from the volume rather than from a running job."""
        import glob as _glob
        import sys as _sys

        _sys.path.insert(0, "/work/scripts")
        import saturate_col5a1_candidate_windows as sat

        volume.reload()
        shards = sorted(_glob.glob("/cache/block_*.jsonl"))
        scored = sum(len(sat.load_cache(path)) for path in shards)
        return {
            "shards": len(shards),
            "scored_variants": scored,
            "planned_variants": TOTAL_VARIANTS,
            "fraction": scored / TOTAL_VARIANTS if TOTAL_VARIANTS else 1.0,
        }

    @app.local_entrypoint()
    def main(blocks: int = 0, block_size: int = BLOCK, check: bool = True,
             progress: bool = False):
        if progress:
            print(status.remote())
            return
        print(prepare.remote())
        if check:
            result = verify.remote()
            print(result)
            if not result["agrees"]:
                raise SystemExit(
                    "the known-answer check failed: this run does not reproduce the variant "
                    "measured locally, so the scan is not started"
                )
        todo = planned_blocks(block_size)
        if blocks:
            todo = todo[:blocks]
        print(f"{len(todo)} blocks; estimated total cost "
              f"${estimate_cost(TOTAL_VARIANTS)['total_usd']:.2f} for the whole gene; "
              f"at most {work_at_risk():.1f} minutes of work is unsaved at any moment")
        for result in scan_block.starmap(todo):
            print(result)


if __name__ == "__main__":
    import json

    print(json.dumps(estimate_cost(584034), indent=2))
