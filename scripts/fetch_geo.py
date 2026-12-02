#!/usr/bin/env python3
"""Download GEO series and sample metadata with a provenance manifest."""
import argparse
import datetime
import hashlib
import json
from pathlib import Path
import tempfile
from urllib.parse import urlencode
from urllib.request import urlopen

ACCESSIONS = ("GSE117680", "GSE264169")
BASE = "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi"


def fetch(accession, target, destination):
    if accession not in ACCESSIONS or target not in ("self", "gsm"):
        raise ValueError("unsupported accession or target")
    url = BASE + "?" + urlencode({"acc": accession, "targ": target, "view": "full", "form": "text"})
    with urlopen(url, timeout=60) as response:
        content = response.read()
    marker = b"^SERIES = " + accession.encode() if target == "self" else b"^SAMPLE = GSM"
    if marker not in content:
        raise ValueError(f"GEO response lacks expected {target} record")
    destination.mkdir(parents=True, exist_ok=True)
    digest = hashlib.sha256(content).hexdigest()
    path = destination / f"{accession}_{target}_{digest}.soft"
    with tempfile.NamedTemporaryFile(dir=destination, delete=False) as output:
        temporary = Path(output.name)
        try:
            output.write(content)
            temporary.replace(path)
        finally:
            temporary.unlink(missing_ok=True)
    return {"accession": accession, "target": target, "url": url, "file": path.name,
            "bytes": len(content), "sha256": digest,
            "retrieved_utc": datetime.datetime.now(datetime.timezone.utc).isoformat()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("data/geo"))
    args = parser.parse_args()
    records = [fetch(accession, target, args.output) for accession in ACCESSIONS for target in ("self", "gsm")]
    with tempfile.NamedTemporaryFile(mode="w", dir=args.output, delete=False) as output:
        temporary = Path(output.name)
        try:
            output.write(json.dumps(records, indent=2) + "\n")
            output.close()
            temporary.replace(args.output / "manifest.json")
        finally:
            temporary.unlink(missing_ok=True)
    print(f"Downloaded {len(records)} records to {args.output}")


if __name__ == "__main__":
    main()
