"""Compare transcript detection in conservative peritoneal cell proxies."""

import argparse
import gzip
import json
from pathlib import Path

import numpy as np
from scipy.io import mmread

LIBRARIES = ("GSM3755693_QSL", "GSM3755694_A2", "GSM3755695_A3")
FIBRO = ("DCN", "LUM", "COL1A1", "COL1A2")
MESO = ("WT1", "MSLN", "UPK3B")
CONTROLS = ("RPLP0", "PPIA")
TARGETS = ("COL5A1", "COL5A2")


def read_lines(path):
    with gzip.open(path, "rt") as handle:
        return [line.rstrip("\n").split("\t") for line in handle]


def inspect_matrix(matrix, features, barcodes):
    if matrix.shape != (len(features), len(barcodes)):
        raise ValueError("Matrix dimensions differ from features or barcodes")
    if len(set(row[0] for row in features)) != len(features):
        raise ValueError("Duplicate feature identifiers")
    if len(set(row[0] for row in barcodes)) != len(barcodes):
        raise ValueError("Duplicate barcodes")
    original_nnz = matrix.nnz
    matrix = matrix.tocsc()
    if matrix.nnz != original_nnz:
        raise ValueError("Duplicate matrix coordinates")
    values = matrix.data
    if not np.all(np.isfinite(values)) or np.any(values < 0):
        raise ValueError("Invalid counts")
    if np.any(values != np.floor(values)):
        raise ValueError("Counts are not integers")
    matrix.eliminate_zeros()
    symbols = [row[1] for row in features]
    required = FIBRO + MESO + CONTROLS + TARGETS + ("PTPRC", "PECAM1")
    if any(symbols.count(gene) != 1 for gene in required):
        raise ValueError("Required symbols missing or ambiguous")
    positions = {gene: symbols.index(gene) for gene in required}
    mito = [i for i, symbol in enumerate(symbols) if symbol.startswith("MT-")]
    if not mito:
        raise ValueError("No mitochondrial features")
    total = np.asarray(matrix.sum(axis=0)).ravel()
    mitochondrial = np.asarray(matrix[mito, :].sum(axis=0)).ravel()
    fraction = np.divide(mitochondrial, total, out=np.ones_like(total, dtype=float), where=total > 0)
    quality = (np.diff(matrix.indptr) >= 200) & (fraction <= 0.30)

    def detected(gene):
        return matrix.getrow(positions[gene]).toarray().ravel() > 0

    def score(genes):
        return np.sum([detected(gene) for gene in genes], axis=0)

    fibro = score(FIBRO) >= 2
    meso = score(MESO) >= 2
    eligible = quality & ~detected("PTPRC") & ~detected("PECAM1")
    groups = {"fibroblast": eligible & fibro & ~meso, "mesothelial": eligible & meso & ~fibro}
    for mask in groups.values():
        if np.count_nonzero(mask) < 20:
            raise ValueError("Fewer than 20 cells in a proxy group")
        if max(np.mean(detected(gene)[mask]) for gene in CONTROLS) < 0.5:
            raise ValueError("Housekeeping detection control failed")
    result = {
        label: {
            "cells": int(np.count_nonzero(mask)),
            "detection": {gene: float(np.mean(detected(gene)[mask])) for gene in TARGETS},
            "controls": {gene: float(np.mean(detected(gene)[mask])) for gene in CONTROLS},
        }
        for label, mask in groups.items()
    }
    result["quality"] = {
        "input_cells": int(matrix.shape[1]),
        "quality_cells": int(np.count_nonzero(quality)),
        "eligible_cells": int(np.count_nonzero(eligible)),
    }
    return result


def summarize(results):
    """Return coarse intervals to avoid exposing library values in summaries."""
    if len(results) != len(LIBRARIES):
        raise ValueError("All tissue libraries are required")
    summary = {}
    for label in ("fibroblast", "mesothelial"):
        summary[label] = {}
        for gene in TARGETS:
            values = [result[label]["detection"][gene] for result in results]
            median = float(np.median(values))
            summary[label][gene] = {
                "median_interval": [float(np.floor(median * 10) / 10),
                                    float(np.ceil(median * 10) / 10)],
                "range_interval": [float(np.floor(min(values) * 10) / 10),
                                   float(np.ceil(max(values) * 10) / 10)],
                "positive_in_all_libraries": all(value > 0 for value in values),
            }
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, required=True)
    parser.add_argument("--local-detail", type=Path)
    args = parser.parse_args()
    results = []
    for library in LIBRARIES:
        features = read_lines(args.input_dir / f"{library}features.tsv.gz")
        barcodes = read_lines(args.input_dir / f"{library}barcodes.tsv.gz")
        with gzip.open(args.input_dir / f"{library}matrix.mtx.gz", "rb") as handle:
            matrix = mmread(handle, spmatrix=True)
        results.append(inspect_matrix(matrix, features, barcodes))
        del matrix
    if args.local_detail:
        args.local_detail.write_text(json.dumps(dict(zip(LIBRARIES, results)), indent=2) + "\n")
    print(json.dumps(summarize(results), indent=2))


if __name__ == "__main__":
    main()
