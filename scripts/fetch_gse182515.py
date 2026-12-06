#!/usr/bin/env python3
"""Fetch GEO sample metadata and count archives for GSE182515."""
import argparse
import csv
import datetime
import gzip
import hashlib
import io
import json
from pathlib import Path
import tempfile
from urllib.parse import urlencode
from urllib.request import urlopen

ACCESSION = "GSE182515"
GEO_URL = "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi"
FTP_ROOT = "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE182nnn/GSE182515"
EXPECTED_SAMPLES = {
    "GSM5530607", "GSM5530608", "GSM5530609",
    "GSM5530610", "GSM5530611", "GSM5530612",
    "GSM5530613", "GSM5530614", "GSM5530615",
}
SOURCES = (
    ("series", f"{GEO_URL}?{urlencode({'acc': ACCESSION, 'targ': 'self', 'view': 'full', 'form': 'text'})}",
     "GSE182515_series.soft", "soft"),
    ("samples", f"{GEO_URL}?{urlencode({'acc': ACCESSION, 'targ': 'gsm', 'view': 'full', 'form': 'text'})}",
     "GSE182515_samples.soft", "soft"),
    ("foxf2_counts", f"{FTP_ROOT}/suppl/GSE182515_rawcounts_FOXF2.csv.gz",
     "GSE182515_rawcounts_FOXF2.csv.gz", "gzip_csv"),
    ("mkx_counts", f"{FTP_ROOT}/suppl/GSE182515_rawcounts_MKX.csv.gz",
     "GSE182515_rawcounts_MKX.csv.gz", "gzip_csv"),
)


def sha256_bytes(content):
    return hashlib.sha256(content).hexdigest()


def validate(content, kind):
    if kind == "soft":
        if b"^SERIES = GSE182515" not in content and b"^SAMPLE = GSM5530" not in content:
            raise ValueError("GEO response does not contain expected GSE182515 records")
        if b"^SAMPLE = GSM" in content:
            found = set(line.decode("ascii", errors="ignore").split(" = ", 1)[1]
                        for line in content.splitlines() if line.startswith(b"^SAMPLE = "))
            if found != EXPECTED_SAMPLES:
                raise ValueError(f"Expected nine GEO sample records, found {len(found)}")
    elif kind == "gzip_csv":
        try:
            with gzip.GzipFile(fileobj=io.BytesIO(content)) as stream:
                header = next(csv.reader(line.decode("utf-8-sig") for line in stream))
        except (OSError, EOFError, StopIteration, UnicodeDecodeError, csv.Error) as error:
            raise ValueError("Count archive is not a readable gzip CSV") from error
        if len(header) < 4:
            raise ValueError("Count CSV has fewer than four columns")
    else:
        raise ValueError(f"Unsupported source type: {kind}")


def fetch(name, url, filename, kind, destination, opener=None):
    if opener is None:
        opener = urlopen
    with opener(url, timeout=60) as response:
        content = response.read()
    validate(content, kind)
    digest = sha256_bytes(content)
    path = destination / f"{Path(filename).stem}.{digest}{Path(filename).suffix}"
    destination.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=destination, delete=False) as output:
        temporary = Path(output.name)
        try:
            output.write(content)
            temporary.replace(path)
        finally:
            temporary.unlink(missing_ok=True)
    return {"name": name, "url": url, "file": path.name, "bytes": len(content),
            "sha256": digest,
            "retrieved_utc": datetime.datetime.now(datetime.timezone.utc).isoformat()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("data/geo/GSE182515"))
    parser.add_argument("--manifest", type=Path,
                        default=Path("research/gse182515-acquisition.json"))
    args = parser.parse_args()
    records = [fetch(name, url, filename, kind, args.output)
               for name, url, filename, kind in SOURCES]
    manifest = {"accession": ACCESSION, "files": records}
    args.manifest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=args.manifest.parent,
                                     delete=False) as output:
        temporary = Path(output.name)
        try:
            json.dump(manifest, output, indent=2)
            output.write("\n")
            output.close()
            temporary.replace(args.manifest)
        finally:
            temporary.unlink(missing_ok=True)
    print(f"Downloaded {len(records)} GSE182515 source files to {args.output}")


if __name__ == "__main__":
    main()
