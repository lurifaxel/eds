#!/usr/bin/env python3
"""Back the COL5A1 saturation scan up to a Hugging Face dataset repository.

Why this exists. The scan's outputs live in two places that both expire: a Modal
volume, and whichever laptop ran `modal volume get`. Reproducing them costs about
55 CPU-hours. They are also too large for Git and sit under the gitignored `data/`
directory by project convention, so the repository holds the code that made them
and not the results themselves. A dataset repository is the durable copy.

What it will and will not upload. Only an explicit set of files, all of them
derived from public sources (Ensembl sequence, ClinVar records, SpliceAI output).
Anything under `data/private/`, and any path outside the named scan directory, is
refused rather than skipped, so a mistyped directory fails loudly instead of
quietly publishing something it should not. Nothing sample-level, restricted or
patient-identifying belongs in this scan's outputs, and the refusal exists so that
a future change to the directory cannot make that false without anyone noticing.

Run it from the machine that holds the files:

    pip install huggingface_hub
    hf auth login                    # or export HF_TOKEN=...
    python3 scripts/backup_scan_to_huggingface.py --repo <owner>/<name> --dry-run
    python3 scripts/backup_scan_to_huggingface.py --repo <owner>/<name>

`--dry-run` lists exactly what would go and computes the manifest without
contacting Hugging Face at all.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

# The scan's own outputs, named rather than globbed where there is one of them.
BLOCK_PATTERN = "block_*.jsonl"
NAMED_INPUTS = (
    "clinvar_col5a1.jsonl",
    "all_annotated_exons.json",
    "clinvar_crossref.json",
)
SEQUENCE_PATTERN = "*.fa"
REFUSED_PARTS = ("private",)


class Refused(Exception):
    """Raised instead of skipping, so a wrong directory fails loudly."""



def has_private_component(resolved: Path) -> bool:
    """Ignore only macOS's system prefix when checking private directories."""
    parts = resolved.parts
    temporary_root = (
        parts[:4] in (("/", "private", "var", "folders"), ("/", "private", "var", "tmp"))
        or parts[:3] == ("/", "private", "tmp")
    )
    if sys.platform == "darwin" and temporary_root:
        parts = parts[2:]
    return any(part in REFUSED_PARTS for part in parts)

def refuse_restricted(paths, scan_dir: Path) -> None:
    """Refuse anything private, or anything reaching outside the scan directory.

    Skipping would be worse than failing: a backup that silently drops a file is
    indistinguishable from one that never saw it, and a backup that silently
    includes a private file has already published it by the time anyone looks.
    """
    root = scan_dir.resolve()
    for path in paths:
        resolved = Path(path).resolve()
        if not resolved.is_relative_to(root):
            raise Refused(f"{resolved} is outside {root}")
        if has_private_component(resolved):
            raise Refused(f"{resolved} is under a private directory")


def collect_files(scan_dir: Path) -> list[Path]:
    """Every file to upload, in a stable order."""
    scan_dir = Path(scan_dir)
    found: list[Path] = sorted(scan_dir.glob(BLOCK_PATTERN))
    for name in NAMED_INPUTS:
        candidate = scan_dir / name
        if candidate.is_file():
            found.append(candidate)
    for sub in (scan_dir, scan_dir / "inputs"):
        if sub.is_dir():
            found.extend(sorted(sub.glob(SEQUENCE_PATTERN)))
    deduped: list[Path] = []
    seen = set()
    for path in found:
        key = path.resolve()
        if key not in seen:
            seen.add(key)
            deduped.append(path)
    refuse_restricted(deduped, scan_dir)
    return deduped


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def manifest_lines(files: list[Path], scan_dir: Path) -> list[str]:
    """`sha256  relative/path` lines, the format `sha256sum -c` reads."""
    lines = []
    for path in files:
        relative = Path(path).resolve().relative_to(Path(scan_dir).resolve())
        lines.append(f"{sha256_of(path)}  {relative.as_posix()}")
    return lines


def total_bytes(files: list[Path]) -> int:
    return sum(Path(p).stat().st_size for p in files)


