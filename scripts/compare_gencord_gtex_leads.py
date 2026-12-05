#!/usr/bin/env python3
"""Compare exact GTEx fibroblast lead variants with GENCORD nominal results."""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
from datetime import datetime, timezone
from pathlib import Path


GTEX_EFFECT_ALLELE_DOCS = "https://www.gtexportal.org/home/faq"
CATALOGUE_VARIANT_DOCS = "https://github.com/eQTL-Catalogue/eQTL-Catalogue-resources/blob/master/tabix/Columns.md"
RELEASES = ("gtex_v8", "gtex_v10", "gtex_v11")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(8 * 1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--gtex", type=Path, default=Path("data/gtex-cis-eqtl-2026-12-03.json"))
    parser.add_argument("--gencord", type=Path, default=Path("data/gencord-QTD000100-regions.json"))
    parser.add_argument("--out", type=Path, default=Path("data/gencord-gtex-col5a2-leads.json"))
    args = parser.parse_args()

    gtex = json.loads(args.gtex.read_text(encoding="utf-8"))
    gencord = json.loads(args.gencord.read_text(encoding="utf-8"))
    target_rows = gencord["targets"]["COL5A2"]["rows"]
    by_variant = {}
    for row in target_rows:
        variant = row["variant"]
        previous = by_variant.get(variant)
        if previous is not None and (previous["beta"], previous["ref"], previous["alt"]) != (row["beta"], row["ref"], row["alt"]):
            raise SystemExit(f"Conflicting GENCORD records for {variant}")
        by_variant[variant] = row

    lead_comparisons = {}
    for release in RELEASES:
        key = f"{release}/COL5A2/Cells_Cultured_fibroblasts"
        rows = gtex[key]["rows"]
        if not rows:
            raise SystemExit(f"No GTEx fibroblast rows available for {release}")
        lead = min(rows, key=lambda row: float(row["pValue"]))
        variant = lead["variantId"].removesuffix("_b38")
        match = by_variant.get(variant)
        if match is None:
            raise SystemExit(f"GTEx lead variant not present in the GENCORD query: {variant}")
        if (lead["chromosome"].removeprefix("chr"), str(lead["pos"])) != (match["chromosome"], match["position"]):
            raise SystemExit(f"Coordinate mismatch for exact variant {variant}")
        if (variant.rsplit("_", 2)[-2], variant.rsplit("_", 1)[-1]) != (match["ref"], match["alt"]):
            raise SystemExit(f"Allele mismatch for exact variant {variant}")
        gtex_nes = float(lead["nes"])
        gencord_beta = float(match["beta"])
        lead_comparisons[release] = {
            "gtex_dataset": lead["datasetId"],
            "tissue": lead["tissueSiteDetailId"],
            "gene": "COL5A2",
            "variant_id_grch38_ref_alt": variant,
            "rsid": lead["snpId"],
            "ref": match["ref"],
            "alt_effect_allele": match["alt"],
            "gtex_nes_alt_vs_ref": gtex_nes,
            "gtex_nominal_p": float(lead["pValue"]),
            "gencord_fastqtl_beta_alt_vs_ref": gencord_beta,
            "gencord_nominal_p": float(match["pvalue"]),
            "gencord_maf": float(match["maf"]),
            "direction_concordant": (gtex_nes > 0) == (gencord_beta > 0),
            "gencord_gene_level_p_beta": gencord["targets"]["COL5A2"]["gene_level_permutation_rows"][0]["p_beta"],
        }

    result = {
        "analysis_run_utc": datetime.now(timezone.utc).isoformat(),
        "gtex_input_sha256": sha256(args.gtex),
        "gencord_regional_output_sha256": sha256(args.gencord),
        "software": {"python": platform.python_version()},
        "effect_allele_sources": {"GTEx": GTEX_EFFECT_ALLELE_DOCS, "eQTL_Catalogue": CATALOGUE_VARIANT_DOCS},
        "targets": lead_comparisons,
        "interpretation_limit": "Exact GRCh38 REF/ALT variant matches; both sources define effects for ALT versus REF. GTEx releases and neighboring variants are correlated and are not independent replications. The GENCORD gene-level permutation p_beta does not pass 0.05; nominal direction matches do not establish colocalization, a causal variant, cEDS relevance, or functional collagen V change. Effect magnitudes use different normalization pipelines and are not directly comparable.",
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    for release, lead in lead_comparisons.items():
        print(f"{release}: {lead['variant_id_grch38_ref_alt']} ALT={lead['alt_effect_allele']} GTEx NES={lead['gtex_nes_alt_vs_ref']:.6g} GENCORD beta={lead['gencord_fastqtl_beta_alt_vs_ref']:.6g} direction_concordant={lead['direction_concordant']}")
    print(f"Wrote {args.out}")


if __name__ == "__main__":
    main()
