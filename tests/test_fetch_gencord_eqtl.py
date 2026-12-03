import importlib.util
import io
from pathlib import Path


SPEC = importlib.util.spec_from_file_location(
    "fetch_gencord_eqtl",
    Path(__file__).parents[1] / "scripts" / "fetch_gencord_eqtl.py",
)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_filter_rows_keeps_col5_eqtls():
    fixture = io.StringIO(
        "SNP_label\tGENE_ID\tpvalue\n"
        "rs1\tENSG00000130635.10_1_2\t0.001\t\n"
        "rs2\tENSG00000204262.10_2_3\t0.002\t\n"
        "rs3\tENSG00000000001.1_3_4\t0.003\t\n"
    )
    rows = MODULE.filter_rows(fixture)
    assert [row["SNP_label"] for row in rows] == ["rs1", "rs2"]
    assert None not in rows[0]
