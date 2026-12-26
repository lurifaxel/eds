"""Offline tests for the single-cell gut comparison (issue 214).

They build tiny h5ad-shaped files with h5py, so the loader is exercised end to end without any
download. unittest, so `python3 -m unittest discover -s tests` runs them.
"""
import sys
import tempfile
import unittest
from pathlib import Path

try:
    import h5py
    import numpy as np
except ImportError as exc:  # optional analysis environment: requirements-issue214-single-cell.txt
    raise unittest.SkipTest(f"single-cell analysis dependencies unavailable: {exc}")

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import analyze_gut_single_cell_collagen_v as sc  # noqa: E402

FEATURES = ["COL5A1", "COL5A2", "COL1A1", "GAPDH", "ACTB", "peak1", "peak2"]
RNA = [True, True, True, True, True, False, False]


def write_categorical(group, name, values):
    cats = sorted(set(values))
    sub = group.create_group(name)
    sub.create_dataset("categories", data=np.array(cats, dtype="S"))
    sub.create_dataset("codes", data=np.array([cats.index(v) for v in values], dtype="int8"))


def make_h5ad(path, rows, donors, celltypes, modalities, doublets=None):
    """rows: list of dict feature->count. Builds layers/raw CSR, obs and var like the real files."""
    n = len(rows)
    indptr, indices, data = [0], [], []
    for r in rows:
        for f, c in r.items():
            indices.append(FEATURES.index(f))
            data.append(c)
        indptr.append(len(indices))
    with h5py.File(path, "w") as h:
        raw = h.create_group("layers").create_group("raw")
        raw.create_dataset("indptr", data=np.array(indptr, dtype="int64"))
        raw.create_dataset("indices", data=np.array(indices, dtype="int32"))
        raw.create_dataset("data", data=np.array(data, dtype="float32"))
        var = h.create_group("var")
        var.attrs["_index"] = "_index"
        var.create_dataset("_index", data=np.array(FEATURES, dtype="S"))
        write_categorical(var, "modality", ["RNA" if x else "ATAC" for x in RNA])
        obs = h.create_group("obs")
        write_categorical(obs, "donorID", donors)
        write_categorical(obs, "CelltypeBroad", celltypes)
        write_categorical(obs, "modality", modalities)
        d = obs.create_group("predicted_doublet")
        d.create_dataset("values", data=np.array(doublets or [False] * n, dtype=bool))
        d.create_dataset("mask", data=np.zeros(n, dtype=bool))


class LoaderTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.path = Path(self._tmp.name) / "t.h5ad"

    def test_counts_and_rna_totals_ignore_atac_peaks(self):
        rows = [{"COL5A1": 2, "GAPDH": 8, "peak1": 100}, {"COL5A2": 3, "ACTB": 7}]
        make_h5ad(self.path, rows, ["d1", "d1"], ["Fibroblast"] * 2, ["expression-only"] * 2)
        t = sc.load_tissue(self.path)
        self.assertEqual(list(t["gene_counts"]["COL5A1"]), [2, 0])
        self.assertEqual(list(t["rna_total"]), [10, 10])   # the 100 peak counts are not RNA

    def test_accessibility_only_nuclei_are_excluded(self):
        rows = [{"COL5A1": 1, "GAPDH": 9}] * 3
        make_h5ad(self.path, rows, ["d1"] * 3, ["Fibroblast"] * 3,
                  ["expression-only", "accessibility-only", "bothModality"])
        self.assertEqual(list(sc.load_tissue(self.path)["keep"]), [True, False, True])

    def test_predicted_doublets_are_excluded(self):
        rows = [{"COL5A1": 1, "GAPDH": 9}] * 3
        make_h5ad(self.path, rows, ["d1"] * 3, ["Fibroblast"] * 3, ["expression-only"] * 3,
                  doublets=[False, True, False])
        self.assertEqual(list(sc.load_tissue(self.path)["keep"]), [True, False, True])

    def test_chunking_gives_the_same_answer_as_one_pass(self):
        rows = [{"COL5A1": i % 4, "GAPDH": 10 - i % 4} for i in range(25)]
        make_h5ad(self.path, rows, ["d1"] * 25, ["Fibroblast"] * 25, ["expression-only"] * 25)
        whole = sc.load_tissue(self.path)
        original = sc.CHUNK_ROWS
        try:
            sc.CHUNK_ROWS = 4
            chunked = sc.load_tissue(self.path)
        finally:
            sc.CHUNK_ROWS = original
        np.testing.assert_array_equal(whole["gene_counts"]["COL5A1"], chunked["gene_counts"]["COL5A1"])
        np.testing.assert_array_equal(whole["rna_total"], chunked["rna_total"])

    def test_rows_with_no_counts_are_handled(self):
        rows = [{"COL5A1": 1, "GAPDH": 9}, {}, {"GAPDH": 5}]
        make_h5ad(self.path, rows, ["d1"] * 3, ["Fibroblast"] * 3, ["expression-only"] * 3)
        t = sc.load_tissue(self.path)
        self.assertEqual(list(t["rna_total"]), [10, 0, 5])


def tissue(counts, totals, donors, celltypes, keep=None):
    n = len(counts)
    return {"gene_counts": {"COL5A1": np.array(counts, float), "COL5A2": np.zeros(n), "COL1A1": np.zeros(n)},
            "rna_total": np.array(totals, float), "donor": np.array(donors, dtype=object),
            "celltype": np.array(celltypes, dtype=object),
            "keep": np.array(keep if keep is not None else [True] * n)}


