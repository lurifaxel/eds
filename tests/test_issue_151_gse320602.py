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
                        value = base * (2 + line * 0.5)
                    else:
                        value = base
                    values.append(round(value * (1 + line * 0.01 + replicate * 0.005)))
                writer.writerow([gene, *values])

    def run_script(self, matrix, output_dir, expected_sha256="-"):
        return subprocess.run(
            [R_SCRIPT, str(SCRIPT), str(matrix), str(output_dir), expected_sha256],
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

            ci_check = r'''
args <- commandArgs(trailingOnly=TRUE)
line_values <- read.csv(args[[1]], stringsAsFactors=FALSE)
summary <- read.csv(args[[2]], stringsAsFactors=FALSE)
for (i in seq_len(nrow(summary))) {
  groups <- strsplit(summary$contrast[[i]], " minus ", fixed=TRUE)[[1]]
  gene <- summary$gene[[i]]
  left <- line_values$mean_log2_cpm[line_values$gene == gene & line_values$tissue == groups[[1]]]
  right <- line_values$mean_log2_cpm[line_values$gene == gene & line_values$tissue == groups[[2]]]
  interval <- t.test(left, right, var.equal=FALSE)$conf.int
  expected <- c(mean(left) - mean(right), interval[[1]], interval[[2]])
  observed <- c(summary$log2_difference[[i]], summary$welch_ci_lower[[i]], summary$welch_ci_upper[[i]])
  if (max(abs(expected - observed)) > 1e-10) stop("Incorrect contrast or Welch interval")
}
'''
            check = subprocess.run(
                [R_SCRIPT, "-e", ci_check, str(output / "line_values_local.csv"), str(output / "contrast_summary.csv")],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(check.returncode, 0, check.stderr)

    def test_stops_when_required_gene_mapping_is_missing(self):
        with tempfile.TemporaryDirectory() as temporary:
            temp = Path(temporary)
            matrix = temp / "counts.txt.gz"
            self.write_fixture(matrix, omit="ENSG00000204262_COL5A2")
            result = self.run_script(matrix, temp / "output")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Missing directly mapped panel genes", result.stderr)

    def test_refuses_to_write_local_values_in_tracked_repository_paths(self):
        with tempfile.TemporaryDirectory() as temporary:
            matrix = Path(temporary) / "counts.txt.gz"
            self.write_fixture(matrix)
            output = ROOT / "tests" / "issue151-private-output-must-not-be-created"
            result = self.run_script(matrix, output)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("under ignored data/", result.stderr)
            self.assertFalse(output.exists())

    def test_refuses_relative_and_symlink_paths_into_repository(self):
        with tempfile.TemporaryDirectory() as temporary:
            temp = Path(temporary)
            matrix = temp / "counts.txt.gz"
            self.write_fixture(matrix)
            link = temp / "repo-tests"
            link.symlink_to(ROOT / "tests", target_is_directory=True)
            outputs = [
                "tests/issue151-relative-private-output",
                str(link / ".." / "issue151-linked-private-output"),
            ]
            for output in outputs:
                with self.subTest(output=output):
                    result = subprocess.run(
                        [R_SCRIPT, str(SCRIPT), str(matrix), output, "-"],
                        cwd=ROOT, capture_output=True, text=True, check=False,
                    )
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn("under ignored data/", result.stderr)
            self.assertFalse((ROOT / outputs[0]).exists())
            self.assertFalse((ROOT / "issue151-linked-private-output").exists())

    def test_allows_outputs_only_under_gitignored_data(self):
        with tempfile.TemporaryDirectory() as temporary:
            matrix = Path(temporary) / "counts.txt.gz"
            self.write_fixture(matrix)
            output = ROOT / "data" / "issue-151-test-local-output"
            try:
                result = self.run_script(matrix, output)
                self.assertEqual(result.returncode, 0, result.stderr)
                check = subprocess.run(
                    ["git", "-C", str(ROOT), "check-ignore", "-q", "--no-index", "--", str(output / "line_values_local.csv")],
                    check=False,
                )
                self.assertEqual(check.returncode, 0)
                self.assertTrue((output / "line_values_local.csv").is_file())
            finally:
                shutil.rmtree(output, ignore_errors=True)

    def test_rejects_an_unexpected_source_checksum(self):
        with tempfile.TemporaryDirectory() as temporary:
            temp = Path(temporary)
            matrix = temp / "counts.txt.gz"
            self.write_fixture(matrix)
            result = self.run_script(matrix, temp / "output", "0" * 64)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("does not match", result.stderr)


if __name__ == "__main__":
    unittest.main()
