"""Fetch pinned public metadata and supplements for the local #224 audit."""

import argparse
import urllib.request
from pathlib import Path

from scripts.audit_gse153929_metadata import checksum

GEO = "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi"
FTP = "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE153nnn/GSE153929/suppl"
PMC = "https://pmc-oa-opendata.s3.amazonaws.com/PMC7426428.1"
SOURCES = {
    "series.txt": (GEO + "?acc=GSE153929&targ=self&form=text&view=full",
                   "d718bc7342a0e89f335bc5d18279a0186becd5d9049603600c7cd1567579f312"),
    "human-pool.txt": (GEO + "?acc=GSM4658494&targ=self&form=text&view=full",
                       "b535d65dc3f063d3aeda647921b7309adfa3906ee563e378bc8b50ba99a0153e"),
    "filelist.txt": (FTP + "/filelist.txt",
                     "ae799162481cfa8454dcb2e3c26489b0b48922ab7b4bf10dbb576ee50d60f0fd"),
    "paper.xml": (PMC + "/PMC7426428.1.xml",
                  "847ef87c8bb4d954e229d4b27323cf338d2b8caff9051f897c72686131c6827f"),
    "supp1.pdf": (PMC + "/41467_2020_17883_MOESM1_ESM.pdf",
                  "e22b983c575a18616f6b02126f1d7646d2e791c82484967546d2f0c46c759fb5"),
    "supp2.docx": (PMC + "/41467_2020_17883_MOESM2_ESM.docx",
                   "804a6a56b62e3ba65c03a6f204ef0a0a693a10e42ce031fa1a6d3e2ca380d3d3"),
    "supp3.pdf": (PMC + "/41467_2020_17883_MOESM3_ESM.pdf",
                  "4b8abac474a4d36daa9c497853c5b4723bc46e2c0a22bbb3318dad474b867008"),
    "supp4.pdf": (PMC + "/41467_2020_17883_MOESM4_ESM.pdf",
                  "5390338f34b4b3a725be3263a6736bdab1c0452e424b875dae227af50a46b09e"),
    "supp6.xlsx": (PMC + "/41467_2020_17883_MOESM6_ESM.xlsx",
                   "11e06b52a6259e3d09ab82f76c1a397698cdcf3324bfee08d06373f899efddf5"),
}


def fetch(directory, verify_only=False):
    directory.mkdir(parents=True, exist_ok=True)
    for name, (url, expected) in SOURCES.items():
        path = directory / name
        if not path.exists() and not verify_only:
            with urllib.request.urlopen(url, timeout=60) as response:
                data = response.read()
            temporary = path.with_suffix(path.suffix + ".partial")
            temporary.write_bytes(data)
            if checksum(temporary) != expected:
                temporary.unlink()
                raise ValueError(f"Checksum mismatch: {name}")
            temporary.replace(path)
        if not path.exists() or checksum(path) != expected:
            raise ValueError(f"Missing or changed source: {name}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--verify-only", action="store_true")
    args = parser.parse_args()
    fetch(args.directory, args.verify_only)