class PseudobulkTests(unittest.TestCase):
    def test_cpm_is_summed_counts_over_summed_totals(self):
        t = tissue([1] * 40, [100] * 40, ["d1"] * 40, ["Fibroblast"] * 40)
        self.assertAlmostEqual(sc.pseudobulk(t, "COL5A1")["Fibroblast"]["d1"]["cpm"], 1e6 * 40 / 4000)

    def test_a_group_below_the_minimum_nuclei_is_dropped(self):
        t = tissue([1] * 29, [100] * 29, ["d1"] * 29, ["Fibroblast"] * 29)
        self.assertEqual(sc.pseudobulk(t, "COL5A1"), {})

    def test_exactly_the_minimum_is_kept(self):
        t = tissue([1] * 30, [100] * 30, ["d1"] * 30, ["Fibroblast"] * 30)
        self.assertIn("Fibroblast", sc.pseudobulk(t, "COL5A1"))

    def test_excluded_nuclei_do_not_count_toward_the_minimum(self):
        keep = [True] * 29 + [False] * 5
        t = tissue([1] * 34, [100] * 34, ["d1"] * 34, ["Fibroblast"] * 34, keep)
        self.assertEqual(sc.pseudobulk(t, "COL5A1"), {})

    def test_donors_are_kept_separate(self):
        t = tissue([1] * 30 + [3] * 30, [100] * 60, ["a"] * 30 + ["b"] * 30, ["Fibroblast"] * 60)
        pb = sc.pseudobulk(t, "COL5A1")["Fibroblast"]
        self.assertEqual(set(pb), {"a", "b"})
        self.assertLess(pb["a"]["cpm"], pb["b"]["cpm"])


class ReadingTests(unittest.TestCase):
    def donors(self, *cpms):
        return {f"d{i}": {"cpm": c, "nuclei": 50} for i, c in enumerate(cpms)}

    def test_fewer_than_two_donors_is_not_assessable(self):
        self.assertIsNone(sc.tissue_value(self.donors(5.0)))

    def test_two_donors_are_averaged(self):
        self.assertEqual(sc.tissue_value(self.donors(4.0, 8.0)), 6.0)

    def test_no_donors_is_not_assessable(self):
        self.assertIsNone(sc.tissue_value(None))

    def test_skin_reference_is_the_mean_of_both_skin_tissues(self):
        self.assertEqual(sc.skin_reference([10.0, 30.0]), 20.0)

    def test_a_non_assessable_skin_tissue_makes_the_reference_unavailable(self):
        self.assertIsNone(sc.skin_reference([10.0, None]))

    def test_the_reading_uses_the_exhaustive_bands(self):
        self.assertEqual(sc.reading(5.0, 20.0), "supports")          # 0.25
        self.assertEqual(sc.reading(2.0, 20.0), "does_not_support")  # 0.10
        self.assertEqual(sc.reading(3.0, 20.0), "inconclusive")      # 0.15

    def test_a_missing_value_or_reference_is_not_assessable_not_read(self):
        self.assertEqual(sc.reading(None, 20.0), "not_assessable")
        self.assertEqual(sc.reading(5.0, None), "not_assessable")
        self.assertEqual(sc.reading(5.0, 0.0), "not_assessable")


class SharesTests(unittest.TestCase):
    def test_shares_of_counts_and_nuclei_sum_to_one(self):
        t = tissue([4, 0, 0, 6], [10] * 4, ["d"] * 4, ["A", "A", "B", "B"])
        s = sc.shares(t, "COL5A1")
        self.assertAlmostEqual(sum(v["share_of_counts"] for v in s.values()), 1.0)
        self.assertAlmostEqual(sum(v["share_of_nuclei"] for v in s.values()), 1.0)
        self.assertAlmostEqual(s["B"]["enrichment"], 0.6 / 0.5)

    def test_a_tissue_with_no_gene_counts_has_no_shares_of_counts(self):
        t = tissue([0, 0], [10, 10], ["d", "d"], ["A", "B"])
        self.assertIsNone(sc.shares(t, "COL5A1")["A"]["share_of_counts"])


class AnalyseTests(unittest.TestCase):
    def test_end_to_end_on_synthetic_tissues(self):
        def fib(rate, donors=("a", "b"), n=40):
            return tissue([rate] * (n * len(donors)), [100] * (n * len(donors)),
                          [d for d in donors for _ in range(n)], ["Fibroblast"] * (n * len(donors)))
        tissues = {t: fib(10) for t in sc.SKIN}
        tissues.update({"Stomach": fib(10), "Colon_Sigmoid": fib(1), "Colon_Transverse": fib(1.5),
                        "Small_Intestine_Terminal_Ileum": fib(5, donors=("a",))})
        r = sc.analyse(tissues)["readings"]["COL5A1"]["prespecified"]
        self.assertEqual(r["Stomach"]["reading"], "supports")
        self.assertEqual(r["Colon_Sigmoid"]["reading"], "does_not_support")
        self.assertEqual(r["Colon_Transverse"]["reading"], "inconclusive")
        self.assertEqual(r["Small_Intestine_Terminal_Ileum"]["reading"], "not_assessable")

    def test_col5a2_is_labelled_exploratory(self):
        tissues = {t: tissue([1] * 80, [100] * 80, ["a"] * 40 + ["b"] * 40, ["Fibroblast"] * 80)
                   for t in sc.GUT + sc.SKIN}
        self.assertIn("exploratory", sc.analyse(tissues)["readings"]["COL5A2"])

    def test_the_primary_population_is_fibroblast(self):
        self.assertEqual(sc.PRIMARY_CELLTYPE, "Fibroblast")


if __name__ == "__main__":
    unittest.main()
