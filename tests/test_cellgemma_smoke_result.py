import json
import unittest
from pathlib import Path


RESULT = Path(__file__).resolve().parents[1] / "research/cellgemma-smoke-result.json"


class CellGemmaSmokeResultTests(unittest.TestCase):
    def test_smoke_is_labeled_as_truncated_runtime_check(self):
        result = json.loads(RESULT.read_text(encoding="utf-8"))
        self.assertEqual(result["max_new_tokens"], 50)
        self.assertEqual(result["generated_tokens"], 50)
        self.assertEqual(result["valid_tahoe_gene_tokens"], len(result["signed_tokens"]))
        self.assertEqual(result["invalid_signed_tokens"], [])
        self.assertIn("not a conventional log2 fold change", result["expression_delta_scale"])

    def test_unlisted_collagen_genes_are_reported_as_baseline_only(self):
        result = json.loads(RESULT.read_text(encoding="utf-8"))
        for gene in ("COL5A1", "COL5A2"):
            value = result["collagen_v"][gene]
            self.assertFalse(value["signed_residual_token_in_50_token_output"])
            self.assertAlmostEqual(
                value["mean_global_baseline_delta_log1p_normalized_expression"],
                value["reconstructed_expression_delta_from_control"],
                places=6,
            )
            self.assertIn("baseline only", value["interpretation"])


if __name__ == "__main__":
    unittest.main()
