#!/usr/bin/env python3
"""Summarize the frozen target panel in local GSE185129 processed tables."""

import argparse
import csv
import gzip
import hashlib
import io
import json
import math
import re
import statistics
import tarfile
from datetime import datetime, timezone
from pathlib import Path


SERIES = "GSE185129"
ARCHIVE = "GSE185129_RAW.tar"
SOFT = "GSE185129_family.soft.gz"
TARGETS = {
    "COL5A1": "ENSG00000130635",
    "COL5A2": "ENSG00000204262",
    "COL1A1": "ENSG00000108821",
    "COL1A2": "ENSG00000164692",
    "COL3A1": "ENSG00000168542",
    "COL11A1": "ENSG00000060718",
    "COL11A2": "ENSG00000204248",
    "ZNF469": "ENSG00000225614",
    "ELN": "ENSG00000049540",
    "NQO1": "ENSG00000181019",
    "SLC7A11": "ENSG00000151012",
    "NFE2L2": "ENSG00000116044",
}
EXPECTED_LIBRARIES = {
    "GSM5606844": (1, "untreated"),
    "GSM5606845": (1, "siScramble"),
    "GSM5606846": (1, "siNrf2_1"),
    "GSM5606847": (1, "siNrf2_2"),
    "GSM5606848": (1, "siNrf2_3"),
    "GSM5606849": (2, "untreated"),
    "GSM5606850": (2, "siScramble"),
    "GSM5606851": (2, "siNrf2_1"),
    "GSM5606852": (2, "siNrf2_2"),
    "GSM5606853": (2, "siNrf2_3"),
    "GSM5606854": (3, "untreated"),
    "GSM5606855": (3, "siScramble"),
    "GSM5606856": (3, "siNrf2_1"),
    "GSM5606857": (3, "siNrf2_2"),
}
PRIMARY_CONTRASTS = ("siNrf2_1", "siNrf2_2")


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def parse_soft(path):
    text = gzip.open(path, "rt", encoding="utf-8").read()
    blocks = re.split(r"(?=^\^SAMPLE = )", text, flags=re.MULTILINE)
    samples = {}
    for block in blocks:
        gsm_match = re.search(r"^!Sample_geo_accession = (GSM\d+)$", block, re.MULTILINE)
        if not gsm_match:
            continue
        gsm = gsm_match.group(1)
        title_match = re.search(r"^!Sample_title = (.+)$", block, re.MULTILINE)
        cell_match = re.search(r"^!Sample_characteristics_ch1 = cell type: (.+)$", block, re.MULTILINE)
        treatment_match = re.search(r"^!Sample_characteristics_ch1 = treatment: (.+)$", block, re.MULTILINE)
        if not title_match or not cell_match or not treatment_match:
            raise ValueError(f"Incomplete sample metadata for {gsm}")
        title = title_match.group(1)
        match = re.fullmatch(r"Donor([1-3])_(untreated|siScramble|siNrf2_[1-3])", title)
        if not match:
            raise ValueError(f"Unexpected sample title: {title}")
        samples[gsm] = {
            "title": title,
            "donor": int(match.group(1)),
            "condition": match.group(2),
            "cell_type": cell_match.group(1),
            "treatment": treatment_match.group(1),
        }
    if set(samples) != set(EXPECTED_LIBRARIES):
        raise ValueError("SOFT samples do not match the prespecified 14-library map")
    for gsm, expected in EXPECTED_LIBRARIES.items():
        sample = samples[gsm]
        if (sample["donor"], sample["condition"]) != expected:
            raise ValueError(f"Unexpected donor/condition mapping for {gsm}")
    return samples


