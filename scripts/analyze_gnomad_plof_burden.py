#!/usr/bin/env python3
"""Summarise predicted loss-of-function (pLoF) burden for one gene in a gnomAD sites VCF.

The input is a plain-text slice of a gnomAD v4 sites VCF covering a single gene,
produced by a tabix range query. Only aggregate allele counts are read; gnomAD
sites files contain no individual-level genotypes.

The script selects VEP consequence blocks for one transcript, keeps high-confidence
LOFTEE calls on PASS variants, and reports summed allele counts, an allele frequency,
and a carrier-frequency estimate with a Poisson confidence interval.

Usage:
    python3 scripts/analyze_gnomad_plof_burden.py \
        --vcf data/issue-200-gnomad-constraint/col5a1_exomes_region.vcf \
        --symbol COL5A1 --transcript NM_000093.5
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from dataclasses import dataclass, field, asdict

PLOF_CONSEQUENCES = (
    "transcript_ablation",
    "splice_acceptor_variant",
    "splice_donor_variant",
    "stop_gained",
    "frameshift_variant",
)

# Ancestry group suffixes used by gnomAD v4 joint/exome releases.
ANCESTRY_GROUPS = (
    "afr",
    "amr",
    "asj",
    "eas",
    "fin",
    "mid",
    "nfe",
    "remaining",
    "sas",
)


def parse_info(info_field: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for item in info_field.split(";"):
        if not item:
            continue
        if "=" in item:
            key, value = item.split("=", 1)
            out[key] = value
        else:
            out[item] = "true"
    return out


def vep_field_names(header_lines: list[str]) -> list[str]:
    for line in header_lines:
        if line.startswith("##INFO=<ID=vep,"):
            marker = "Format: "
            idx = line.index(marker) + len(marker)
            spec = line[idx:].rstrip('">\n')
            return spec.split("|")
    raise ValueError("no vep INFO header found")


@dataclass
class VariantRecord:
    chrom: str
    pos: int
    ref: str
    alt: str
    rsid: str
    consequence: str
    hgvsc: str
    hgvsp: str
    exon: str
    loftee: str
    loftee_filter: str
    loftee_flags: str
    ac: int
    an: int
    nhomalt: int
    ac_by_group: dict[str, int] = field(default_factory=dict)
    an_by_group: dict[str, int] = field(default_factory=dict)

    @property
    def af(self) -> float:
        return self.ac / self.an if self.an else float("nan")


def select_blocks(
    vep_value: str, names: list[str], symbol: str, transcript: str
) -> list[dict[str, str]]:
    """Return VEP blocks matching the gene symbol and transcript.

    The transcript may be given as a RefSeq MANE Select accession (matched against
    the MANE_SELECT column) or as an Ensembl transcript id (matched against Feature,
    with or without a version suffix).
    """
    picked = []
    for block in vep_value.split(","):
        values = block.split("|")
        if len(values) < len(names):
            values += [""] * (len(names) - len(values))
        row = dict(zip(names, values))
        if row.get("SYMBOL") != symbol:
            continue
        feature = row.get("Feature", "")
        mane = row.get("MANE_SELECT", "")
        if (
            transcript == mane
            or transcript == feature
            or transcript.split(".")[0] == feature.split(".")[0]
        ):
            picked.append(row)
    return picked


def poisson_ci(count: int, alpha: float = 0.05) -> tuple[float, float]:
    """Exact Poisson confidence limits for an observed count, via chi-square quantiles."""
    try:
        from scipy.stats import chi2  # type: ignore
    except ImportError as error:
        raise RuntimeError("SciPy is required for exact Poisson confidence limits") from error

    lower = 0.0 if count == 0 else chi2.ppf(alpha / 2, 2 * count) / 2
    upper = chi2.ppf(1 - alpha / 2, 2 * (count + 1)) / 2
    return (lower, upper)


def read_vcf(path: str) -> tuple[list[str], list[str]]:
    header: list[str] = []
    body: list[str] = []
    with open(path) as handle:
        for line in handle:
            if line.startswith("##"):
                header.append(line)
            elif line.startswith("#CHROM"):
                header.append(line)
            else:
                body.append(line)
    return header, body


def collect(
    path: str,
    symbol: str,
    transcript: str,
    consequences: tuple[str, ...] = PLOF_CONSEQUENCES,
    require_pass: bool = True,
    loftee: str = "HC",
) -> tuple[list[VariantRecord], dict[str, int]]:
    header, body = read_vcf(path)
    names = vep_field_names(header)
    kept: list[VariantRecord] = []
    tally = {
        "records_read": 0,
        "records_on_transcript": 0,
        "records_plof_consequence": 0,
        "records_filtered_out": 0,
        "records_loftee_rejected": 0,
    }
    for line in body:
        fields = line.rstrip("\n").split("\t")
        if len(fields) < 8:
            continue
        tally["records_read"] += 1
        chrom, pos, rsid, ref, alt, _qual, filt, info_field = fields[:8]
        info = parse_info(info_field)
        if "vep" not in info:
            continue
        blocks = select_blocks(info["vep"], names, symbol, transcript)
        if not blocks:
            continue
        tally["records_on_transcript"] += 1
        block = blocks[0]
        terms = block.get("Consequence", "").split("&")
        if not any(term in consequences for term in terms):
            continue
        tally["records_plof_consequence"] += 1
        if require_pass and filt not in ("PASS", "."):
            tally["records_filtered_out"] += 1
            continue
        if loftee and block.get("LoF", "") != loftee:
            tally["records_loftee_rejected"] += 1
            continue
        record = VariantRecord(
            chrom=chrom,
            pos=int(pos),
            ref=ref,
            alt=alt,
            rsid=rsid,
            consequence=block.get("Consequence", ""),
            hgvsc=block.get("HGVSc", ""),
            hgvsp=block.get("HGVSp", ""),
            exon=block.get("EXON", ""),
            loftee=block.get("LoF", ""),
            loftee_filter=block.get("LoF_filter", ""),
            loftee_flags=block.get("LoF_flags", ""),
            ac=int(info.get("AC", 0)),
            an=int(info.get("AN", 0)),
            nhomalt=int(info.get("nhomalt", 0)),
            ac_by_group={
                g: int(info[f"AC_{g}"]) for g in ANCESTRY_GROUPS if f"AC_{g}" in info
            },
            an_by_group={
                g: int(info[f"AN_{g}"]) for g in ANCESTRY_GROUPS if f"AN_{g}" in info
            },
        )
        kept.append(record)
    return kept, tally


def class_summary(records: list[VariantRecord], median_an: int) -> dict:
    """Split the burden by variant class.

    Single-nucleotide pLoF alleles are reported separately because the gnomAD
    constraint mutational model covers SNVs only, and because short insertions and
    deletions in the repetitive, GC-rich collagen coding sequence are the class most
    exposed to alignment and calling error.
    """
    out = {}
    for label, predicate in (
        ("snv", lambda r: len(r.ref) == 1 and len(r.alt) == 1),
        ("indel", lambda r: len(r.ref) != 1 or len(r.alt) != 1),
    ):
        subset = [r for r in records if predicate(r)]
        ac = sum(r.ac for r in subset)
        lo, hi = poisson_ci(ac)
        out[label] = {
            "variants": len(subset),
            "summed_allele_count": ac,
            "singletons": sum(1 for r in subset if r.ac == 1),
            "max_allele_count": max((r.ac for r in subset), default=0),
            "carrier_frequency_per_100k": 1e5 * 2 * ac / median_an if median_an else None,
            "carrier_frequency_per_100k_ci95": [
                1e5 * 2 * lo / median_an if median_an else None,
                1e5 * 2 * hi / median_an if median_an else None,
            ],
            "one_in_n_carriers": (median_an / (2 * ac)) if median_an and ac else None,
        }
    return out


def summarise(records: list[VariantRecord], tally: dict[str, int]) -> dict:
    observed = [r for r in records if r.ac > 0]
    total_ac = sum(r.ac for r in observed)
    ans = sorted(r.an for r in observed)
    median_an = ans[len(ans) // 2] if ans else 0
    af = total_ac / median_an if median_an else float("nan")
    lo, hi = poisson_ci(total_ac)
    per_group = {}
    for group in ANCESTRY_GROUPS:
        ac = sum(r.ac_by_group.get(group, 0) for r in observed)
        group_ans = sorted(
            r.an_by_group[group] for r in observed if group in r.an_by_group
        )
        an = group_ans[len(group_ans) // 2] if group_ans else 0
        if an:
            per_group[group] = {
                "ac": ac,
                "an_median": an,
                "allele_frequency": ac / an,
                "carrier_frequency_per_100k": 1e5 * 2 * ac / an,
            }
    return {
        "counts": tally,
        "plof_variants_passing": len(records),
        "plof_variants_with_ac_above_zero": len(observed),
        "summed_allele_count": total_ac,
        "median_allele_number": median_an,
        "allele_frequency": af,
        "allele_frequency_ci95": [
            lo / median_an if median_an else float("nan"),
            hi / median_an if median_an else float("nan"),
        ],
        "carrier_frequency_per_100k": 1e5 * 2 * af if median_an else float("nan"),
        "carrier_frequency_per_100k_ci95": [
            1e5 * 2 * lo / median_an if median_an else float("nan"),
            1e5 * 2 * hi / median_an if median_an else float("nan"),
        ],
        "one_in_n_carriers": (1 / (2 * af)) if median_an and af > 0 else float("inf"),
        "homozygotes_or_hemizygotes": sum(r.nhomalt for r in observed),
        "by_variant_class": class_summary(observed, median_an),
        "recurrent_alleles": [
            {
                "pos": r.pos,
                "ref": r.ref,
                "alt": r.alt,
                "ac": r.ac,
                "consequence": r.consequence,
                "hgvsc": r.hgvsc,
                "loftee_flags": r.loftee_flags,
            }
            for r in sorted(observed, key=lambda x: -x.ac)
            if r.ac >= 5
        ],
        "per_ancestry_group": per_group,
        "variants": [asdict(r) for r in observed],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vcf", required=True, help="plain-text gnomAD sites VCF slice")
    parser.add_argument("--symbol", required=True, help="gene symbol, e.g. COL5A1")
    parser.add_argument(
        "--transcript",
        required=True,
        help="MANE Select accession or Ensembl transcript id",
    )
    parser.add_argument(
        "--loftee",
        default="HC",
        help="required LOFTEE call; pass an empty string to keep all",
    )
    parser.add_argument("--json-out", help="write the full summary to this path")
    args = parser.parse_args(argv)

    records, tally = collect(
        args.vcf, args.symbol, args.transcript, loftee=args.loftee or ""
    )
    try:
        summary = summarise(records, tally)
    except RuntimeError as error:
        print(str(error), file=sys.stderr)
        return 2
    summary["gene"] = args.symbol
    summary["transcript"] = args.transcript
    summary["loftee_requirement"] = args.loftee

    if args.json_out:
        with open(args.json_out, "w") as handle:
            json.dump(summary, handle, indent=2)

    brief = {k: v for k, v in summary.items() if k != "variants"}
    print(json.dumps(brief, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
