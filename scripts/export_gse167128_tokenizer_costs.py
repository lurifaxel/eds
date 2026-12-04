#!/usr/bin/env python3
"""Audit gene-symbol vocabulary coverage and signed-list token costs."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from transformers import AutoTokenizer

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.statistical_gse167128_decoder import sha256_file


MODEL_REVISION = "6212145e0131d3744171739ea5232afc6aaa7c76"
DEFAULT_DATA = ROOT / "research/gse167128-results/gse167128_decoder_preprocessing.npz"
DEFAULT_PILOT = ROOT / "research/gse167128-results/cellgemma-pilot"
DEFAULT_OUTPUT = ROOT / "research/gse167128-results/token-information/cellgemma_tokenizer_costs.json"


def export_costs(tokenizer_path: Path, data_path: Path, pilot_dir: Path, output_path: Path) -> dict:
    tokenizer_file = tokenizer_path / "tokenizer.json"
    if not tokenizer_file.exists():
        raise FileNotFoundError(f"Pinned tokenizer.json not found: {tokenizer_file}")
    tokenizer = AutoTokenizer.from_pretrained(tokenizer_path, local_files_only=True)
    with np.load(data_path, allow_pickle=False) as data:
        genes = data["genes"].tolist()
    pilot_cases = [json.loads(path.read_text(encoding="utf-8"))
                   for path in sorted(pilot_dir.glob("RNAtagTest*_*.json"))]
    tokenizer_hash = sha256_file(tokenizer_file)
    pilot_tokenizer_hashes = {case.get("tokenizer_sha256") for case in pilot_cases}
    pilot_model_revisions = {case.get("model_revision") for case in pilot_cases}
    if pilot_tokenizer_hashes != {tokenizer_hash} or pilot_model_revisions != {MODEL_REVISION}:
        raise ValueError("Local tokenizer does not match the pinned tokenizer and model revision in pilot provenance")
    pilot_symbols = {token[1:] for case in pilot_cases for token in case["response"].split()
                     if token.startswith(("+", "-")) and len(token) > 1}
    dataset_gene_set = set(genes)
    all_cost_symbols = sorted(set(genes) | pilot_symbols)
    costs = {}
    single_token = []
    for gene in all_cost_symbols:
        gene_token_count = len(tokenizer(gene, add_special_tokens=False).input_ids)
        if gene in dataset_gene_set and gene_token_count == 1:
            single_token.append(gene)
        costs[gene] = {
            "symbol_token_count": gene_token_count,
            "up_first_token_count": len(tokenizer(f"+{gene}", add_special_tokens=False).input_ids),
            "down_first_token_count": len(tokenizer(f"-{gene}", add_special_tokens=False).input_ids),
            "up_after_space_token_count": len(tokenizer(f" +{gene}", add_special_tokens=False).input_ids),
            "down_after_space_token_count": len(tokenizer(f" -{gene}", add_special_tokens=False).input_ids),
        }

    pilot_audits = []
    for case in pilot_cases:
        entries = [token for token in case["response"].split() if token.startswith(("+", "-")) and len(token) > 1]
        cost_key = lambda token, first: ("up_" if token[0] == "+" else "down_") + ("first_token_count" if first else "after_space_token_count")
        summed_cost = sum(costs[token[1:]][cost_key(token, index == 0)] for index, token in enumerate(entries))
        actual_encoding_count = len(tokenizer(case["response"], add_special_tokens=False).input_ids)
        pilot_audits.append({
            "run": case["run"],
            "condition": case["condition"],
            "generated_tokens": case["generated_tokens"],
            "signed_entries": len(entries),
            "unique_signed_genes": len({token[1:] for token in entries}),
            "decoded_response_token_count": actual_encoding_count,
            "summed_entry_token_cost": summed_cost,
            "token_cost_additivity_verified": summed_cost == actual_encoding_count == case["generated_tokens"],
            "truncated": case["truncated"],
        })

    if not pilot_audits or not all(case["token_cost_additivity_verified"] for case in pilot_audits):
        raise ValueError("Pinned tokenizer did not reproduce every saved pilot generation length")
    output = {
        "model_id": "google/cellgemma-e4b",
        "model_revision": MODEL_REVISION,
        "tokenizer_file_sha256": tokenizer_hash,
        "preprocessing_sha256": sha256_file(data_path),
        "gene_symbol_count": len(genes),
        "single_token_gene_symbols": len(single_token),
        "multi_token_gene_symbols": len(genes) - len(single_token),
        "single_token_gene_symbol_fraction": len(single_token) / len(genes),
        "single_token_gene_symbols_sha256": hashlib.sha256("\n".join(single_token).encode()).hexdigest(),
        "signed_entry_token_costs": "Exact tokenizer counts with and without preceding space; additive costs validated against all saved pilot responses.",
        "pilot_audits": pilot_audits,
        "gene_costs": costs,
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    temporary = output_path.with_suffix(output_path.suffix + ".partial")
    temporary.write_text(json.dumps(output, separators=(",", ":")) + "\n", encoding="utf-8")
    temporary.replace(output_path)
    return {key: value for key, value in output.items() if key != "gene_costs"}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--tokenizer", type=Path, required=True, help="Local CellGemma snapshot directory")
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA)
    parser.add_argument("--pilot", type=Path, default=DEFAULT_PILOT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    print(json.dumps(export_costs(args.tokenizer, args.data, args.pilot, args.output), indent=2))


if __name__ == "__main__":
    main()
