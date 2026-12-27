"""Audit reported collagen chain assignments against a supplied UniProt FASTA."""

import argparse
import csv
import hashlib
import json
import re
from pathlib import Path


TARGETS = {"COL5A1": "P20908", "COL5A2": "P05997"}
FLAGS = ("Reverse", "Potential contaminant", "Only identified by site")


def digest(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def read_groups(path):
    groups = {}
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            gene = row["Gene names"]
            if gene not in TARGETS:
                continue
            if gene in groups:
                raise ValueError(f"Multiple groups for {gene}")
            accession = TARGETS[gene]
            if any(row[flag].strip() for flag in FLAGS):
                raise ValueError(f"Excluded group for {gene}")
            if row["Protein IDs"] != accession or row["Majority protein IDs"] != accession:
                raise ValueError(f"Ambiguous assignment for {gene}")
            if row["Number of proteins"] != "1":
                raise ValueError(f"Multiple proteins for {gene}")
            peptides = row["Peptide sequences"].split(";")
            if not all(re.fullmatch("[ACDEFGHIKLMNPQRSTVWY]+", p) for p in peptides):
                raise ValueError(f"Unexpected peptide format for {gene}")
            groups[gene] = {
                "accession": accession,
                "reported_unique": int(row["Unique peptides"]),
                "reported_razor_unique": int(row["Razor + unique peptides"]),
                "reported_q": float(row["Q-value"]),
                "reported_score": float(row["Score"]),
                "peptides": peptides,
            }
    if set(groups) != set(TARGETS):
        raise ValueError("Missing target group")
    return groups


def fasta_records(path):
    header = None
    parts = []
    with Path(path).open() as stream:
        for line in stream:
            if line.startswith(">"):
                if header is not None:
                    yield header, "".join(parts)
                header, parts = line.strip(), []
            else:
                if header is None:
                    raise ValueError("Invalid FASTA")
                parts.append(line.strip())
    if header is not None:
        yield header, "".join(parts)


def audit(groups, reference):
    results = {}
    for gene, group in groups.items():
        results[gene] = {k: v for k, v in group.items() if k != "peptides"}
        results[gene]["mapping"] = [
            {"accessions": set(), "genes": set(), "unknown_gene": False}
            for _ in group["peptides"]
        ]
    normalize = lambda s: s.replace("I", "L")
    for header, sequence in fasta_records(reference):
        fields = header.split("|")
        if len(fields) < 3:
            raise ValueError("Expected UniProt FASTA headers")
        accession = fields[1]
        match = re.search(r"(?:^| )GN=([^ ]+)", header)
        gene_name = match.group(1) if match else None
        sequence = normalize(sequence)
        for gene, group in groups.items():
            for peptide, mapping in zip(group["peptides"], results[gene]["mapping"]):
                if normalize(peptide) in sequence:
                    mapping["accessions"].add(accession)
                    if gene_name:
                        mapping["genes"].add(gene_name)
                    else:
                        mapping["unknown_gene"] = True
    for gene, result in results.items():
        result["mapping"] = [
            {
                "accession_count": len(m["accessions"]),
                "assigned_accession_found": TARGETS[gene] in m["accessions"],
                "other_gene_count": len(m["genes"] - {gene}),
                "unknown_gene": m["unknown_gene"],
            }
            for m in result["mapping"]
        ]
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("groups", type=Path)
    parser.add_argument("reference", type=Path)
    args = parser.parse_args()
    result = {
        "groups_sha256": digest(args.groups),
        "reference_sha256": digest(args.reference),
        "targets": audit(read_groups(args.groups), args.reference),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
