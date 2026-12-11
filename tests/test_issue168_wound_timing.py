import gzip
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

from scripts import analyze_issue168_wound_timing as analysis
from scripts import fetch_issue168_wound_data as acquisition


class WoundTimingTest(unittest.TestCase):
    def test_analysis_output_guard_blocks_nonignored_repository_paths(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            repo = Path(temp_dir)
            tracked_output = repo / "research" / "sample_values.tsv"
            with patch.object(analysis.subprocess, "run", return_value=type("Result", (), {"returncode": 1})()) as run:
                with self.assertRaisesRegex(ValueError, "ignored path"):
                    analysis.validate_output_path(tracked_output, repo)
                run.assert_called_once()
            ignored_output = repo / "data" / "issue-168" / "results"
            with patch.object(analysis.subprocess, "run", return_value=type("Result", (), {"returncode": 0})()) as run:
                analysis.validate_output_path(ignored_output, repo)
                run.assert_called_once()
            outside_output = Path(temp_dir).parent / "outside-eds-results"
            with patch.object(analysis.subprocess, "run") as run:
                analysis.validate_output_path(outside_output, repo)
                run.assert_not_called()

    def test_acquisition_filelist_excludes_full_archive_and_reads_sample_sizes(self):
        text = (
            "#Archive/File\tName\tTime\tSize\tType\n"
            "Archive\tGSE241132_RAW.tar\t2024-09-05\t775905280\tTAR\n"
            "File\tGSM7717079_PWH26D0.zip\t2023-08-17\t51157062\tZIP\n"
        )
        self.assertEqual(acquisition.parse_filelist(text), {"GSM7717079_PWH26D0.zip": 51157062})

    def test_reads_source_labels_and_aggregates_fibroblast_counts(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            archive_path = root / "GSM7717079_PWH26D0.zip"
            features = "".join(f"ENSG{i:06d}\t{gene}\tGene Expression\n" for i, gene in enumerate(analysis.PANEL))
            barcodes = "B1-1\nB2-1\nB3-1\nB4-1\nB5-1\n"
            entries = []
            for col in (1, 2):
                for row in range(1, len(analysis.PANEL) + 1):
                    entries.append(f"{row} {col} {10 if row == 1 else 2}\n")
            for row in range(1, len(analysis.PANEL) + 1):
                entries.append(f"{row} 3 100\n")
            matrix = (
                "%%MatrixMarket matrix coordinate integer general\n"
                "%metadata_json: {}\n"
                f"{len(analysis.PANEL)} 5 {len(entries)}\n"
                + "".join(entries)
            )
            with zipfile.ZipFile(archive_path, "w") as archive:
                for name, content in (
                    ("PWH26D0/PWH26D0_features.tsv.gz", features),
                    ("PWH26D0/PWH26D0_barcodes.tsv.gz", barcodes),
                    ("PWH26D0/PWH26D0_matrix.mtx.gz", matrix),
                ):
                    archive.writestr(name, gzip.compress(content.encode()))
            analysis.EXPECTED_SIZES[archive_path.name] = archive_path.stat().st_size

            metadata_path = root / "metadata.tsv.gz"
            with gzip.open(metadata_path, "wt") as output:
                output.write("barcode\torig.ident\tCondition\tDoublet\tnewMainCellTypes\n")
                output.write("PWH26D0_B1-1\tPWH26D0\tSkin\tSinglet\tFibroblast\n")
                output.write("PWH26D0_B2-1\tPWH26D0\tSkin\tSinglet\tFibroblast\n")
                output.write("PWH26D0_B3-1\tPWH26D0\tSkin\tSinglet\tKeratinocyte\n")
                output.write("PWH26D0_B4-1\tPWH26D0\tSkin\tDoublet\tFibroblast\n")

            sample, genes = analysis.summarize_sample(
                archive_path,
                "GSM7717079",
                "Donor5",
                "PWH26D0",
                "Skin",
                analysis.read_metadata(metadata_path),
            )

            self.assertEqual(sample["total_matrix_cells"], 5)
            self.assertEqual(sample["all_singlet_cells"], 3)
            self.assertEqual(sample["fibroblast_singlet_cells"], 2)
            self.assertEqual(sample["unannotated_filtered_barcodes_excluded"], 1)
            self.assertEqual(sample["fibroblast_umi_denominator"], 52)
            self.assertEqual(genes[0]["count"], 20)
            self.assertAlmostEqual(genes[0]["cpm"], 20 / 52 * 1_000_000)

    def test_aggregate_reports_donor_direction_without_cell_level_inference(self):
        rows = []
        for donor, condition, ratio in (
            ("Donor3", "Skin", 1), ("Donor3", "Wound7", 2),
            ("Donor4", "Skin", 1), ("Donor4", "Wound7", 4),
            ("Donor5", "Skin", 1), ("Donor5", "Wound7", 8),
        ):
            for gene in analysis.PANEL:
                cpm = ratio if condition == "Wound7" else 1
                rows.append({"donor": donor, "condition": condition, "gene": gene, "cpm": cpm, "count_pseudocount_cpm": cpm})
        result = analysis.aggregate(rows)[0]
        self.assertEqual(result["paired_donor_count"], 3)
        self.assertAlmostEqual(result["geometric_mean_ratio"], 4)
        self.assertEqual(result["donors_increased"], 3)

    def test_secondary_condition_uses_same_donor_paired_summary(self):
        rows = []
        for donor in ("Donor3", "Donor4", "Donor5"):
            for condition, value in (("Skin", 1), ("Wound1", 0.25), ("Wound30", 9)):
                for gene in analysis.PANEL:
                    rows.append({"donor": donor, "condition": condition, "gene": gene, "count_pseudocount_cpm": value})
        day1 = analysis.aggregate_condition(rows, "Wound1")[0]
        day30 = analysis.aggregate_condition(rows, "Wound30")[0]
        self.assertEqual(day1["contrast"], "Wound1_versus_Skin")
        self.assertAlmostEqual(day1["geometric_mean_ratio"], 0.25)
        self.assertAlmostEqual(day30["geometric_mean_ratio"], 9)


if __name__ == "__main__":
    unittest.main()
