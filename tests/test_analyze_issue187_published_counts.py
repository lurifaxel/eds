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
    def test_fisher_pinned_to_externally_known_values(self):
        # Not derived from this module's hypergeometric code. Fisher's lady tasting tea (3,1,1,3):
        # two-sided p = 34/70 = 0.4857 (textbook). Wikipedia's worked 2x2 (1,9,11,3): two-sided
        # p = 0.002759. A perfectly balanced table has p = 1.
        self.assertAlmostEqual(M.fisher_two_sided(3, 1, 1, 3), 34 / 70, places=12)
        self.assertAlmostEqual(M.fisher_two_sided(1, 9, 11, 3), 0.002759, places=5)
        self.assertEqual(M.fisher_two_sided(5, 5, 5, 5), 1.0)

    def test_fisher_matches_brute_force(self):
        # Weaker: brute_fisher shares the pmf and tie tolerance with the module, so this guards the
        # range handling only, not a shared formula error. The pinned test above and the printed-p chi-square
        # check below are the stronger checks.
        for a, b, c, d in itertools.product(range(1, 7), repeat=4):
            self.assertAlmostEqual(M.fisher_two_sided(a, b, c, d), min(1.0, brute_fisher(a, b, c, d)), places=12)

    def test_reproduces_printed_p_values(self):
        # Choudhary 2022 Table 3 prints p = 0.0006 for rectal hyposensitivity 29/67 vs 27/134 (chi-square)
        self.assertAlmostEqual(M.chi2_p(29, 38, 27, 107), 0.0006, places=4)
        # Table 3 prints p = 0.462 for delayed transit 18/51 vs 35/84
        self.assertAlmostEqual(M.chi2_p(18, 33, 35, 49), 0.462, places=3)
        # Zhou 2022 Table 2 prints p = 0.73 for hyposensitivity 28/72 vs 26/72
        self.assertAlmostEqual(M.chi2_p(28, 44, 26, 46), 0.73, places=2)

    def test_ge2_threshold_recomputation_from_printed_tables(self):
        # Choudhary Table 3: cohort 1 two=6, three=16 (of 67); Table 4: cohort 2 two=15, three=11 (of 72);
        # controls two=6, three=8 (of 134). Printed totals: 7+6+16=29, 7+15+11=33, 13+6+8=27.
        c1 = M.contrast("c1", 22, 67, 14, 134)
        c2 = M.contrast("c2", 26, 72, 14, 134)
        self.assertEqual((c1["OR"], c1["OR_95CI"]), (4.19, [1.97, 8.89]))
        self.assertEqual((c2["OR"], c2["OR_95CI"]), (4.84, [2.33, 10.09]))
        self.assertAlmostEqual(c1["fisher_p"], 1.7e-4, places=5)
        self.assertAlmostEqual(c2["fisher_p"], 2.8e-5, places=5)
        # Table 4 prints hypersensitivity 0/72 vs 10/134, p = 0.018 (Fisher gives 0.016, chi-square 0.017)
        self.assertAlmostEqual(M.chi2_p(0, 72, 10, 124), 0.018, places=2)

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
