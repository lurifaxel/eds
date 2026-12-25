#!/usr/bin/env python3
"""Pull one gene's GTEx v10 cis-QTL results out of a release tar without downloading it twice.

GTEx v10 ships its per-tissue QTL results as single tar archives on a public bucket. The
SuSiE fine-mapping archives are small enough to stream (166 MB for eQTLs, 160 MB for
sQTLs); the full association archives are not, but the per-tissue ``sGenes``/``eGenes``
tables inside them are. Either way the useful rows for one gene are a few dozen out of
millions, so this script streams the archive once, keeps only the rows whose phenotype or
gene id contains the requested gene, and writes them as a flat table.

Members may be Parquet (the SuSiE summaries and ``signif_pairs``) or gzipped text (the
``eGenes``/``sGenes`` tables). Both are handled.

**Outer compression is sniffed, not assumed.** GTEx is inconsistent here: the archives
under ``single-tissue-cis-qtl/`` are gzip streams named ``.tar``, while those under
``susie-qtl/`` are plain tars with the same extension. Opening one in the other's mode
fails with ``not a gzip file`` or ``invalid header``, so the first two bytes are read and
the mode chosen from them.

Only aggregate QTL statistics are read; GTEx individual-level data are not touched.

Usage:
    python3 scripts/fetch_gtex_qtl_for_gene.py \\
        --url https://storage.googleapis.com/adult-gtex/bulk-qtl/v10/susie-qtl/GTEx_v10_SuSiE_sQTL.tar \\
        --gene ENSG00000130635 \\
        --member-filter SuSiE_summary \\
        --out data/gtex-dose-anchor-qtl/susie_sqtl_col5a1.tsv
"""

from __future__ import annotations

import argparse
import gzip
import io
import sys
import tarfile
import urllib.request

# Columns that may carry the gene or phenotype identifier, in the order they are tried.
ID_COLUMNS = ("phenotype_id", "gene_id")


def tissue_of(member_name: str) -> str:
    """GTEx names every member ``<Tissue>.v10.<kind>...``; the tissue is the first field."""
    return member_name.split("/")[-1].split(".")[0]


def rows_from_parquet(blob: bytes, gene: str) -> tuple[list[str], list[list[str]]]:
    import pyarrow.parquet as pq

    table = pq.read_table(io.BytesIO(blob))
    names = list(table.schema.names)
    id_column = next((c for c in ID_COLUMNS if c in names), names[0])
    values = table.column(id_column).to_pylist()
    keep = [i for i, value in enumerate(values) if gene in str(value)]
    if not keep:
        return names, []
    picked = table.take(keep).to_pydict()
    return names, [
        [str(picked[column][i]) for column in names] for i in range(len(keep))
    ]


def rows_from_text(blob: bytes, gene: str, gzipped: bool) -> tuple[list[str], list[list[str]]]:
    text = gzip.decompress(blob).decode() if gzipped else blob.decode()
    lines = text.splitlines()
    if not lines:
        return [], []
    names = lines[0].split("\t")
    return names, [line.split("\t") for line in lines[1:] if gene in line]


GZIP_MAGIC = b"\x1f\x8b"


def streaming_mode(fileobj) -> tuple[str, object]:
    """Return the tarfile streaming mode for ``fileobj`` and the object to read it from.

    The first two bytes are consumed to sniff gzip, so a buffered reader is returned that
    still yields them. ``fileobj`` must therefore not be read directly afterwards.
    """
    buffered = io.BufferedReader(fileobj if hasattr(fileobj, "readinto") else io.BufferedReader(fileobj))
    head = buffered.peek(2)[:2]
    return ("r|gz" if head == GZIP_MAGIC else "r|"), buffered


def harvest(fileobj, gene: str, member_filter: str, log=sys.stderr):
    """Stream a tar and return ``(column_names, rows)`` with a leading ``tissue`` column."""
    header: list[str] | None = None
    rows: list[list[str]] = []
    mode, stream = streaming_mode(fileobj)
    print(f"opening archive as {mode}", file=log)
    with tarfile.open(fileobj=stream, mode=mode) as archive:
        for member in archive:
            if not member.isfile():
                continue
            name = member.name.split("/")[-1]
            if member_filter and member_filter not in name:
                continue
            blob = archive.extractfile(member).read()
            if name.endswith(".parquet"):
                names, found = rows_from_parquet(blob, gene)
            elif name.endswith(".gz"):
                names, found = rows_from_text(blob, gene, gzipped=True)
            elif name.endswith((".txt", ".tsv")):
                names, found = rows_from_text(blob, gene, gzipped=False)
            else:
                print(f"skipping {name}: unrecognised extension", file=log)
                continue
            if header is None and names:
                header = names
            elif names and names != header:
                raise ValueError(
                    f"{name} has columns {names}, which differ from the first member's "
                    f"{header}; the outputs cannot be concatenated"
                )
            tissue = tissue_of(member.name)
            rows.extend([tissue] + row for row in found)
            print(f"{tissue}\t{len(found)}", file=log, flush=True)
    return (["tissue"] + (header or [])), rows


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", required=True, help="public GTEx release tar")
    parser.add_argument("--gene", required=True, help="Ensembl gene id, unversioned")
    parser.add_argument(
        "--member-filter",
        default="",
        help="only members whose file name contains this string, e.g. SuSiE_summary or sGenes",
    )
    parser.add_argument("--out", required=True)
    args = parser.parse_args(argv)

    with urllib.request.urlopen(urllib.request.Request(args.url)) as response:
        header, rows = harvest(response, args.gene, args.member_filter)

    with open(args.out, "w") as handle:
        handle.write("\t".join(header) + "\n")
        for row in rows:
            handle.write("\t".join(row) + "\n")
    print(f"wrote {len(rows)} rows for {args.gene} to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
