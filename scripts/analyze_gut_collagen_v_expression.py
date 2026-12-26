#!/usr/bin/env python3
"""Issue #214: is collagen V expressed in gut tissue near skin levels?

Everything that decides the reading is fixed here, in code, before any gut value is
looked at. The three choices that could otherwise be made after the fact:

* The skin reference is the MEAN of the two skin tissues' median TPM (sun-exposed lower
  leg and not-sun-exposed suprapubic). Not the larger, not the smaller.
* The PRIMARY tissues are the whole-wall bulk tissues named in the issue. The sub-layer
  tissues (mucosa, muscularis) and the omentum are SECONDARY and exploratory, and do not
  enter the primary reading. GTEx has no peritoneum or mesothelium sample, so omentum
  adipose is the nearest proxy and is labelled as one.
* The reading is made per tissue. There is no pooled verdict across tissues, because
  tissues differ in composition and a pool would hide which one drives it.

Bands (from the issue, exhaustive): ratio >= 0.25 supports plausibility, <= 0.10 does
not, and anything between is INCONCLUSIVE and stays that way.
"""

from __future__ import annotations

import argparse
import gzip
import json
import sys

GENES = {
    "COL5A1": "ENSG00000130635",
    "COL5A2": "ENSG00000204262",
    "COL1A1": "ENSG00000108821",
    "COL3A1": "ENSG00000168542",
}
SKIN_REFERENCE = ("Skin_Sun_Exposed_Lower_leg", "Skin_Not_Sun_Exposed_Suprapubic")
PRIMARY = ("Stomach", "Small_Intestine_Terminal_Ileum", "Colon_Sigmoid",
           "Colon_Transverse", "Esophagus_Gastroesophageal_Junction")
SECONDARY = ("Stomach_Mucosa", "Stomach_Muscularis", "Colon_Transverse_Mucosa",
             "Colon_Transverse_Muscularis", "Esophagus_Mucosa", "Esophagus_Muscularis",
             "Adipose_Visceral_Omentum")
FIBROBLAST = "Cells_Cultured_fibroblasts"
SUPPORTS = 0.25
DOES_NOT = 0.10


def read_median_tpm(path):
    """gene id (version stripped) -> {tissue: median TPM}."""
    opener = gzip.open if str(path).endswith(".gz") else open
    wanted = {v for v in GENES.values()}
    table = {}
    with opener(path, "rt") as handle:
        handle.readline()
        handle.readline()
        header = handle.readline().rstrip("\n").split("\t")
        tissues = header[2:]
        for line in handle:
            fields = line.rstrip("\n").split("\t")
            gene = fields[0].split(".")[0]
            if gene in wanted:
                table[gene] = {t: float(v) for t, v in zip(tissues, fields[2:])}
    missing = wanted - set(table)
    if missing:
        raise ValueError(f"genes absent from the table: {sorted(missing)}")
    return table


def skin_reference(values):
    """Mean of the two skin tissues, fixed in advance."""
    return sum(values[t] for t in SKIN_REFERENCE) / len(SKIN_REFERENCE)


def classify(ratio):
    """The exhaustive reading. Boundaries belong to the decisive bands."""
    if ratio >= SUPPORTS:
        return "supports"
    if ratio <= DOES_NOT:
        return "does_not_support"
    return "inconclusive"


def analyse(table, tissues):
    out = {}
    for name, gene in GENES.items():
        values = table[gene]
        ref = skin_reference(values)
        out[name] = {
            "skin_reference_tpm": ref,
            "tissues": {
                t: {"tpm": values[t],
                    "ratio_to_skin": (values[t] / ref) if ref > 0 else None}
                for t in tissues
            },
        }
    for t in tissues:
        for name in ("COL5A1", "COL5A2"):
            r = out[name]["tissues"][t]["ratio_to_skin"]
            out[name]["tissues"][t]["reading"] = classify(r) if r is not None else None
        c1 = table[GENES["COL1A1"]][t]
        out["COL5A1"]["tissues"][t]["col5a1_to_col1a1"] = (
            table[GENES["COL5A1"]][t] / c1 if c1 > 0 else None)
    skin_c1 = skin_reference(table[GENES["COL1A1"]])
    out["COL5A1"]["skin_col5a1_to_col1a1"] = (
        skin_reference(table[GENES["COL5A1"]]) / skin_c1 if skin_c1 > 0 else None)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--median-tpm", default="data/gtex-dose-anchor-qtl/gene_median_tpm.gct.gz")
    parser.add_argument("--json-out")
    args = parser.parse_args()
    table = read_median_tpm(args.median_tpm)
    tissues = list(PRIMARY) + list(SECONDARY) + [FIBROBLAST] + list(SKIN_REFERENCE)
    result = {"primary": analyse(table, PRIMARY),
              "secondary": analyse(table, SECONDARY + (FIBROBLAST,))}
    text = json.dumps(result, indent=2)
    if args.json_out:
        with open(args.json_out, "w") as handle:
            handle.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
