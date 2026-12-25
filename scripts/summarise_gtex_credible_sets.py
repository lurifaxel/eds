#!/usr/bin/env python3
"""Summarise GTEx SuSiE credible sets for one gene: which variant leads, where, how often.

Input is the flat table written by ``fetch_gtex_qtl_for_gene.py``. The questions this
answers are the ones that decide whether a QTL is a usable dose handle:

* per tissue, the highest-PIP variant and the size of its credible set;
* per variant, how many tissues place it in a credible set at or above a PIP threshold,
  which is the evidence that one variant, rather than a linkage block, is responsible.

A credible set of size one with a PIP near one means the data single out that variant. It
does not mean the variant is causal for anything downstream: fine-mapping assigns
responsibility within a locus for the measured molecular trait and nothing more.

Usage:
    python3 scripts/summarise_gtex_credible_sets.py \\
        --table data/gtex-dose-anchor-qtl/susie_sqtl_col5a1.tsv --pip-threshold 0.5
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import defaultdict


def load(path: str) -> list[dict]:
    with open(path) as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def leads_per_tissue(rows: list[dict]) -> dict[str, dict]:
    """Highest-PIP row for each tissue.

    Keyed on tissue alone, so a tissue with credible sets for several phenotypes contributes
    only its single best row here. Use ``tissues_per_variant`` for breadth across phenotypes.
    """
    best: dict[str, dict] = {}
    for row in rows:
        key = row["tissue"]
        if key not in best or float(row["pip"]) > float(best[key]["pip"]):
            best[key] = row
    return best


def tissues_per_variant(rows: list[dict], threshold: float) -> dict[str, list[str]]:
    hits: dict[str, set[str]] = defaultdict(set)
    for row in rows:
        if float(row["pip"]) >= threshold:
            hits[row["variant_id"]].add(row["tissue"])
    return {variant: sorted(tissues) for variant, tissues in hits.items()}


def summarise(rows: list[dict], threshold: float) -> dict:
    leads = leads_per_tissue(rows)
    breadth = tissues_per_variant(rows, threshold)
    ranked = sorted(breadth.items(), key=lambda item: (-len(item[1]), item[0]))
    return {
        "rows": len(rows),
        "tissues_with_any_credible_set": len(leads),
        "pip_threshold": threshold,
        "leads_per_tissue": {
            tissue: {
                "variant_id": row["variant_id"],
                "pip": float(row["pip"]),
                "cs_size": int(row["cs_size"]),
                "af": float(row["af"]) if row.get("af") else None,
                "phenotype_id": row.get("phenotype_id"),
            }
            for tissue, row in sorted(
                leads.items(), key=lambda item: -float(item[1]["pip"])
            )
        },
        "variants_by_tissue_breadth": [
            {"variant_id": variant, "n_tissues": len(tissues), "tissues": tissues}
            for variant, tissues in ranked
        ],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--table", required=True)
    parser.add_argument("--pip-threshold", type=float, default=0.5)
    parser.add_argument("--json-out")
    args = parser.parse_args(argv)

    result = summarise(load(args.table), args.pip_threshold)
    text = json.dumps(result, indent=2)
    if args.json_out:
        with open(args.json_out, "w") as handle:
            handle.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
