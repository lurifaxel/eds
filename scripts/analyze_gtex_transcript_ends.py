#!/usr/bin/env python3
"""Summarize GTEx v9 COL5A1/COL5A2 transcript-model support by donor."""

from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path
from typing import Iterable, Optional


GENE_IDS = {
    "COL5A1": "ENSG00000130635",
    "COL5A2": "ENSG00000204262",
}
SITE_INTERVALS = {
    "COL5A1": [
        (134842856, 134842861),
        (134843342, 134843348),
        (134843382, 134843389),
        (134843716, 134843723),
        (134844097, 134844103),
    ],
    "COL5A2": [(189032951, 189032957), (189032873, 189032880)],
}
MIN_READS = 10
ATTR_RE = re.compile(r'([A-Za-z0-9_]+) "([^"]*)"')


def attributes(text: str) -> dict[str, str]:
    return dict(ATTR_RE.findall(text))


def sample_classified_columns(columns: list[str]) -> dict[str, list[int]]:
    """Group 0008 cultured-fibroblast sample-class columns by donor, without inferring condition."""
    donors: dict[str, list[int]] = defaultdict(list)
    for index, name in enumerate(columns):
        if not name.startswith("GTEX-") or "-0008-" not in name:
            continue
        if re.search(r"_(?:ctrl|exp)\d*$", name):
            continue
        donor_parts = name.split("-", 2)
        if len(donor_parts) != 3:
            continue
        donors["-".join(donor_parts[:2])].append(index)
    return dict(donors)


def read_gtf(
    path: Path,
    source: str,
    target_bounds: Optional[dict[str, dict]] = None,
) -> tuple[dict[str, dict], dict[str, dict]]:
    """Read target gene and transcript models from a GTF."""
    genes: dict[str, dict] = {}
    models: dict[str, dict] = {}
    with gzip.open(path, "rt", encoding="utf-8") as handle:
        for line in handle:
            if not line or line.startswith("#"):
                continue
            fields = line.rstrip("\n").split("\t")
            if len(fields) != 9:
                continue
            chrom, _, feature, start, end, _, strand, _, attr_text = fields
            attr = attributes(attr_text)
            gene_id = attr.get("gene_id", "").split(".")[0]
            symbol = next((name for name, gid in GENE_IDS.items() if gid == gene_id), None)
            start_i, end_i = int(start), int(end)
            if feature == "gene":
                if symbol:
                    genes[symbol] = {
                        "chrom": chrom,
                        "start": start_i,
                        "end": end_i,
                        "strand": strand,
                        "gene_id": gene_id,
                    }
                continue
            if feature == "transcript":
                tid = attr.get("transcript_id")
                candidate_symbols = [
                    gene for gene, bounds in (target_bounds or {}).items()
                    if chrom == bounds["chrom"] and strand == bounds["strand"]
                    and start_i <= bounds["end"] and end_i >= bounds["start"]
                ]
                model_gene = symbol or (candidate_symbols[0] if len(candidate_symbols) == 1 else None)
                if tid and (symbol or model_gene):
                    models[tid] = {
                        "gene": model_gene,
                        "gene_linkage": "gene_id" if symbol else "locus_overlap_unresolved",
                        "gene_id": attr.get("gene_id", ""),
                        "chrom": chrom,
                        "strand": strand,
                        "start": start_i,
                        "end": end_i,
                        "exons": [],
                        "utrs": [],
                        "cds": [],
                        "transcript_type": attr.get("transcript_type", ""),
                        "source": source,
                    }
            elif feature in {"exon", "UTR", "CDS"}:
                tid = attr.get("transcript_id")
                if not tid:
                    continue
                model = models.get(tid)
                if model is None:
                    # GTF transcript rows precede their child features.
                    continue
                interval = (start_i, end_i)
                key = {"exon": "exons", "UTR": "utrs", "CDS": "cds"}[feature]
                model[key].append(interval)
    return genes, models


def site_class(model: dict, gene: str, explicit_utr: bool) -> tuple[str, int]:
    intervals = SITE_INTERVALS[gene]
    feature_intervals = model["utrs"] if explicit_utr else model["exons"]
    hits = [
        any(a <= site_start and site_end <= b for a, b in feature_intervals)
        for site_start, site_end in intervals
    ]
    n_hits = sum(hits)
    if explicit_utr:
        # A site lying in an exon but not an annotated UTR is unresolved here.
        exon_hits = [
            any(a <= site_start and site_end <= b for a, b in model["exons"])
            for site_start, site_end in intervals
        ]
        if any(exon and not utr for exon, utr in zip(exon_hits, hits)):
            return "unresolved", n_hits
    elif n_hits:
        return f"exonic_overlap_{n_hits}_of_{len(intervals)}", n_hits
    if n_hits == len(intervals):
        return "all_sites", n_hits
    if n_hits:
        return "partial_sites", n_hits
    return "no_sites", n_hits


