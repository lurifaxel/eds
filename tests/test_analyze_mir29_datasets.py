import gzip
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import analyze_mir29_datasets as analysis


class ParsePlatformTests(unittest.TestCase):
    def test_reads_exact_gene_symbol_mappings(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "platform.txt"
            path.write_text(
                "ID\tGene title\tGene symbol\n"
                "probe1\talpha\tCOL5A1\n"
                "probe2\tmultiple\tCOL5A1 /// COL5A2\n",
                encoding="utf-8",
            )
            self.assertEqual(
                analysis.read_platform(path),
                {"probe1": "COL5A1", "probe2": "COL5A1 /// COL5A2"},
            )


class ParseGeoTests(unittest.TestCase):
    def test_reads_processed_soft_table_and_metadata(self):
        content = (
            "!Sample_title = cellline1_rep1\n"
            "!Sample_channel_count = 2\n"
            "!Sample_source_name_ch1 = miR-29b transfected cell line 1\n"
            "!Sample_source_name_ch2 = Negative control transfected cell line 1\n"
            "!Sample_data_row_count = 1\n"
            "!sample_table_begin\nID_REF\tVALUE\nprobe1\t-0.25\n!sample_table_end\n"
        )
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.soft"
            path.write_text(content, encoding="utf-8")
            metadata, table = analysis.parse_soft_sample(path)
        self.assertEqual(metadata["title"], "cellline1_rep1")
        self.assertEqual(table, {"probe1": -0.25})

    def test_reads_series_matrix_values_and_sample_metadata(self):
        content = (
            '!Sample_title\t"control"\t"KD"\n'
            '!Sample_platform_id\t"GPL6244"\t"GPL6244"\n'
            '!series_matrix_table_begin\n'
            '"ID_REF"\t"GSM1"\t"GSM2"\n'
            '"probe1"\t"8.0"\t"9.0"\n'
            '!series_matrix_table_end\n'
        )
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "matrix.txt.gz"
            with gzip.open(path, "wt", encoding="utf-8") as stream:
                stream.write(content)
            header, metadata, rows = analysis.parse_series_matrix(path)
        self.assertEqual(header, ["ID_REF", "GSM1", "GSM2"])
        self.assertEqual(metadata["title"], ["control", "KD"])
        self.assertEqual(rows, {"probe1": [8.0, 9.0]})


class SummaryTests(unittest.TestCase):
    def test_collapses_duplicate_gse42613_arrays_by_cell_line(self):
        samples = {}
        for sample_id, cell_line, replicate, value in (
            ("GSM1045801", "1", "1", -0.2),
            ("GSM1045802", "1", "2", -0.4),
            ("GSM1045803", "2", "1", -0.3),
            ("GSM1045804", "3", "1", -0.1),
        ):
            table = {f"unused{i}": 0.0 for i in range(10962)}
            table["probe1"] = value
            samples[sample_id] = ({
                "title": f"cellline{cell_line}_rep{replicate}",
                "channel_count": "2",
                "source_name_ch1": f"miR-29b transfected cell line {cell_line}",
                "source_name_ch2": f"Negative control transfected cell line {cell_line}",
                "data_row_count": "10963",
            }, table)
        result = analysis.summarize_42613(samples, {"probe1": "COL5A1"})
        probe = result["probe_results"][0]
        self.assertEqual(probe["cell_line_mean_log2_ratios"], {
            "1": -0.30000000000000004, "2": -0.3, "3": -0.1,
        })
        self.assertEqual(result["technical_replicates_collapsed"]["1"],
                         ["GSM1045801", "GSM1045802"])

    def test_mean_and_sample_sd(self):
        self.assertEqual(analysis.mean([1, 2, 3]), 2)
        self.assertAlmostEqual(analysis.sample_sd([1, 2, 3]), 1)
        self.assertIsNone(analysis.sample_sd([1]))


if __name__ == "__main__":
    unittest.main()
