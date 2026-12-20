"""Tests for scripts/analyze_issue184_ritelli_supplement.py.

Synthetic data only. The real supplement is sample-level and local-only; the
optional integration test runs only if the local file is present and asserts
aggregate figures, never per-patient values.
"""
import importlib.util
import json
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "issue184", ROOT / "scripts" / "analyze_issue184_ritelli_supplement.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

DATA_DIR = ROOT / "data" / "issue-184-ceds-gi-phenotype"


def toy(n=12):
    d = {"_ids": list(range(n)), "_family": [i // 2 for i in range(n)],
         "_rel": ["P" if i % 2 == 0 else "Son" for i in range(n)],
         "_sex": ["F"] * n, "_adult": [True] * n, "_gene": ["COL5A1"] * n,
         "_variant": ["c.1A>T\n p.(Gln1Ter)"] * n}
    for k in m.GI_FEATURES.values():
        d[k] = [0] * n
    return d


class SmallCellRule(unittest.TestCase):
    def test_disclose(self):
        self.assertEqual(m.disclose(0), 0)
        for k in range(1, 5):
            self.assertEqual(m.disclose(k), m.SUPPRESSED)
        self.assertEqual(m.disclose(5), 5)

    def test_complementary_suppression_hides_single_withheld_cell(self):
        out = m.disclose_partition([3, 7, 20])
        self.assertEqual(out[0], m.SUPPRESSED)
        self.assertEqual(out[1], m.SUPPRESSED)  # next-smallest also withheld
        self.assertEqual(out[2], 20)

    def test_two_withheld_cells_are_not_left_identifiable(self):
        # the pattern the independent reviewer used: [<5, 10, <5] with published total 12
        out = m.disclose_partition([1, 10, 1])
        self.assertEqual(out, [m.SUPPRESSED] * 3)
        out = m.disclose_partition([2, 3, 20])  # residual 5 over two hidden cells: 1..4 each, 4 feasible splits
        self.assertEqual(out, ["<5", "<5", 20])

    def test_zero_is_not_chosen_as_complement(self):
        self.assertEqual(m.disclose_partition([3, 0, 20]), ["<5", 0, "<5"])


def attacker_can_recover(published, total):
    """Brute-force recovery attempt: enumerate every allocation consistent with the published
    cells (hidden small cells in 1..4, complement-suppressed cells >= 5, zeros print as 0) and
    return True if any hidden cell takes the same value in all of them."""
    hidden = [i for i, v in enumerate(published) if v == m.SUPPRESSED]
    if not hidden:
        return False
    residual = total - sum(v for v in published if v != m.SUPPRESSED)
    seen = [set() for _ in hidden]

    def walk(k, left, chosen):
        if k == len(hidden):
            if left == 0:
                for s_, v in zip(seen, chosen):
                    s_.add(v)
            return
        for v in range(1, total + 1):
            if v > left:
                break
            walk(k + 1, left - v, chosen + [v])

    walk(0, residual, [])
    return any(len(s_) == 1 for s_ in seen)


class SuppressionResistsRecovery(unittest.TestCase):
    """The rule must actually withhold what it declares: no hidden cell may be exactly recoverable,
    given the published total. Small cells are only 1-4 here, so the attacker also knows that
    any value >= 5 must be a complement-suppressed cell, not a small one."""

    def check(self, counts):
        out = m.disclose_partition(counts)
        for c, o in zip(counts, out):
            if 0 < c < m.SUPPRESS_BELOW:
                self.assertEqual(o, m.SUPPRESSED, (counts, out))  # small cells never shown
            if o != m.SUPPRESSED:
                self.assertEqual(o, c)
        if all(o == m.SUPPRESSED for c, o in zip(counts, out) if c > 0):
            return  # every positive cell withheld: only the partition total itself discloses; callers must not publish it
        self.assertFalse(attacker_can_recover(out, sum(counts)), (counts, out))

    def test_reviewer_cases(self):
        for counts in ([1, 10, 1], [1, 2, 8, 1], [2, 2, 8], [1, 2, 7, 1], [3, 7, 20], [1, 1, 1, 9]):
            self.check(counts)

    def test_exhaustive_small_partitions(self):
        import itertools
        for k in (2, 3, 4):
            for counts in itertools.product(range(0, 13), repeat=k):
                if sum(counts) == 0:
                    continue
                self.check(list(counts))

    def test_recovery_attempt_succeeds_on_the_old_rule(self):
        # the old rule would publish [<5, 10, <5] for [1, 10, 1]; the attacker recovers both
        self.assertTrue(attacker_can_recover([m.SUPPRESSED, 10, m.SUPPRESSED], 12))
        self.assertFalse(attacker_can_recover([m.SUPPRESSED, 10, m.SUPPRESSED], 13))


class ExactTest(unittest.TestCase):
    def test_fisher_matches_published_row(self):
        # 15/45 vs 5/30 (workbook) and 25/45 vs 5/30 (printed); also a 2x2 of the same form as the subset test
        self.assertAlmostEqual(m.fisher_exact_two_sided(15, 30, 5, 25), 0.18185, places=5)
        self.assertAlmostEqual(m.fisher_exact_two_sided(25, 20, 5, 25), 0.00081, places=5)
        self.assertAlmostEqual(m.fisher_exact_two_sided(11, 4, 2, 27), 1.0931e-5, places=9)
        self.assertEqual(m.fisher_exact_two_sided(0, 5, 0, 5), None)

    def test_fisher_null_table(self):
        self.assertEqual(m.fisher_exact_two_sided(5, 5, 5, 5), 1.0)

    def test_yates(self):
        self.assertAlmostEqual(m.chi2_yates_p(15, 30, 5, 25), 0.1827, places=4)

    def test_p_value_withheld_when_both_cell_is_small(self):
        d = toy(44)
        for i in range(20):
            d["reflux"][i] = 1
        for i in range(17, 21):
            d["delayed_transit"][i] = 1  # 4 patients; 3 of them also reflux -> both = 3
        r = m.cooccurrence(d, exact_tests=True)
        cell = r["matrix"]["reflux|delayed_transit"]
        self.assertEqual(cell["both_positive"], m.SUPPRESSED)
        self.assertIsInstance(cell["fisher_exact_p"], str)
        self.assertTrue(cell["fisher_exact_p"].startswith("withheld"))

    def test_p_value_published_when_both_cell_is_large(self):
        d = toy(44)
        for i in range(10):
            d["reflux"][i] = 1
            d["delayed_transit"][i] = 1
        r = m.cooccurrence(d, exact_tests=True)
        cell = r["matrix"]["reflux|delayed_transit"]
        self.assertEqual(cell["both_positive"], 10)
        self.assertLess(cell["fisher_exact_p"], 1e-6)
        self.assertEqual(cell["fisher_exact_p_bonferroni"], min(1.0, cell["fisher_exact_p"] * 15))

    def test_no_p_value_without_flag(self):
        d = toy(44)
        r = m.cooccurrence(d)
        self.assertNotIn("fisher_exact_p", r["matrix"]["reflux|delayed_transit"])


class RepresentativeSensitivity(unittest.TestCase):
    def test_seeded_and_ordered(self):
        d = toy(40)
        for i in range(0, 40, 4):
            d["defecatory_dysfunction"][i] = d["delayed_transit"][i] = 1
        a = m.representative_sensitivity(d, draws=50)
        b = m.representative_sensitivity(d, draws=50)
        self.assertEqual(a, b)
        self.assertLessEqual(a["p_min"], a["p_median"])
        self.assertLessEqual(a["p_median"], a["p_max"])
        self.assertEqual(a["n_per_draw"], 20)


class Parsing(unittest.TestCase):
    def test_tristate(self):
        self.assertEqual((m.tri("+"), m.tri(" - "), m.tri("NA"), m.tri("")), (1, 0, None, None))

    def test_age_text_cell(self):
        self.assertIs(m.parse_age_adult("17"), False)
        self.assertIs(m.parse_age_adult(18.0), True)
        self.assertIsNone(m.parse_age_adult("n/a"))

    def test_variant_classes_are_notation_inferences(self):
        c = m.classify_variant
        self.assertEqual(c("c.100C>T\n p.(Gln34Ter)"), "null_type")
        self.assertEqual(c("c.100delA\n p.(Lys34Argfs*5)"), "null_type")
        self.assertEqual(c("c.100G>A\n p.(Gly34Arg)"), "structural")
        self.assertEqual(c("c.100_120del\n p.(Gly34_Ala40del)"), "structural")
        self.assertEqual(c("hg19: g.(1_2)_(3_4)dup"), "unresolved")
        self.assertEqual(c("c.(100+1_101-1)_(200+1_?)del"), "unresolved")
        self.assertEqual(c("c.100+1G>A"), "unresolved")


class Cooccurrence(unittest.TestCase):
    def test_counts_and_withholding(self):
        d = toy()
        for i in range(6):
            d["reflux"][i] = 1
        for i in range(3):
            d["abdominal_pain"][i] = 1
        r = m.cooccurrence(d)
        self.assertEqual(r["matrix"]["reflux|reflux"]["both_positive"], 6)
        self.assertEqual(r["matrix"]["abdominal_pain|reflux"]["both_positive"], m.SUPPRESSED)
        self.assertEqual(r["matrix"]["abdominal_pain|reflux"]["expected_both_if_independent"], 1.5)

    def test_pain_without_bowel_feature(self):
        d = toy()
        for i in range(6):
            d["abdominal_pain"][i] = 1
        for i in range(2):
            d["reflux"][i] = 1
        r = m.cooccurrence(d)
        self.assertEqual(r["n_abdominal_pain"], 6)
        # 4 pain-only and 2 with reflux: both sides < 5 => both withheld
        self.assertEqual(r["pain_without_any_other_core_bowel_feature"], m.SUPPRESSED)
        self.assertEqual(r["pain_with_at_least_one_other_core_bowel_feature"], m.SUPPRESSED)

    def test_one_per_family_prefers_proband(self):
        d = toy()
        d["_rel"][0], d["_rel"][1] = "Son", "P"
        idx = m.one_per_family(d)
        self.assertEqual(len(idx), 6)
        self.assertIn(1, idx)
        self.assertNotIn(0, idx)


def docx_with_rows(rows):
    def tc(t):
        return f"<w:tc><w:p><w:r><w:t>{t}</w:t></w:r></w:p></w:tc>"
    body = "".join("<w:tr>" + "".join(tc(c) for c in r) + "</w:tr>" for r in rows)
    xml = f"<w:document><w:body><w:tbl>{body}</w:tbl></w:body></w:document>"
    f = tempfile.NamedTemporaryFile(suffix=".docx", delete=False)
    with zipfile.ZipFile(f.name, "w") as z:
        z.writestr("word/document.xml", xml)
    return f.name


class Reconciliation(unittest.TestCase):
    def test_flags_arithmetic_error_in_published_row(self):
        d = toy(10)
        d["_sex"] = ["M"] * 4 + ["F"] * 6
        d["_adult"] = [True] * 5 + [False] * 5
        for i in (0, 1, 4, 5, 6, 7):  # 6 positive: 2 M, 4 F; 1 adult... recount below
            d["delayed_transit"][i] = 1
        pos_m = sum(d["delayed_transit"][i] == 1 for i in range(4))
        pos_f = 6 - pos_m
        pos_adult = sum(d["delayed_transit"][i] == 1 for i in range(5))
        pos_minor = 6 - pos_adult
        good = ["Delayed gastric/bowel/colonic transit", "6/10", "60.00", f"{pos_m}/4", "x",
                f"{pos_f}/6", "x", ".5", "x", "x", "x", "x", ".5"]
        good[8] = f"{pos_minor}/5"; good[10] = f"{pos_adult}/5"
        ok = m.reconcile(m.parse_docx_table(docx_with_rows([good])), d)
        self.assertEqual(ok["delayed_transit"]["problems"], [])
        bad = list(good); bad[5] = f"{pos_f + 10}/6"
        res = m.reconcile(m.parse_docx_table(docx_with_rows([bad])), d)
        self.assertTrue(any("do not sum" in p for p in res["delayed_transit"]["problems"]))

    def test_stratum_denominator_mismatch_is_flagged(self):
        d = toy(10)
        d["_sex"] = ["M"] * 4 + ["F"] * 6
        d["_adult"] = [True] * 5 + [False] * 5
        for i in (0, 1, 4, 5, 6, 7):
            d["delayed_transit"][i] = 1
        pos_m = sum(d["delayed_transit"][i] == 1 for i in range(4))
        pos_a = sum(d["delayed_transit"][i] == 1 for i in range(5))
        row = ["Delayed gastric/bowel/colonic transit", "6/10", "60.00", f"{pos_m}/4", "x", f"{6 - pos_m}/6", "x",
               ".5", f"{6 - pos_a}/4", "x", f"{pos_a}/6", "x", ".5"]  # age denominators 4/6 vs workbook 5/5
        res = m.reconcile(m.parse_docx_table(docx_with_rows([row])), d)["delayed_transit"]
        self.assertIn("age stratum denominators differ from workbook", res["problems"])
        self.assertNotIn("sex stratum denominators differ from workbook", res["problems"])
        self.assertNotIn("age split numerators differ from workbook", res["problems"])

    def test_parse_docx_unescapes_less_than(self):
        rows = m.parse_docx_table(docx_with_rows([["Patients &lt;18"]]))
        self.assertEqual(rows[0][0], "Patients <18")


class OutputIsAggregateOnly(unittest.TestCase):
    def test_no_patient_level_structures(self):
        d = toy()
        d["abdominal_pain"][0] = 1
        blob = json.dumps({"c": m.cooccurrence(d), "m": m.mechanism_split(d),
                           "f": m.feature_table(d), "s": m.structure(d)})
        for forbidden in ("_ids", "_variant", "Gln1Ter", "LOVD", "AN_0"):
            self.assertNotIn(forbidden, blob)

    def test_mechanism_has_no_feature_by_group_tables(self):
        d = toy(12)
        d["_gene"] = ["COL5A1"] * 6 + ["COL5A2"] * 6
        for i in range(3):
            d["reflux"][i] = 1
        blob = json.dumps(m.mechanism_split(d))
        self.assertNotIn("n_positive_by_level", blob)
        self.assertNotIn("reflux", blob)

    def test_group_below_threshold_is_refused(self):
        d = toy(12)
        d["_gene"] = ["COL5A1"] * 10 + ["COL1A1"] * 2
        with self.assertRaises(AssertionError):
            m.mechanism_split(d)

    def test_col1a1_sensitivity_publishes_no_counts_of_the_remainder(self):
        d = toy(40)
        d["_gene"] = ["COL5A1"] * 34 + ["COL1A1"] * 6
        d["_family"] = list(range(34)) + [100] * 5 + [101]
        d["_variant"] = ["c.1A>T"] * 34 + ["c.2C>T"] * 6
        for i in range(0, 40, 2):
            d["reflux"][i] = 1
        r = m.col1a1_sensitivity(d)
        self.assertEqual((r["n_col1a1"], r["n_families_with_col1a1"], r["largest_col1a1_family"]), (6, 2, 5))
        self.assertEqual(r["n_distinct_variant_strings_in_col1a1"], 1)
        self.assertEqual(set(r["one_person_per_family_without_col1a1"]), {"n", "fisher_exact_p_by_pair"})

    def test_script_has_no_per_patient_writer(self):
        src = (ROOT / "scripts" / "analyze_issue184_ritelli_supplement.py").read_text()
        self.assertEqual(src.count(".write_text("), 1)  # the single --out aggregate JSON


@unittest.skipUnless((DATA_DIR / "MOESM1_ESM.xls").exists() and (DATA_DIR / "MOESM2_ESM.docx").exists(),
                     "local supplement files not present")
class LocalIntegration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        try:
            import xlrd  # noqa: F401
        except ImportError:
            raise unittest.SkipTest("xlrd not installed")
        cls.r = m.audit(DATA_DIR)

    def test_checksums_and_structure(self):
        for v in self.r["files"].values():
            self.assertTrue(v["matches_recorded_checksum"])
        s = self.r["structure"]
        self.assertEqual((s["n_patients"], s["n_families"]), (75, 44))

    def test_published_denominators(self):
        t = self.r["gi_feature_denominators"]
        self.assertEqual((t["delayed_transit"]["n_positive"], t["delayed_transit"]["n_assessed"]), (20, 75))
        self.assertEqual(t["delayed_transit"]["pct_of_assessed"], 26.67)
        self.assertEqual(t["hiatal_hernia"]["n_assessed"], 73)

    def test_no_totals_disagree_with_published_table(self):
        for k, v in self.r["reconciliation_with_published_table"].items():
            self.assertEqual(v["published_total"], v["workbook_total"], k)

    def test_small_cells_withheld(self):
        cell = self.r["cooccurrence"]["matrix"]["abdominal_pain|dysphagia"]["both_positive"]
        self.assertEqual(cell, m.SUPPRESSED)


if __name__ == "__main__":
    unittest.main()