def dataset_card(repo: str, files: list[Path], size: int, public: bool = False) -> str:
    """The README a dataset repository needs, stating provenance and limits."""
    blocks = sum(1 for p in files if Path(p).name.startswith("block_"))
    if public:
        visibility_note = ("This dataset was uploaded with --public selected. Those terms should have been "
                           "read and recorded before publication; if they were not, make it private "
                           "until they have been.")
    else:
        visibility_note = ("This dataset was uploaded without --public, so it is created private. It should "
                           "stay private until those terms have been read and recorded.")
    return f"""---
license: other
license_name: terms-of-each-source-apply
license_link: https://github.com/lurifaxel/eds
tags:
- genomics
- splicing
- spliceai
- col5a1
- ehlers-danlos
---

# COL5A1 saturation splice-prediction scan

Every possible single-base substitution in the intronic sequence of human COL5A1
(chr9:134,641,724-134,844,843, GRCh38), scored with SpliceAI 1.3.1 — **584,034
variants** in {blocks} blocks, {size / 1e6:.0f} MB. Produced for the open research
repository [lurifaxel/eds](https://github.com/lurifaxel/eds), issue 205.

## What is here

| file | what it is |
|---|---|
| `block_<position>.jsonl` | one record per variant: `position`, `ref`, `alt`, acceptor/donor gain and loss, and the position of any gained site |
| `clinvar_col5a1.jsonl` | ClinVar single-substitution records for COL5A1, from NCBI eutils |
| `all_annotated_exons.json` | exon intervals for all ten Ensembl transcripts of ENSG00000130635 |
| `clinvar_crossref.json` | the join of the two, with group counts and the positive-call rate among benign-labelled variants |
| `*.fa` | the Ensembl reference window everything was scored against |
| `MANIFEST.sha256` | checksums; verify with `sha256sum -c MANIFEST.sha256` |

## Provenance

Reference sequence from Ensembl REST (GRCh38). Variant classifications from
ClinVar. Scores from the five released SpliceAI models, averaged, with 5,000
bases of real context each side of every scored position — no padding. Computed
on Modal, 2026-12-25. The code that produced every file is in the repository
above; nothing here was edited by hand.

## Known-answer check

The scan reproduces the one COL5A1 pseudoexon with experimental support
(NM_000093.5:c.1774-95C>T, chr9:134,754,178 C>T) at a donor gain of **0.868**, and
a ClinVar *Likely pathogenic* variant 791 bases deep (chr9:134,821,306 G>A) at
**0.696**.

## Licence and redistribution

**No licence is asserted for this dataset, and redistribution rights have not been
established.** The scores come from SpliceAI, whose trained models are CC BY NC 4.0 for
academic and non-commercial use, so treat everything here as **academic and
non-commercial use only**. The SpliceAI README does not address redistribution of
scores a user computes. ClinVar asks for attribution (cite ClinVar as the data source
and a ClinVar publication) and NCBI states that submitters may claim rights in their
data; NCBI's disclaimer applies. Ensembl states no restrictions on use of its data and
asks nothing on redistribution. Attribute Ensembl, ClinVar and SpliceAI. The full
reading is in `research/issue-205-data-terms.md` in the source repository.
{visibility_note}

## Limitations

These are **predictions, not measurements**. One variant, c.1774-95C>T, has
experimental support (a HEK293T minigene assay showed it inserts a 139-bp
pseudoexon; no patient RNA or protein). No splicing assay for any other variant
was identified in the sources consulted, and ClinVar submitter evidence was not
reviewed. Nothing here shows any variant to alter splicing in a person. One gene, one
predictor, GRCh38, plus strand.

The positive-call rate among benign-labelled ClinVar variants reported in the
repository is not a validated false-positive rate: many benign labels come from
population frequency rather than from a splicing assay, so it is favourable to the
predictor by an unknown margin. All ClinVar-derived figures are exploratory.

Nothing here is a clinical finding or a variant interpretation, and nothing here
should be used to inform the care of any person.
"""


def visibility_decision(exists: bool, existing_private: bool | None, want_public: bool):
    """What to do about repo visibility, decided before anything is uploaded.

    Publication is a separate, deliberate act. The default is private, and an existing
    PUBLIC repo is refused unless --public says so, because uploading into it would
    publish the files whatever the caller intended. This never changes an existing
    repo's visibility; that is done in the repo settings.
    """
    if not exists:
        return ("create_public" if want_public else "create_private", "new repo")
    if existing_private:
        return ("ok", "existing repo is private" + (
            "; --public does not change visibility" if want_public else ""))
    if want_public:
        return ("ok", "existing repo is public and --public was given")
    return ("refuse", "existing repo is public and --public was not given")


STAGING_MARKER = ".hf-staging"
REPO_ROOT = Path(__file__).resolve().parents[1]


