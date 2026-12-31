import gzip
import hashlib
import tempfile
import unittest
import zipfile
from pathlib import Path

from scripts.audit_gse153929_metadata import file_inventory, hto_inventory, soft_fields, workbook_sheets
from scripts.export_gse153929_hto import documented_mapping
from scripts.fetch_gse153929_metadata import verify


class MetadataAuditTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def test_soft_fields_preserve_repeated_accessions(self):
        path = self.root / "series.txt"
        path.write_text("!Series_sample_id = A\n!Series_sample_id = B\n")
        self.assertEqual(soft_fields(path)["Series_sample_id"], ["A", "B"])

    def test_inventory_excludes_archive_and_headers(self):
        path = self.root / "filelist.txt"
        path.write_text("#Archive/File\tName\tTime\tSize\tType\n"
                        "Archive\ta.tar\tt\t1\tTAR\n"
                        "File\tb.tsv\tt\t2\tTSV\n")
        self.assertEqual(file_inventory(path), ["b.tsv"])

    def test_workbook_reads_only_sheet_names(self):
        path = self.root / "source.xlsx"
        with zipfile.ZipFile(path, "w") as archive:
            archive.writestr("xl/workbook.xml",
                             '<workbook xmlns="urn:test"><sheets><sheet name="Fig 8d"/></sheets></workbook>')
        self.assertEqual(workbook_sheets(path), ["Fig 8d"])

    def test_hashtag_audit_does_not_parse_expression_values(self):
        features = self.root / "features.gz"
        barcodes = self.root / "barcodes.gz"
        matrix = self.root / "matrix.gz"
        with gzip.open(features, "wt") as stream:
            stream.write("gene\tGENE\tGene Expression\n")
            stream.write("tag\tHumanHashTag1\tAntibody Capture\n")
        with gzip.open(barcodes, "wt") as stream:
            stream.write("a\nb\n")
        with gzip.open(matrix, "wt") as stream:
            stream.write("%%MatrixMarket matrix coordinate integer general\n")
            stream.write("2 2 2\n1 ignored unparsed\n2 1 4\n")
        result = hto_inventory(features, barcodes, matrix)
        self.assertEqual(result["nonzero_tag_entries"], {"Human": 1, "Mouse": 0})

    def test_hashtag_audit_rejects_mismatched_dimensions(self):
        features = self.root / "features.gz"
        barcodes = self.root / "barcodes.gz"
        matrix = self.root / "matrix.gz"
        with gzip.open(features, "wt") as stream:
            stream.write("tag\tHumanHashTag1\tAntibody Capture\n")
        with gzip.open(barcodes, "wt") as stream:
            stream.write("a\n")
        with gzip.open(matrix, "wt") as stream:
            stream.write("%%MatrixMarket matrix coordinate integer general\n2 1 0\n")
        with self.assertRaises(ValueError):
            hto_inventory(features, barcodes, matrix)

    def test_mapping_uses_identifiers_when_reported_index_is_wrong(self):
        description = (
            "Patient 1: TotalSeq-B-0992 HumanHashTag2 "
            "Patient 2: TotalSeq-B-0993 HumanHashTag3 "
            "Patient 3: TotalSeq-B-0994 HumanHashTag4 "
            "Patient 3 (technical replicate): TotalSeq-B-0995 HumanHashTag5 "
            "lookup indices of 1, 2, 3, and 9"
        )
        features = [
            [f"TotalSeq-B-099{i}", f"HumanHashTag{i}--test", "Antibody Capture"]
            for i in range(2, 6)
        ]
        result = documented_mapping(description, features)
        self.assertEqual(result[-1]["row"], 4)
        self.assertEqual(result[-1]["reported_row"], 9)
        self.assertTrue(result[-1]["technical"])
        self.assertEqual(result[-1]["donor"], result[-2]["donor"])

    def test_download_checksum_rejects_changed_input(self):
        path = self.root / "input"
        path.write_bytes(b"test")
        verify(path, hashlib.sha256(b"test").hexdigest())
        with self.assertRaises(ValueError):
            verify(path, hashlib.sha256(b"other").hexdigest())
