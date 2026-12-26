"""Download the three public tissue libraries and verify pinned checksums."""

import argparse
import hashlib
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "research/gse130888-tissue-sha256.txt"


def checksum(path):
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=ROOT / "data/geo/GSE130888")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for line in MANIFEST.read_text().splitlines():
        expected, name = line.split()
        match = re.fullmatch(r"(GSM375569[345])_(QSL|A2|A3)(barcodes.tsv.gz|features.tsv.gz|matrix.mtx.gz)", name)
        if not match:
            raise ValueError("Unexpected filename in manifest")
        destination = args.output_dir / name
        if destination.exists():
            if checksum(destination) != expected:
                raise ValueError("Existing file fails checksum")
            continue
        sample = match.group(1)
        url = f"https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM3755nnn/{sample}/suppl/{name}"
        temporary = destination.with_suffix(destination.suffix + ".part")
        try:
            subprocess.run(["curl", "-fLsS", "--max-time", "180", url, "-o", str(temporary)], check=True)
            if checksum(temporary) != expected:
                raise ValueError("Downloaded file fails checksum")
            temporary.replace(destination)
        finally:
            temporary.unlink(missing_ok=True)
    print("All tissue files verified")


if __name__ == "__main__":
    main()
