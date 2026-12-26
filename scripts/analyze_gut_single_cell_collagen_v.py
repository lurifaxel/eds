#!/usr/bin/env python3
"""Issue 214, single-cell part: COL5A1/COL5A2 in gut cell populations versus skin fibroblasts.

The rules are in research/issue-214-single-cell-prespecification.md and were committed before
any gene value was read. In short: raw RNA counts only; accessibility-only nuclei and predicted
doublets excluded; donor-level pseudobulk CPM per cell type with at least 30 nuclei per donor
and cell type; the primary reading is the gut Fibroblast COL5A1 CPM against the mean of the
two skin tissues' Fibroblast values, with the same exhaustive bands as the bulk comparison
(>= 0.25 supports, <= 0.10 does not, between is inconclusive); a tissue with fewer than two
qualifying fibroblast donors is not assessable. COL5A2 is exploratory. Descriptive tables
carry no p-values.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

import h5py
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from analyze_gut_collagen_v_expression import classify  # noqa: E402  (the bulk comparison's bands)

GENES = ("COL5A1", "COL5A2", "COL1A1")
GUT = ("Stomach", "Small_Intestine_Terminal_Ileum", "Colon_Sigmoid", "Colon_Transverse")
SKIN = ("Skin_Sun_Exposed_Lower_leg", "Skin_Not_Sun_Exposed_Suprapubic")
PRIMARY_CELLTYPE = "Fibroblast"
MIN_NUCLEI = 30
MIN_DONORS = 2
CHUNK_ROWS = 4000


def _decode(values):
    return np.array([v.decode() if isinstance(v, bytes) else str(v) for v in values], dtype=object)


def _categorical(group):
    categories = _decode(group["categories"][:])
    return categories[group["codes"][:]]


def load_tissue(path, genes=GENES):
    """Read one tissue file into per-nucleus arrays, never holding the whole matrix at once.

    Returns gene counts (raw), the summed raw RNA counts per nucleus, donor, cell type and the
    mask of nuclei that are kept. Only RNA features are used; ATAC peaks are ignored.
    """
    with h5py.File(path, "r") as handle:
        var = handle["var"]
        names = _decode(var[var.attrs["_index"]][:])
        is_rna = _categorical(var["modality"]) == "RNA"
        column = {g: int(np.flatnonzero(names == g)[0]) for g in genes}
        obs = handle["obs"]
        donor = _categorical(obs["donorID"])
        celltype = _categorical(obs["CelltypeBroad"])
        modality = _categorical(obs["modality"])
        doublet = obs["predicted_doublet"]
        flagged = np.asarray(doublet["values"][:], dtype=bool) & ~np.asarray(doublet["mask"][:], dtype=bool)
        n = len(donor)
        raw = handle["layers/raw"]
        indptr = raw["indptr"][:]
        gene_counts = {g: np.zeros(n) for g in genes}
        rna_total = np.zeros(n)
        for start in range(0, n, CHUNK_ROWS):
            stop = min(start + CHUNK_ROWS, n)
            lo, hi = int(indptr[start]), int(indptr[stop])
            indices = raw["indices"][lo:hi]
            data = raw["data"][lo:hi].astype(np.float64)
            rows = np.repeat(np.arange(stop - start), np.diff(indptr[start:stop + 1]))
            rna = is_rna[indices]
            rna_total[start:stop] = np.bincount(rows[rna], weights=data[rna], minlength=stop - start)
            for g, col in column.items():
                hit = indices == col
                gene_counts[g][start:stop] = np.bincount(rows[hit], weights=data[hit], minlength=stop - start)
    keep = (modality != "accessibility-only") & ~flagged
    return {"gene_counts": gene_counts, "rna_total": rna_total, "donor": donor,
            "celltype": celltype, "keep": keep}


def pseudobulk(tissue, gene, min_nuclei=MIN_NUCLEI):
    """celltype -> {donor: {"cpm": float, "nuclei": int}} for qualifying donor-by-celltype groups."""
    out = {}
    keep = tissue["keep"]
    for ct in sorted(set(tissue["celltype"][keep])):
        in_ct = keep & (tissue["celltype"] == ct)
        for d in sorted(set(tissue["donor"][in_ct])):
            sel = in_ct & (tissue["donor"] == d)
            n = int(sel.sum())
            if n < min_nuclei:
                continue
            total = tissue["rna_total"][sel].sum()
            if total <= 0:
                continue
            cpm = 1e6 * tissue["gene_counts"][gene][sel].sum() / total
            out.setdefault(ct, {})[d] = {"cpm": float(cpm), "nuclei": n}
    return out


def tissue_value(donors, min_donors=MIN_DONORS):
    """Mean of donor CPMs, or None when too few donors qualify (not assessable)."""
    if donors is None or len(donors) < min_donors:
        return None
    return float(np.mean([v["cpm"] for v in donors.values()]))


def skin_reference(skin_values):
    """Mean of the skin tissues' fibroblast values; None if either is not assessable."""
    if any(v is None for v in skin_values):
        return None
    return float(np.mean(skin_values))


