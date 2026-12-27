import csv
import tempfile
import unittest
from pathlib import Path

from scripts.audit_pxd071403 import audit, read_groups


class ChainAuditTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.groups = self.root / "groups.tsv"
        self.reference = self.root / "reference.fasta"
        self.fields = [
            "Gene names", "Protein IDs", "Majority protein IDs", "Number of proteins",
            "Reverse", "Potential contaminant", "Only identified by site",
            "Peptide sequences", "Unique peptides", "Razor + unique peptides", "Q-value", "Score",
        ]
        self.rows = [
            dict(zip(self.fields, ["COL5A1", "P20908", "P20908", "1", "", "", "", "AILK", "1", "1", "0", "4"])),
            dict(zip(self.fields, ["COL5A2", "P05997", "P05997", "1", "", "", "", "GGPR", "1", "1", "0", "3"])),
        ]
        self.write_groups()
        self.reference.write_text(
            ">sp|P20908|A GN=COL5A1\nALLK\n"
            ">sp|P05997|B GN=COL5A2\nGGPR\n"
            ">sp|OTHER|C GN=OTHER\nAILK\n"
        )

    def write_groups(self):
        with self.groups.open("w", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=self.fields, delimiter="\t")
            writer.writeheader()
            writer.writerows(self.rows)

    def test_isoleucine_leucine_and_other_gene(self):
        result = audit(read_groups(self.groups), self.reference)
        mapping = result["COL5A1"]["mapping"][0]
        self.assertEqual(mapping["accession_count"], 2)
        self.assertEqual(mapping["other_gene_count"], 1)
        self.assertTrue(mapping["assigned_accession_found"])
        self.assertEqual(result["COL5A2"]["mapping"][0]["other_gene_count"], 0)

    def test_excluded_and_ambiguous_groups_fail(self):
        for field, value in [("Reverse", "+"), ("Protein IDs", "P20908;OTHER")]:
            with self.subTest(field=field):
                old = self.rows[0][field]
                self.rows[0][field] = value
                self.write_groups()
                with self.assertRaises(ValueError):
                    read_groups(self.groups)
                self.rows[0][field] = old

    def test_missing_target_fails(self):
        self.rows.pop()
        self.write_groups()
        with self.assertRaises(ValueError):
            read_groups(self.groups)
