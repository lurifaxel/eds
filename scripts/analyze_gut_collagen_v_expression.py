#!/usr/bin/env python3
"""Issue #214: is collagen V expressed in gut tissue near skin levels?

Everything that decides the reading is fixed here, in code, before any gut value is
looked at. The three choices that could otherwise be made after the fact:

* The skin reference is the MEAN of the two skin tissues' median TPM (sun-exposed lower
  leg and not-sun-exposed suprapubic). Not the larger, not the smaller.
* The PRIMARY tissues are the bulk gut tissues named in the issue; whether each sample
  spans the whole wall was not verified, so "whole wall" is not claimed. The sub-layer
  tissues (mucosa, muscularis), the omentum and the gastro-oesophageal junction are
  SECONDARY and exploratory, and do not enter the primary reading. The junction was
  moved from primary to secondary AFTER the first run, on review, because GTEx describes
  its specimen as muscularis propria, not a bulk wall sample; the reading is unchanged
  either way and the move is recorded in the report. Visceral omentum is adipose tissue; it is
  carried as an exploratory comparison only and says nothing about the peritoneum or mesothelium,
  for which GTEx has no sample.
* The reading is made per tissue. There is no pooled verdict across tissues, because
  tissues differ in composition and a pool would hide which one drives it.

Bands (from the issue, exhaustive): ratio >= 0.25 supports plausibility, <= 0.10 does
not, and anything between is INCONCLUSIVE and stays that way. The issue prespecified them
for COL5A1 only; applying them to COL5A2 is EXPLORATORY. They are plausibility conventions,
not validated cut-offs, and conclusions are limited to relative bulk RNA.
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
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
           "Colon_Transverse")
SECONDARY = ("Esophagus_Gastroesophageal_Junction",
             "Stomach_Mucosa", "Stomach_Muscularis", "Colon_Transverse_Mucosa",
             "Colon_Transverse_Muscularis", "Esophagus_Mucosa", "Esophagus_Muscularis",
             "Adipose_Visceral_Omentum")
FIBROBLAST = "Cells_Cultured_fibroblasts"
# The file as retrieved on 2026-12-25 for the dose-anchor work (registry S588). The reader
# refuses to proceed on any other bytes, so a changed or truncated download cannot
# silently feed the reading.
EXPECTED_SHA256 = "b951fd32aae5cad48435026e07225860596a411a75efd0519e00f330b7a98294"
SUPPORTS = 0.25
DOES_NOT = 0.10


def file_sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_median_tpm(path, expected_sha256=EXPECTED_SHA256):
    """gene id (version stripped) -> {tissue: median TPM}.

    Verifies the checksum first (pass None only for synthetic test files), then checks the
    header names the columns it needs and every row has exactly as many fields as the
    header, before any value is used.
    """
    if expected_sha256 is not None:
        found = file_sha256(path)
        if found != expected_sha256:
            raise ValueError(f"checksum mismatch: expected {expected_sha256}, found {found}")
    opener = gzip.open if str(path).endswith(".gz") else open
    wanted = {v for v in GENES.values()}
    table = {}
    with opener(path, "rt") as handle:
        handle.readline()
        handle.readline()
        header = handle.readline().rstrip("\n").split("\t")
        duplicated = sorted({t for t in header if header.count(t) > 1})
        if duplicated:
            raise ValueError(f"duplicate column names in the header: {duplicated}")
        if header[:2] != ["Name", "Description"]:
            raise ValueError(f"unexpected leading columns: {header[:2]}")
        tissues = header[2:]
        needed = set(PRIMARY) | set(SECONDARY) | set(SKIN_REFERENCE) | {FIBROBLAST}
        absent = needed - set(tissues)
        if absent:
            raise ValueError(f"tissues absent from the header: {sorted(absent)}")
        for number, line in enumerate(handle, start=4):
            fields = line.rstrip("\n").split("\t")
            if len(fields) != len(header):
                raise ValueError(f"row {number} has {len(fields)} fields, header has {len(header)}")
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
