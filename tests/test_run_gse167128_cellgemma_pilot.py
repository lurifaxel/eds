import csv
import json
import unittest
from pathlib import Path

import numpy as np

from scripts.run_gse167128_cellgemma_pilot import (
    PREDECLARED,
    build_prompt,
    build_ranked_sentence,
    perturbation_blocks,
    select_predeclared_conditions,
)


class CellGemmaPilotProtocolTests(unittest.TestCase):
    def test_selects_frozen_lexicographic_test_condition_per_run(self):
        split_path = Path(__file__).parents[1] / "research/gse167128-results/gse167128_decoder_split.csv"
        with split_path.open(newline="", encoding="utf-8") as source:
            rows = list(csv.DictReader(source))
        selected = select_predeclared_conditions(
            [row["run"] for row in rows],
            [row["condition"] for row in rows],
            [row["split"] for row in rows],
        )
        self.assertEqual(set(selected), PREDECLARED)

    def test_ranked_expression_prompt_limits_positive_genes(self):
        self.assertEqual(build_ranked_sentence(np.array([1.0, 3.0, 0.0, 2.0]), ["A", "B", "C", "D"], 2), "B D")
        prompt = build_prompt("task", ["Drug name: x"], "B D", "D A")
        self.assertIn("Source: B D", prompt)
        self.assertIn("Mean Global prediction: D A", prompt)
        self.assertTrue(prompt.endswith("Target: "))

    def test_combination_uses_two_verified_drug_blocks_in_order(self):
        root = Path(__file__).parents[1]
        compounds = json.loads((root / "research/gse167128-cellgemma-pilot-compounds.json").read_text())
        compound_by_cid = {int(row["CID"]): row for row in compounds["records"]}
        with (root / "research/gse167128-results/gse167128_sample_manifest.csv").open(newline="", encoding="utf-8") as source:
            row = next(row for row in csv.DictReader(source) if row["experiment"] == "RNAtagTest6" and row["condition"] == "pair_10")
        blocks = perturbation_blocks(row, compound_by_cid)
        self.assertIn("Drug name: JNJ-7706621", blocks[0])
        self.assertIn("Concentration: 0.9 uM", blocks[0])
        self.assertIn("Drug name: SB202190 (FHPI)", blocks[1])
        self.assertIn("Concentration: 7.5 uM", blocks[1])


if __name__ == "__main__":
    unittest.main()
