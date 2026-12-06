import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_oxygen_collagen import annotation_map, parse_value_table, summarize, table_rows


class OxygenAuditTests(unittest.TestCase):
    def test_reads_sample_metadata_and_processed_values(self):
        content = b"""^SAMPLE = GSM1
!Sample_title = hypoxia donor A
!Sample_characteristics_ch1 = oxygen: 1%
!Sample_table_begin
ID_REF\tVALUE
p1\t8.5
!Sample_table_end
"""
        metadata, rows = table_rows(content, "^SAMPLE =")
        self.assertEqual(metadata["record_accession"], "GSM1")
        self.assertEqual(metadata["Sample_title"], ["hypoxia donor A"])
        self.assertEqual(parse_value_table(rows, {"p1"}), {"p1": 8.5})

    def test_maps_only_prespecified_gene_symbols(self):
        content = b"""^PLATFORM = GPL13693
!Platform_table_begin
ID\tGENE_SYMBOL
p1\tCOL5A1
p2\tCOL5A2
p3\tOTHER
!Platform_table_end
"""
        self.assertEqual(annotation_map(content, "GPL13693", ("COL5A1", "COL5A2")),
                         {"COL5A1": ["p1"], "COL5A2": ["p2"]})

    def test_reports_probe_level_descriptive_contrast(self):
        samples = {
            "GSM5832755": ({"Sample_title": ["control"]}, [{"ID_REF": "p1", "VALUE": "4"}]),
            "GSM5832758": ({"Sample_title": ["hypoxia"]}, [{"ID_REF": "p1", "VALUE": "6"}]),
        }
        metadata, contrasts = summarize("GSE194296", samples, {"COL5A1": ["p1"]})
        self.assertEqual(len(metadata), 2)
        self.assertEqual(contrasts[0]["difference"], 2)
        self.assertEqual(contrasts[0]["biological_units_per_condition"], "unverified; 3 GEO samples")

    def test_collapses_gse60580_technical_repeats(self):
        samples = {}
        for sample, title, value in [
            ("GSM1482841", "2%_noFGF2 (S1_H001)", 12),
            ("GSM1482842", "2%_noFGF2 (S1_H002)", 14),
            ("GSM1482843", "2%_noFGF2 (S1_H003)", 16),
            ("GSM1482847", "19%_noFGF2 (S3_H007)", 8),
            ("GSM1482848", "19%_noFGF2 (S3_H008)", 10),
            ("GSM1482849", "19%_noFGF2 (S3_H009)", 12),
        ]:
            samples[sample] = ({"Sample_title": [title]}, [{"ID_REF": "p1", "VALUE": str(value)}])
        _, contrasts = summarize("GSE60580", samples, {"COL5A1": ["p1"]})
        result = contrasts[0]
        self.assertEqual(result["exposed_values"], [14])
        self.assertEqual(result["reference_values"], [10])
        self.assertEqual(result["difference"], 4)
        self.assertEqual(result["biological_units_per_condition"], 1)
        self.assertEqual(len(result["exposed_technical_array_values"]), 3)


if __name__ == "__main__":
    unittest.main()