def read_target_counts(
    path: Path,
    expected_columns: Optional[list[str]],
    wanted: set[str],
) -> tuple[list[str], dict[str, list[int]]]:
    with gzip.open(path, "rt", encoding="utf-8") as handle:
        header = next(handle).rstrip("\n").split("\t")
        columns = header[1:]
        counts: dict[str, list[int]] = {}
        for line in handle:
            fields = line.rstrip("\n").split("\t")
            row_id = fields[0]
            transcript_id = matching_transcript_id(row_id, wanted)
            if transcript_id is None:
                continue
            values = [int(value) for value in fields[1:]]
            if transcript_id in counts:
                raise ValueError(f"multiple count rows map to transcript model {transcript_id}")
            counts[transcript_id] = values
    validate_count_columns(columns, expected_columns)
    return columns, counts


def hash_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def matching_transcript_id(row_id: str, wanted: set[str]) -> Optional[str]:
    matches = [tid for tid in wanted if row_id == tid or row_id.startswith(tid + "_")]
    if len(matches) > 1:
        raise ValueError(f"count row maps to multiple transcript models: {row_id}")
    return matches[0] if matches else None


def validate_count_columns(columns: list[str], expected_columns: Optional[list[str]]) -> None:
    if expected_columns is not None and columns != expected_columns:
        raise ValueError("count matrix columns differ from the FLAIR count matrix")


def summarize(models: dict[str, dict], counts: dict[str, list[int]], donors: dict[str, list[int]], explicit_utr: bool) -> dict:
    aggregate: dict[str, dict] = {}
    for gene in GENE_IDS:
        grouped: dict[str, dict[str, int]] = defaultdict(dict)
        class_models: dict[str, set[str]] = defaultdict(set)
        model_count = 0
        for tid, model in models.items():
            if model["gene"] != gene or tid not in counts:
                continue
            model_count += 1
            if model["gene_linkage"] != "gene_id":
                cls = "unresolved_gene_linkage"
            else:
                cls, _ = site_class(model, gene, explicit_utr)
            class_models[cls].add(tid)
            for donor, indices in donors.items():
                best = max((counts[tid][i] for i in indices), default=0)
                grouped[cls][donor] = max(grouped[cls].get(donor, 0), best)
        classes = {}
        for cls, donor_counts in sorted(grouped.items()):
            classes[cls] = {
                "transcript_models": len(class_models[cls]),
                "donors_with_any_reads": sum(value > 0 for value in donor_counts.values()),
                "donors_with_at_least_10_reads": sum(value >= MIN_READS for value in donor_counts.values()),
                "recurrent_at_10_reads": sum(value >= MIN_READS for value in donor_counts.values()) >= 2,
            }
        aggregate[gene] = {"counted_transcript_models": model_count, "classes": classes}
    return aggregate


def analyze(gtf: Path, flair_counts: Path, gencode_gtf: Path, gencode_counts: Path) -> dict:
    gencode_genes, gencode_models = read_gtf(gencode_gtf, "GENCODE26")
    _, flair_models = read_gtf(gtf, "FLAIR", target_bounds=gencode_genes)
    with gzip.open(flair_counts, "rt", encoding="utf-8") as handle:
        flair_columns = next(handle).rstrip("\n").split("\t")[1:]
    donors = sample_classified_columns(flair_columns)
    wanted_flair = set(flair_models)
    flair_columns, flair_values = read_target_counts(flair_counts, None, wanted_flair)
    if sample_classified_columns(flair_columns) != donors:
        raise ValueError("sample-classified donor map changed while reading FLAIR counts")
    wanted_gencode = set(gencode_models)
    _, gencode_values = read_target_counts(gencode_counts, flair_columns, wanted_gencode)
    return {
        "scope": "COL5A1 primary; COL5A2 fixed comparator",
        "sample_scope": {
            "sample_classified_donor_lines": len(donors),
            "sample_classified_library_columns": sum(len(v) for v in donors.values()),
            "primary_eligible_controls": 0,
            "rule": "GTEX sample code 0008 and GTEx cultured-fibroblast tissue label; exclude explicitly suffixed _ctrl/_exp columns; unsuffixed sample condition remains unverified",
        },
        "count_scale": "deposited unnormalized transcript read counts",
        "donor_aggregation": "maximum single count across sample-classified libraries and class members; no library summation; no column is verified as a primary control",
        "threshold_reads": MIN_READS,
        "inference": "descriptive donor-level support; no statistical tests",
        "flair": {
            "models_with_explicit_utr_annotation": sum(bool(m["utrs"]) for m in flair_models.values()),
            "models_with_gencode_gene_id": sum(m["gene_linkage"] == "gene_id" for m in flair_models.values()),
            "models_linked_only_by_locus_overlap": sum(m["gene_linkage"] != "gene_id" for m in flair_models.values()),
            **summarize(flair_models, flair_values, donors, explicit_utr=False),
        },
        "gencode_v26": summarize(gencode_models, gencode_values, donors, explicit_utr=True),
        "input_sha256": {
            p.name: hash_file(p) for p in (gtf, flair_counts, gencode_gtf, gencode_counts)
        },
    }


def main(argv: Optional[Iterable[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    root = args.data_dir
    result = analyze(
        root / "flair_filter_transcripts.gtf.gz",
        root / "quantification_flair_filter.counts.txt.gz",
        root / "gencode.v26.annotation.gtf.gz",
        root / "quantification_gencode.counts.txt.gz",
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