def read_target_values(path):
    values = {}
    scale_summary = {"rows": 0, "negative_values": 0, "non_integer_values": 0, "minimum": None, "maximum": None}
    with tarfile.open(path, "r") as archive:
        members = [member for member in archive.getmembers() if member.isfile()]
        if len(members) != len(EXPECTED_LIBRARIES):
            raise ValueError(f"Expected 14 sample files, found {len(members)}")
        for member in members:
            gsm_match = re.match(r"(GSM\d+)_counts_normalized_annot_lib\d+\.txt\.gz$", Path(member.name).name)
            if not gsm_match:
                raise ValueError(f"Unexpected archive member: {member.name}")
            gsm = gsm_match.group(1)
            if gsm not in EXPECTED_LIBRARIES:
                raise ValueError(f"Unexpected sample file: {gsm}")
            stream = io.TextIOWrapper(gzip.GzipFile(fileobj=archive.extractfile(member)), encoding="utf-8")
            reader = csv.DictReader(stream, delimiter="\t")
            if not reader.fieldnames or len(reader.fieldnames) != 10:
                raise ValueError(f"Unexpected table columns for {gsm}")
            value_column = reader.fieldnames[-1]
            found = {}
            for row in reader:
                raw_value = row[value_column]
                numeric_value = float(raw_value.replace(",", "."))
                scale_summary["rows"] += 1
                scale_summary["negative_values"] += numeric_value < 0
                scale_summary["non_integer_values"] += not numeric_value.is_integer()
                scale_summary["minimum"] = numeric_value if scale_summary["minimum"] is None else min(scale_summary["minimum"], numeric_value)
                scale_summary["maximum"] = numeric_value if scale_summary["maximum"] is None else max(scale_summary["maximum"], numeric_value)
                if row.get("symbol") in TARGETS:
                    symbol = row["symbol"]
                    if symbol in found:
                        raise ValueError(f"Duplicate target symbol {symbol} in {gsm}")
                    if row["id"] != TARGETS[symbol]:
                        raise ValueError(f"Unexpected Ensembl ID for {symbol} in {gsm}")
                    found[symbol] = {"value": numeric_value, "raw": raw_value, "id": row["id"]}
            if set(found) != set(TARGETS):
                raise ValueError(f"Missing targets in {gsm}: {sorted(set(TARGETS) - set(found))}")
            values[gsm] = found
    if set(values) != set(EXPECTED_LIBRARIES):
        raise ValueError("Archive samples do not match the expected 14-library map")
    return values, scale_summary


def summarize(samples, values):
    donor_map = {}
    for gsm, sample in samples.items():
        donor_map.setdefault(sample["donor"], {})[sample["condition"]] = gsm
    if sorted(donor_map) != [1, 2, 3]:
        raise ValueError("Expected three donors")
    results = {}
    for symbol in TARGETS:
        contrast_results = {}
        for contrast in PRIMARY_CONTRASTS:
            donor_effects = []
            for donor in (1, 2, 3):
                donor_samples = donor_map[donor]
                control_gsm = donor_samples["siScramble"]
                treated_gsm = donor_samples[contrast]
                control_value = values[control_gsm][symbol]["value"]
                treated_value = values[treated_gsm][symbol]["value"]
                donor_effects.append({
                    "donor": donor,
                    "control_gsm": control_gsm,
                    "treated_gsm": treated_gsm,
                    "control_submitted_value": control_value,
                    "treated_submitted_value": treated_value,
                    "paired_difference_submitted_scale": treated_value - control_value,
                })
            differences = [row["paired_difference_submitted_scale"] for row in donor_effects]
            mean_difference = statistics.mean(differences)
            contrast_results[contrast] = {
                "donor_effects": donor_effects,
                "mean_paired_difference_submitted_scale": mean_difference,
                "sd_paired_difference_submitted_scale": statistics.stdev(differences),
                "direction_concordance": sum(value > 0 for value in differences),
                "conditional_geometric_fold_change_if_log2": 2 ** mean_difference,
            }
        results[symbol] = {
            "ensembl_id": TARGETS[symbol],
            "library_values": {
                gsm: values[gsm][symbol]["value"] for gsm in EXPECTED_LIBRARIES
            },
            "contrasts_vs_matched_siScramble": contrast_results,
        }
    return results


