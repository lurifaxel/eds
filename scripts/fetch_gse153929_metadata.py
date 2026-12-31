"""Retrieve only the human archive members needed for the metadata audit."""

import argparse
import hashlib
import tarfile
import urllib.request
from pathlib import Path

URL = "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE153nnn/GSE153929/suppl/GSE153929_RAW.tar"
ALLOWED = {
    "GSM4658494_human_barcodes.tsv.gz",
    "GSM4658494_human_features.tsv.gz",
    "GSM4658494_human_matrix.mtx.gz",
}
SHA256 = {
    "GSM4658494_human_barcodes.tsv.gz": "89cd8368827d5163ccb4db1432e28bbf26e0dc3bf4e70ae0d3d47fcc675906e5",
    "GSM4658494_human_features.tsv.gz": "ea04f2dd7582983e4bc3a5b2bf2b4d5ce5387e9ba723bda1e346892983af493d",
    "GSM4658494_human_matrix.mtx.gz": "2833ce7af624f7b154e0ff856ca5f06b07eadd73230efce81fe0a4c10f08d21f",
}


def verify(path, expected):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    if digest.hexdigest() != expected:
        raise ValueError(f"Checksum mismatch: {path.name}")


def read_range(offset, size, destination=None):
    if size < 1 or size > 110_000_000:
        raise ValueError("Unexpected range size")
    end = offset + size - 1
    request = urllib.request.Request(URL, headers={"Range": f"bytes={offset}-{end}"})
    with urllib.request.urlopen(request, timeout=60) as response:
        if response.status != 206 or not response.headers.get("Content-Range", "").startswith(
            f"bytes {offset}-{end}/"
        ):
            raise ValueError("Server did not honor the byte range")
        if destination is None:
            data = response.read(size + 1)
            if len(data) != size:
                raise ValueError("Unexpected range length")
            return data
        remaining = size
        with destination.open("wb") as stream:
            while remaining:
                chunk = response.read(min(1024 * 1024, remaining))
                if not chunk:
                    raise ValueError("Incomplete download")
                stream.write(chunk)
                remaining -= len(chunk)


def fetch(directory):
    directory.mkdir(parents=True, exist_ok=True)
    offset = 0
    found = set()
    for _ in range(32):
        header = read_range(offset, 512)
        if header == bytes(512):
            break
        member = tarfile.TarInfo.frombuf(header, "utf-8", "strict")
        if member.name in ALLOWED and member.isfile():
            path = directory / member.name
            temporary = path.with_suffix(path.suffix + ".partial")
            try:
                read_range(offset + 512, member.size, temporary)
                verify(temporary, SHA256[member.name])
                temporary.replace(path)
            finally:
                temporary.unlink(missing_ok=True)
            found.add(member.name)
        offset += 512 + ((member.size + 511) // 512) * 512
    if found != ALLOWED:
        raise ValueError("Required metadata members missing")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    fetch(parser.parse_args().directory)
