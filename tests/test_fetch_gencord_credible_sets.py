import importlib.util
import io
from pathlib import Path


SPEC = importlib.util.spec_from_file_location(
    "fetch_gencord_credible_sets",
    Path(__file__).parents[1] / "scripts" / "fetch_gencord_credible_sets.py",
)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_filter_rows_keeps_only_col5_genes():
    fixture = io.StringIO(
        "gene_id\tvariant\tpip\n"
        "ENSG00000130635\tchr9_1_A_G\t0.8\n"
        "ENSG00000204262\tchr2_2_C_T\t0.4\n"
        "ENSG00000000001\tchr1_3_G_A\t0.9\n"
    )
    rows = MODULE.filter_rows(fixture)
    assert [row["gene_id"] for row in rows] == [
        "ENSG00000130635", "ENSG00000204262"
    ]