def build_report(data_dir):
    archive_path = data_dir / ARCHIVE
    soft_path = data_dir / SOFT
    for path in (archive_path, soft_path):
        if not path.is_file():
            raise FileNotFoundError(path)
    samples = parse_soft(soft_path)
    values, scale_summary = read_target_values(archive_path)
    table_results = summarize(samples, values)
    scale_check = {}
    for si, paper_fc in (("siNrf2_1", -10.791), ("siNrf2_2", -8.550)):
        delta = table_results["NFE2L2"]["contrasts_vs_matched_siScramble"][si][
            "mean_paired_difference_submitted_scale"
        ]
        scale_check[si] = {
            "published_signed_reciprocal_fold_change": paper_fc,
            "reconstructed_signed_reciprocal_fold_change_if_log2": -(2 ** -delta),
        }
    return {
        "dataset": SERIES,
        "retrieved_utc": datetime.now(timezone.utc).isoformat(),
        "sources": {
            "geo_series": "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE185129",
            "archive_url": "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE185nnn/GSE185129/suppl/GSE185129_RAW.tar",
            "soft_url": "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE185nnn/GSE185129/soft/GSE185129_family.soft.gz",
            "archive": {"filename": ARCHIVE, "bytes": archive_path.stat().st_size, "sha256": sha256(archive_path)},
            "soft": {"filename": SOFT, "bytes": soft_path.stat().st_size, "sha256": sha256(soft_path)},
            "article": "https://doi.org/10.1016/j.jid.2022.07.034",
        },
        "sample_metadata": samples,
        "primary_design": {
            "donors": 3,
            "primary_conditions": ["siScramble", *PRIMARY_CONTRASTS],
            "contrasts": ["siNrf2_1 vs matched donor siScramble", "siNrf2_2 vs matched donor siScramble"],
            "untreated_control_role": "Separate control; excluded from primary contrasts.",
            "extra_libraries": ["GSM5606848", "GSM5606853"],
            "extra_library_role": "siNrf2_3; excluded from frozen primary contrasts because the article specifies siNrf2_1 and siNrf2_2 RNA-seq.",
        },
        "scale_assessment": {
            "observed": scale_summary,
            "interpretation": "Every parsed value is non-integer and some are negative, which rules out raw integer counts.",
            "geo_claim": "GEO processing metadata call the files raw gene counts, conflicting with deposited numeric values and filenames.",
            "best_supported_interpretation": "Log2-like normalized abundance is strongly suggested, not exactly documented.",
            "validation": "The published signed reciprocal fold changes for NFE2L2 are close to those reconstructed as 2^(-mean paired difference): " + json.dumps(scale_check, sort_keys=True),
            "inference": "No DE model, standard errors, P values, or adjusted P values were calculated from deposited values.",
        },
        "scale_check": scale_check,
        "targets": table_results,
        "limitations": [
            "The archive values do not provide documented raw counts or an exact transformation recipe.",
            "Conditional geometric fold changes depend on interpreting submitted values as log2 normalized abundance.",
            "Only three biological donors support each prespecified contrast; siRNAs are separate perturbations, not extra donors.",
            "This is non-cEDS papillary fibroblast evidence; no therapeutic inference follows.",
            "RNA does not establish type V collagen protein abundance, secretion, assembly, deposition, fibril composition, or function.",
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=Path("data/issue-147-nrf2"))
    parser.add_argument("--output", type=Path, default=Path("data/issue-147-nrf2/issue-147-summary.json"))
    args = parser.parse_args()
    result = build_report(args.data_dir)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary = args.output.with_suffix(args.output.suffix + ".tmp")
    temporary.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    temporary.replace(args.output)
    print(json.dumps({
        "output": str(args.output),
        "samples": len(result["sample_metadata"]),
        "targets": len(result["targets"]),
        "contrasts": 2,
        "scale_check": result["scale_check"],
    }, indent=2))


if __name__ == "__main__":
    main()