def git_ignored(path: Path, repo_root: Path) -> bool:
    """True only if git positively reports the path as ignored; any doubt counts as not ignored."""
    try:
        result = subprocess.run(
            ["git", "-C", str(repo_root), "check-ignore", "-q", "--", str(path)],
            capture_output=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return False
    return result.returncode == 0


def validate_staging(staging: Path, scan_dir: Path, repo_root: Path = REPO_ROOT) -> Path:
    """Refuse a staging directory that deleting could damage, before anything is deleted.

    The staging directory is emptied on every run, so it must be a place this script made
    and owns. It is refused if it is, contains, or lies inside the scan directory or the
    repository root, if it is the filesystem root or the home directory, if it is inside the repository at a
    path git does not ignore, or if it exists,
    is not empty, and lacks the marker this script writes into every staging directory it
    creates. This runs in dry runs too, because a dry run stages and so deletes as well.
    """
    target = Path(staging).resolve()
    scan = Path(scan_dir).resolve()
    repo = Path(repo_root).resolve()
    if target == Path(target.anchor) or target == Path.home().resolve():
        raise Refused(f"{target} is the filesystem root or the home directory")
    for name, other in (("scan directory", scan), ("repository root", repo)):
        if target == other or other.is_relative_to(target):
            raise Refused(f"staging {target} is, or contains, the {name} {other}")
    if target.is_relative_to(scan):
        raise Refused(f"staging {target} lies inside the scan directory {scan}")
    if target.is_relative_to(repo) and not git_ignored(target, repo):
        raise Refused(f"staging {target} is inside the repository at a path git does not ignore; "
                      f"use a directory under the ignored data/ tree, or one outside the repository")
    if target.exists():
        if not target.is_dir():
            raise Refused(f"staging {target} exists and is not a directory")
        if any(target.iterdir()) and not (target / STAGING_MARKER).is_file():
            raise Refused(f"staging {target} is not empty and was not made by this script "
                          f"(no {STAGING_MARKER} marker); choose an empty or new directory")
    return target


def stage(files: list[Path], scan_dir: Path, staging: Path) -> Path:
    """Copy the chosen files into a clean directory, with the manifest and card."""
    staging = validate_staging(staging, scan_dir)
    if staging.exists():
        shutil.rmtree(staging)
    staging.mkdir(parents=True)
    (staging / STAGING_MARKER).write_text("made by backup_scan_to_huggingface.py; safe to empty\n")
    root = Path(scan_dir).resolve()
    for path in files:
        relative = Path(path).resolve().relative_to(root)
        target = staging / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, target)
    return staging


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True,
                        help="Hugging Face dataset repo, as <owner>/<name>")
    parser.add_argument("--scan-dir", default="data/issue-205-pseudoexon-scan/volume",
                        help="directory holding the block files and inputs")
    parser.add_argument("--staging", default="data/issue-205-pseudoexon-scan/hf-staging")
    parser.add_argument("--path-in-repo", default="issue-205-pseudoexon-scan",
                        help="subfolder inside the dataset repo, so every eds dataset can "
                             "share one repo: one subfolder per issue")
    parser.add_argument("--public", action="store_true",
                        help="authorise creating or writing to a PUBLIC dataset repo. "
                             "Without this flag the repo is created private, and an existing "
                             "public repo is refused. Publishing cannot be undone.")
    parser.add_argument("--dry-run", action="store_true",
                        help="list and checksum everything, contact nothing")
    args = parser.parse_args()

    scan_dir = Path(args.scan_dir)
    if not scan_dir.is_dir():
        print(f"no such directory: {scan_dir}", file=sys.stderr)
        return 2

    try:
        validate_staging(Path(args.staging), scan_dir)
        files = collect_files(scan_dir)
    except Refused as error:
        print(f"refused: {error}", file=sys.stderr)
        return 3
    if not files:
        print(f"nothing to upload in {scan_dir}", file=sys.stderr)
        return 2
    size = total_bytes(files)
    blocks = sum(1 for p in files if p.name.startswith("block_"))
    print(f"{len(files)} files, {blocks} score blocks, {size / 1e6:.1f} MB")
    for path in files:
        if not path.name.startswith("block_"):
            print(f"  {path}")
    print(f"  {blocks} x block_*.jsonl")

    print("checksumming...")
    lines = manifest_lines(files, scan_dir)

    staging = stage(files, scan_dir, args.staging)
    (staging / "MANIFEST.sha256").write_text("\n".join(lines) + "\n")
    (staging / "README.md").write_text(dataset_card(args.repo, files, size, args.public))

    if args.dry_run:
        print(f"dry run: staged in {staging}, nothing uploaded")
        print(json.dumps({"files": len(files), "blocks": blocks, "bytes": size}, indent=2))
        return 0

    token = os.environ.get("HF_TOKEN")
    try:
        from huggingface_hub import HfApi
    except ImportError:
        print("pip install huggingface_hub", file=sys.stderr)
        return 2

    api = HfApi(token=token)
    try:
        info = api.repo_info(args.repo, repo_type="dataset")
        exists, existing_private = True, bool(info.private)
    except Exception as error:  # a missing repo raises; anything else must not be guessed at
        if error.__class__.__name__ != "RepositoryNotFoundError":
            raise
        exists, existing_private = False, None
    action, reason = visibility_decision(exists, existing_private, args.public)
    print(f"visibility: {action} ({reason})")
    if action == "refuse":
        print("refusing to upload into a public repo without --public", file=sys.stderr)
        return 3
    if not exists:
        api.create_repo(args.repo, repo_type="dataset", private=(action == "create_private"))
    prefix = args.path_in_repo.strip("/")
    api.upload_folder(folder_path=str(staging), repo_id=args.repo,
                      repo_type="dataset", path_in_repo=prefix,
                      ignore_patterns=[STAGING_MARKER],
                      commit_message="COL5A1 saturation splice-prediction scan")

    # Verify by listing what actually landed, rather than trusting the upload.
    remote = set(api.list_repo_files(args.repo, repo_type="dataset"))
    expected = {f"{prefix}/{p.relative_to(staging).as_posix()}" if prefix
                else p.relative_to(staging).as_posix()
                for p in staging.rglob("*")
                if p.is_file() and p.name != STAGING_MARKER}
    missing = sorted(expected - remote)
    print(json.dumps({"uploaded": len(expected), "missing_after_upload": missing},
                     indent=2))
    print(f"https://huggingface.co/datasets/{args.repo}")
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
