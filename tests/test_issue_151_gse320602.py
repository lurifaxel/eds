import csv
import gzip
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "analyze_gse320602_tissue_origin.R"
R_SCRIPT = shutil.which("Rscript")
HAS_EDGER = False
if R_SCRIPT:
    check = subprocess.run(
        [R_SCRIPT, "-e", 'quit(status=ifelse(requireNamespace("edgeR", quietly=TRUE), 0, 1))'],
        capture_output=True,
        check=False,
    )
    HAS_EDGER = check.returncode == 0


@unittest.skipUnless(R_SCRIPT and HAS_EDGER, "Rscript and edgeR are required")
class GSE320602TissueOriginTests(unittest.TestCase):
    genes = {
        "ENSG00000130635_COL5A1": 400,
        "ENSG00000204262_COL5A2": 200,
        "ENSG00000108821_COL1A1": 1000,
        "ENSG00000164692_COL1A2": 800,
        "ENSG00000168542_COL3A1": 700,
        "ENSG00000011465_DCN": 500,
        "ENSG00000139329_LUM": 450,
        "ENSG00000115414_FN1": 600,
    }

    def write_fixture(self, path, omit=None):
        samples = [
            f"{tissue}_FB{line}_replicate_{replicate}"
            for tissue in ("Dermal", "Oral", "Lung")
            for line in (1, 2, 3)
            for replicate in (1, 2)
        ]
        genes = {gene: value for gene, value in self.genes.items() if gene != omit}
        for index in range(120):
            genes[f"ENSG99999{index:05d}_BACKGROUND{index}"] = 1500 + index

        with gzip.open(path, "wt", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
            writer.writerow(["geneID", *samples])
            for gene, base in genes.items():
                values = []
                for sample in samples:
                    tissue, line, replicate = sample.split("_")[:1][0], int(sample.split("_")[1][2:]), int(sample.rsplit("_", 1)[1])
                    if gene == "ENSG00000130635_COL5A1" and tissue == "Dermal":
                        value = base * 2
                    else:
                        value = base
                    values.append(round(value * (1 + line * 0.01 + replicate * 0.005)))
                writer.writerow([gene, *values])

    def run_script(self, matrix, output_dir):
        return subprocess.run(
            [R_SCRIPT, str(SCRIPT), str(matrix), str(output_dir)],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_aggregates_within_line_and_reports_unpaired_tissue_contrasts(self):
        with tempfile.TemporaryDirectory() as temporary:
            temp = Path(temporary)
            matrix = temp / "counts.txt.gz"
            output = temp / "output"
            self.write_fixture(matrix)
            result = self.run_script(matrix, output)
            self.assertEqual(result.returncode, 0, result.stderr)

            with (output / "contrast_summary.csv").open(newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(len(rows), 16)
            col5a1 = [row for row in rows if row["gene"] == "COL5A1"]
            self.assertEqual({row["contrast"] for row in col5a1}, {"Dermal minus Oral", "Dermal minus Lung"})
            self.assertTrue(all(row["n_lines_left"] == "3" and row["n_lines_right"] == "3" for row in col5a1))
            self.assertTrue(all(float(row["log2_difference"]) > 0.7 for row in col5a1))
            self.assertTrue(all(row["pairwise_line_comparisons"] == "9" for row in col5a1))
            self.assertTrue(all(0 <= int(row["pairwise_line_directions_aligned"]) <= 9 for row in col5a1))
            self.assertNotIn("p_value", rows[0])
            self.assertNotIn("cell_line", rows[0])

            with (output / "line_values_local.csv").open(newline="") as handle:
                local_rows = list(csv.DictReader(handle))
            self.assertEqual(len(local_rows), 72)
            provenance = (output / "provenance_local.txt").read_text()
            self.assertIn("Input SHA-256:", provenance)
            self.assertIn("edgeR:", provenance)

    def test_stops_when_required_gene_mapping_is_missing(self):
        with tempfile.TemporaryDirectory() as temporary:
            temp = Path(temporary)
            matrix = temp / "counts.txt.gz"
            self.write_fixture(matrix, omit="ENSG00000204262_COL5A2")
            result = self.run_script(matrix, temp / "output")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Missing directly mapped panel genes", result.stderr)

    def test_refuses_to_write_local_values_inside_repository(self):
        with tempfile.TemporaryDirectory() as temporary:
            matrix = Path(temporary) / "counts.txt.gz"
            self.write_fixture(matrix)
            output = ROOT / "tests" / "issue151-private-output-must-not-be-created"
            result = self.run_script(matrix, output)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("outside the repository", result.stderr)
            self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
