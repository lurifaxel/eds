#!/usr/bin/env python3
"""Extract per-base conservation scores for one genomic window from a UCSC wigFix file.

UCSC serves phyloP and phastCons both as whole-genome bigWig files and as per-chromosome
fixed-step wiggle files. The bigWig readers available here cannot fetch remote byte
ranges, so this script streams the gzipped per-chromosome wigFix file, keeps only the
requested window, and stops reading once the window has been passed.

Usage:
    python3 scripts/fetch_ucsc_conservation_window.py \
        --url https://hgdownload.soe.ucsc.edu/goldenPath/hg38/phyloP100way/hg38.100way.phyloP100way/chr9.phyloP100way.wigFix.gz \
        --chrom chr9 --start 134842000 --end 134845000 --out data/.../phylop.json
"""

from __future__ import annotations

import argparse
import gzip
import json
import urllib.request


def extract(url: str, chrom: str, start: int, end: int) -> dict[int, float]:
    """Return {1-based position: score} for positions in [start, end]."""
    values: dict[int, float] = {}
    position = None
    step = 1
    current_chrom = None
    request = urllib.request.Request(url)
    with urllib.request.urlopen(request, timeout=600) as response:
        with gzip.GzipFile(fileobj=response) as handle:
            for raw in handle:
                line = raw.decode()
                if line.startswith("fixedStep"):
                    fields = dict(
                        part.split("=", 1) for part in line.split()[1:] if "=" in part
                    )
                    current_chrom = fields.get("chrom")
                    position = int(fields["start"])
                    step = int(fields.get("step", 1))
                    continue
                if position is None or current_chrom != chrom:
                    continue
                if position > end:
                    return values
                if position >= start:
                    values[position] = float(line)
                position += step
    return values


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", required=True)
    parser.add_argument("--chrom", required=True)
    parser.add_argument("--start", type=int, required=True)
    parser.add_argument("--end", type=int, required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    values = extract(args.url, args.chrom, args.start, args.end)
    with open(args.out, "w") as handle:
        json.dump(
            {
                "url": args.url,
                "chrom": args.chrom,
                "start": args.start,
                "end": args.end,
                "positions_returned": len(values),
                "scores": {str(k): v for k, v in sorted(values.items())},
            },
            handle,
        )
    print(f"{len(values)} positions written to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
