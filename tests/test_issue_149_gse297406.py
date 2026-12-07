import csv
import gzip
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "analyze_gse297406_passage.R"


class GSE297406AnalysisTests(unittest.TestCase):
    def test_analysis_maps_fixed_panel_and_flags_duplicate_symbols(self):
        if shutil.which("Rscript") is None:
            self.skipTest("Rscript is required")
        dependencies = subprocess.run(
            ["Rscript", "-e", 'quit(status=ifelse(requireNamespace("edgeR", quietly=TRUE) && requireNamespace("limma", quietly=TRUE), 0, 1))'],
            capture_output=True,
            check=False,
        )
        if dependencies.returncode:
            self.skipTest("edgeR and limma are required")
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            counts_path = tmp / "counts.csv.gz"
            output = tmp / "output"
            genes = [
                ("LOW", 1, [0] * 8),
                ("COL5A1", 1289, [100, 110, 95, 105, 80, 85, 90, 75]),
                ("COL5A2", 1290, [90, 100, 110, 95, 70, 65, 75, 80]),
                ("COL1A1", 1277, [200] * 8),
                ("COL1A2", 1278, [150] * 8),
                ("COL3A1", 1281, [80] * 8),
                ("COL11A1", 1301, [15] * 8),
                ("COL11A2", 1302, [10] * 8),
                ("COL11A2", 1302, [2] * 8),
                ("CDKN1A", 1026, [40] * 8),
                ("CDKN2A", 1029, [20] * 8),
                ("MKI67", 4288, [40] * 8),
                ("PCNA", 5111, [40] * 8),
                ("TOP2A", 7153, [40] * 8),
                ("OTHER", 9999, [1000, 900, 1100, 1000, 900, 1000, 950, 1050]),
            ]
            header = ["Gene ID", "Entrez ID"] + [f"p{passage}_{rep}" for passage in (5, 15) for rep in range(1, 5)]
            with gzip.open(counts_path, "wt", newline="", encoding="utf-8") as handle:
                writer = csv.writer(handle)
                writer.writerow(header)
                for symbol, entrez, values in genes:
                    writer.writerow([symbol, entrez, *values])
            subprocess.run(["Rscript", str(SCRIPT), str(counts_path), str(output)], check=True)
            with (output / "fixed_panel_summary.csv").open(newline="") as handle:
                rows = {row["gene"]: row for row in csv.DictReader(handle)}
            self.assertEqual(len(rows), 12)
            self.assertEqual(rows["COL5A1"]["mapping"], "direct_unique_symbol")
            self.assertEqual(rows["COL11A2"]["mapping"], "duplicate_direct_rows")
            self.assertTrue(float(rows["COL5A1"]["ratio_p15_vs_p5"]) < 1)
            testable = sorted(
                (float(row["p_value"]), gene)
                for gene, row in rows.items()
                if row["p_value"]
            )
            expected_bh = {}
            running = 1.0
            for rank in range(len(testable), 0, -1):
                p_value, gene = testable[rank - 1]
                running = min(running, p_value * 12 / rank, 1.0)
                expected_bh[gene] = running
            self.assertAlmostEqual(float(rows["COL5A1"]["p_bh_fixed_panel"]), expected_bh["COL5A1"])
            self.assertTrue((output / "fitted_model.rds").is_file())
            self.assertTrue((output / "normalization_summary.csv").is_file())


if __name__ == "__main__":
    unittest.main()
