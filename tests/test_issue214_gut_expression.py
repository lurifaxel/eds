"""Offline tests for the gut collagen V expression comparison (issue #214)."""
import gzip
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import analyze_gut_collagen_v_expression as g  # noqa: E402


def test_bands_are_exhaustive_with_no_gap():
    """Every ratio gets exactly one reading, including the boundaries and the middle."""
    for ratio in (0.0, 0.05, 0.10, 0.1000001, 0.18, 0.2499999, 0.25, 0.9, 5.0):
        assert g.classify(ratio) in ("supports", "does_not_support", "inconclusive")


@pytest.mark.parametrize("ratio,reading", [
    (0.25, "supports"), (0.6, "supports"),
    (0.10, "does_not_support"), (0.0, "does_not_support"),
    (0.11, "inconclusive"), (0.24, "inconclusive"), (0.17, "inconclusive"),
])
def test_reading_at_the_boundaries(ratio, reading):
    assert g.classify(ratio) == reading


def test_the_middle_is_inconclusive_not_resolved():
    """The lesson of #205: a gap between bands must be named, not leaned on."""
    assert g.classify(0.15) == "inconclusive"


def test_skin_reference_is_the_mean_of_both_skin_tissues():
    values = {"Skin_Sun_Exposed_Lower_leg": 100.0, "Skin_Not_Sun_Exposed_Suprapubic": 60.0}
    assert g.skin_reference(values) == 80.0


def test_primary_and_secondary_sets_do_not_overlap():
    assert not set(g.PRIMARY) & set(g.SECONDARY)


def test_omentum_is_secondary_only():
    assert "Adipose_Visceral_Omentum" in g.SECONDARY
    assert "Adipose_Visceral_Omentum" not in g.PRIMARY


def _write(tmp_path, rows, tissues):
    path = tmp_path / "med.gct.gz"
    with gzip.open(path, "wt") as handle:
        handle.write("#1.2\n1\t2\n")
        handle.write("Name\tDescription\t" + "\t".join(tissues) + "\n")
        for gene, values in rows.items():
            handle.write(f"{gene}.9\tX\t" + "\t".join(str(v) for v in values) + "\n")
    return path


def test_reads_and_analyses_a_synthetic_table(tmp_path):
    tissues = ["Skin_Sun_Exposed_Lower_leg", "Skin_Not_Sun_Exposed_Suprapubic", "Stomach"]
    rows = {g.GENES["COL5A1"]: [100, 100, 30], g.GENES["COL5A2"]: [200, 200, 10],
            g.GENES["COL1A1"]: [1000, 1000, 500], g.GENES["COL3A1"]: [900, 900, 100]}
    table = g.read_median_tpm(_write(tmp_path, rows, tissues))
    out = g.analyse(table, ("Stomach",))
    assert out["COL5A1"]["tissues"]["Stomach"]["ratio_to_skin"] == pytest.approx(0.30)
    assert out["COL5A1"]["tissues"]["Stomach"]["reading"] == "supports"
    assert out["COL5A2"]["tissues"]["Stomach"]["reading"] == "does_not_support"
    assert out["COL5A1"]["tissues"]["Stomach"]["col5a1_to_col1a1"] == pytest.approx(0.06)


def test_each_gene_is_read_against_its_own_skin_level(tmp_path):
    tissues = ["Skin_Sun_Exposed_Lower_leg", "Skin_Not_Sun_Exposed_Suprapubic", "Stomach"]
    rows = {g.GENES["COL5A1"]: [10, 10, 5], g.GENES["COL5A2"]: [1000, 1000, 5],
            g.GENES["COL1A1"]: [1, 1, 1], g.GENES["COL3A1"]: [1, 1, 1]}
    out = g.analyse(g.read_median_tpm(_write(tmp_path, rows, tissues)), ("Stomach",))
    assert out["COL5A1"]["tissues"]["Stomach"]["reading"] == "supports"
    assert out["COL5A2"]["tissues"]["Stomach"]["reading"] == "does_not_support"


def test_missing_gene_fails_loudly(tmp_path):
    rows = {g.GENES["COL5A1"]: [1, 1, 1]}
    with pytest.raises(ValueError):
        g.read_median_tpm(_write(tmp_path, rows, ["a", "b", "c"]))


def test_zero_skin_reference_does_not_divide_by_zero(tmp_path):
    tissues = ["Skin_Sun_Exposed_Lower_leg", "Skin_Not_Sun_Exposed_Suprapubic", "Stomach"]
    rows = {k: [0, 0, 5] for k in g.GENES.values()}
    out = g.analyse(g.read_median_tpm(_write(tmp_path, rows, tissues)), ("Stomach",))
    assert out["COL5A1"]["tissues"]["Stomach"]["ratio_to_skin"] is None
