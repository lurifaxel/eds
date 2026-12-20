import importlib.util
import itertools
import math
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "issue187", Path(__file__).resolve().parents[1] / "scripts" / "analyze_issue187_published_counts.py")
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def brute_fisher(a, b, c, d):
    """Independent check: enumerate every table with the same margins."""
    r1, r2, c1 = a + b, c + d, a + c
    n = r1 + r2
    probs = {}
    for x in range(0, r1 + 1):
        y = c1 - x
        if 0 <= y <= r2:
            probs[x] = math.comb(r1, x) * math.comb(r2, y) / math.comb(n, c1)
    return sum(p for p in probs.values() if p <= probs[a] * (1 + 1e-9))


class PublishedCountTests(unittest.TestCase):
    def test_fisher_matches_brute_force(self):
        for a, b, c, d in itertools.product(range(1, 7), repeat=4):
            self.assertAlmostEqual(M.fisher_two_sided(a, b, c, d), min(1.0, brute_fisher(a, b, c, d)), places=12)

    def test_reproduces_printed_p_values(self):
        # Choudhary 2022 Table 3 prints p = 0.0006 for rectal hyposensitivity 29/67 vs 27/134 (chi-square)
        self.assertAlmostEqual(M.chi2_p(29, 38, 27, 107), 0.0006, places=4)
        # Table 3 prints p = 0.462 for delayed transit 18/51 vs 35/84
        self.assertAlmostEqual(M.chi2_p(18, 33, 35, 49), 0.462, places=3)
        # Zhou 2022 Table 2 prints p = 0.73 for hyposensitivity 28/72 vs 26/72
        self.assertAlmostEqual(M.chi2_p(28, 44, 26, 46), 0.73, places=2)

    def test_odds_ratio_and_ci_contain_each_other(self):
        o, lo, hi, _, _ = M.or_ci(29, 38, 27, 107)
        self.assertTrue(lo < o < hi)
        self.assertAlmostEqual(o, 3.02, places=2)

    def test_identical_tables_have_no_heterogeneity(self):
        r = M.log_or_difference((10, 20, 5, 30), (10, 20, 5, 30))
        self.assertEqual(r["z"], 0)
        self.assertEqual(r["ratio_of_ORs"], 1.0)

    def test_sample_size_grows_as_difference_shrinks(self):
        self.assertLess(M.n_per_group(0.433, 0.201), M.n_per_group(0.30, 0.201))
        self.assertEqual(M.n_per_group(0.433, 0.201), 62)


if __name__ == "__main__":
    unittest.main()