def reading(gut_value, reference):
    if gut_value is None or reference is None:
        return "not_assessable"
    if reference <= 0:
        return "not_assessable"
    return classify(gut_value / reference)


def shares(tissue, gene):
    """Descriptive: each cell type's share of the tissue's gene counts against its share of nuclei."""
    keep = tissue["keep"]
    counts = tissue["gene_counts"][gene]
    total_counts = counts[keep].sum()
    total_nuclei = int(keep.sum())
    out = {}
    for ct in sorted(set(tissue["celltype"][keep])):
        sel = keep & (tissue["celltype"] == ct)
        c_share = float(counts[sel].sum() / total_counts) if total_counts > 0 else None
        n_share = float(sel.sum() / total_nuclei)
        out[ct] = {"nuclei": int(sel.sum()), "share_of_nuclei": n_share,
                   "share_of_counts": c_share,
                   "enrichment": (c_share / n_share) if c_share is not None and n_share > 0 else None}
    return out


def file_sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def analyse(tissues):
    """tissues: name -> loaded tissue. Returns the full result structure."""
    result = {"tissues": {}, "readings": {}}
    fib = {}
    for name, tissue in tissues.items():
        entry = {"nuclei_kept": int(tissue["keep"].sum()),
                 "donors": sorted(set(tissue["donor"][tissue["keep"]])), "genes": {}}
        for gene in GENES:
            pb = pseudobulk(tissue, gene)
            entry["genes"][gene] = {
                "pseudobulk": pb,
                "fibroblast_value": tissue_value(pb.get(PRIMARY_CELLTYPE)),
                "shares": shares(tissue, gene)}
            if gene in ("COL5A1", "COL5A2"):
                fib[(name, gene)] = entry["genes"][gene]["fibroblast_value"]
        result["tissues"][name] = entry
    for gene in ("COL5A1", "COL5A2"):
        ref = skin_reference([fib.get((s, gene)) for s in SKIN])
        per = {}
        for g in GUT:
            v = fib.get((g, gene))
            per[g] = {"fibroblast_cpm": v, "skin_reference_cpm": ref,
                      "ratio": (v / ref) if v is not None and ref else None,
                      "reading": reading(v, ref)}
        result["readings"][gene] = {"prespecified" if gene == "COL5A1" else "exploratory": per}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dir", default="data/issue-214-single-cell")
    parser.add_argument("--json-out")
    args = parser.parse_args()
    tissues = {}
    for name in GUT + SKIN:
        path = Path(args.dir) / f"CZI_{name}.h5ad"
        print(f"reading {name} ...", file=sys.stderr)
        tissues[name] = load_tissue(path)
    result = analyse(tissues)
    text = json.dumps(result, indent=2, default=str)
    if args.json_out:
        Path(args.json_out).write_text(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
