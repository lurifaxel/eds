"""Publish only explicitly reviewed bytes to the private EDS dataset."""
import argparse
import fcntl
import hashlib
import io
import json
import os
from pathlib import Path
import re
import tempfile
import zipfile

REPO = "lurifaxel/eds"
STORE = Path.home() / "Dev/eds/data/private/cycle-backup"
INDEX = "research-cycles/latest.json"
SAFE = re.compile(
    r"(?:(?:scripts|tests)/[\w.-]+\.(?:py|R)|research/(?:[\w-]+/)*[\w.-]+\.(?:md|json|csv|tsv)"
    r"|(?:MISSION|ROADMAP|TRACKS|README|AGENTS)\.md|requirements-[\w.-]+\.txt"
    r"|(?:registries|templates)/[\w.-]+\.(?:csv|md)"
    r"|data/issue-\d+-[\w-]+/(?:aggregate|provenance|summary|audit)[\w-]*\.(?:json|csv|tsv))"
)
BLOCK = re.compile(rb"hf_[a-zA-Z0-9]{20,}|gh[pousr]_[a-zA-Z0-9]{20,}|/Users[/][^/\s]+/|-----BEGIN .*PRIVATE[ ]KEY|[\w.+-]+@[\w.-]+\.\w+",re.I)


def digest(content):
    return hashlib.sha256(content).hexdigest()


def encode(obj):
    return (json.dumps(obj, sort_keys=True, indent=2) + "\n").encode()


def check(name, content):
    if not SAFE.fullmatch(name) or any(x.startswith(".") for x in name.split("/")):
        raise ValueError("outside backup scope")
    if BLOCK.search(content) or b"\0" in content:
        raise ValueError("sensitive or binary content")
    content.decode("utf8")


def atomic(path, content):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        tmp.write(content)
    os.replace(tmp.name, path)


def approve(store, paths):
    manifest = store / "approved.json"
    files = json.loads(manifest.read_bytes()) if manifest.exists() else {}
    for name in paths:
        path = Path(name)
        if not SAFE.fullmatch(name) or path.resolve() != Path.cwd() / path or not path.is_file():
            raise ValueError("invalid input")
        content = path.read_bytes()
        check(name, content)
        files[name] = digest(content)
        atomic(store / files[name], content)
    if not files:
        raise ValueError("no approved material")
    if paths:
        atomic(manifest, encode(files))
    return files


def snapshot(store, files):
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w") as archive:
        for name, sha in sorted(files.items()):
            if not re.fullmatch("[0-9a-f]{64}", sha):
                raise ValueError("bad pin")
            content = (store / sha).read_bytes()
            check(name, content)
            if digest(content) != sha:
                raise ValueError("approved object changed")
            archive.writestr(zipfile.ZipInfo(name), content, zipfile.ZIP_DEFLATED)
        archive.writestr(zipfile.ZipInfo("SHA256.json"), encode(files))
    return out.getvalue()


def sync(api, store, files, add):
    data = snapshot(store, files)
    sha = digest(data)
    name = f"research-cycles/{sha}.zip"
    index = encode(dict(path=name, sha256=sha, files=len(files)))
    info = api.dataset_info(REPO)
    if info.private is not True or info.id != REPO or not info.sha:
        raise RuntimeError("private dataset required")
    revision = info.sha
    existing = {s.rfilename for s in info.siblings}
    with tempfile.TemporaryDirectory(dir=store) as cache:
        def read(path):
            return Path(api.hf_hub_download(REPO, filename=path, repo_type="dataset",
                        revision=revision, cache_dir=cache, force_download=True)).read_bytes()

        if name not in existing or INDEX not in existing or read(INDEX) != index:
            ops = [add(path_in_repo=INDEX, path_or_fileobj=index)]
            if name not in existing:
                ops.append(add(path_in_repo=name, path_or_fileobj=data))
            revision = api.create_commit(repo_id=REPO, repo_type="dataset", parent_commit=revision,
                        operations=ops, commit_message="Archive reviewed EDS research outputs").oid
        if read(INDEX) != index or digest(read(name)) != sha:
            raise RuntimeError("remote verification failed")
    atomic(store / "receipt.json", encode(dict(revision=revision, sha256=sha, files=len(files))))
    print(f"Verified {len(files)} files at {revision} SHA256 {sha}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--approve", nargs="+", default=[], help="reviewed relative paths only")
    args = parser.parse_args()
    from huggingface_hub import HfApi, CommitOperationAdd
    os.umask(0o077)
    STORE.mkdir(parents=True, exist_ok=True)
    with (STORE / "lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        files = approve(STORE, args.approve)
        sync(HfApi(endpoint="https://huggingface.co", token=True), STORE, files, CommitOperationAdd)


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        raise SystemExit(f"EDS backup failed ({type(error).__name__}). Check approval, privacy and connectivity.") from None
