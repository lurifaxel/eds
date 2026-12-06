import csv
import gzip
import io
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_gse266914_metadata import audit, parse_count_header, parse_soft


class Gse266914MetadataTests(unittest.TestCase):
    def test_parses_geo_sample_metadata(self):
        records = parse_soft(b"""^SAMPLE = GSM1
!Sample_title = WT1
!Sample_characteristics_ch1 = genotype: Control (wildtype)
!Sample_treatment_protocol_ch1 = 24 hours in 3D collagen
""")
        self.assertEqual(records[0]["accession"], "GSM1")
        self.assertEqual(records[0]["fields"]["Sample_title"], ["WT1"])

    def test_count_table_header_and_targets_are_directly_annotated(self):
        data = io.StringIO()
        writer = csv.writer(data, delimiter="\t", lineterminator="\n")
        writer.writerow(["gene_id", "entrezgene_id", "external_gene_name", "description", "Sample_a"])
        writer.writerow(["ens1", "1", "Itgb1", "integrin", "4"])
        compressed = gzip.compress(data.getvalue().encode())
        header, rows, genes = parse_count_header(compressed)
        self.assertEqual(header[-1], "Sample_a")
        self.assertEqual(rows, 1)
        self.assertIn("Itgb1", genes)

    def test_unmatched_count_columns_stop_contrast_readiness(self):
        series = [{"accession": "GSE266914", "fields": {"Series_overall_design": ["40 hours"]}}]
        samples = []
        for sample, title, genotype in [
            ("GSM8256429", "WT1", "Control (wildtype)"), ("GSM8256430", "WT2", "Control (wildtype)"),
            ("GSM8256431", "KO1", "MMP14-/- (KO)"), ("GSM8256432", "KO2", "MMP14-/- (KO)"),
        ]:
            samples.append({"accession": sample, "fields": {
                "Sample_title": [title], "Sample_characteristics_ch1": [f"genotype: {genotype}"],
                "Sample_treatment_protocol_ch1": ["24 hours in 3D collagen"],
                "Sample_source_name_ch1": ["Primary Dermal Fibroblasts"], "Sample_platform_id": ["GPL1"]}})
        table = io.StringIO()
        writer = csv.writer(table, delimiter="\t", lineterminator="\n")
        writer.writerow(["gene_id", "entrezgene_id", "external_gene_name", "description", "Sample_3856-XJ-1"])
        writer.writerow(["ens1", "1", "Itgb1", "integrin", "4"])
        result = audit(series, samples, gzip.compress(table.getvalue().encode()))
        self.assertFalse(result["count_column_mapping_verified"])
        self.assertTrue(result["decision"].startswith("STOP"))
        self.assertEqual(len(result["samples"]), 4)


if __name__ == "__main__":
    unittest.main()
