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

    def test_two_withheld_cells_need_no_extra(self):
        self.assertEqual(m.disclose_partition([2, 3, 20]), ["<5", "<5", 20])

    def test_zero_is_not_chosen_as_complement(self):
        self.assertEqual(m.disclose_partition([3, 0, 20]), ["<5", 0, "<5"])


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
