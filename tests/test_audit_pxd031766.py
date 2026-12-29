import csv
import tempfile
import unittest
import zipfile
from pathlib import Path

from scripts.audit_pxd031766 import audit_design, audit_mascot, audit_tables


class MatrixAuditTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def test_sparse_headers_and_grouped_accessions(self):
        ns = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'
        strings = ['Normalized abundance', 'Spectral counts', 'original', 'far',
                   'Gene symbol', 'Col5a1', 'A;B']
        shared = f'<sst xmlns="{ns}">' + ''.join(
            f'<si><t>{s}</t></si>' for s in strings) + '</sst>'
        def cell(ref, value, shared=False):
            typ = ' t="s"' if shared else ''
            return f'<c r="{ref}"{typ}><v>{value}</v></c>'
        rows = [
            cell('N1', 0, True) + cell('P1', 1, True),
            cell('N2', 2, True) + cell('Q2', 3, True),
            cell('L3', 4, True) + cell('N3', 1) + cell('P3', 1) + cell('Q3', 1),
            cell('A4', 6, True) + cell('L4', 5, True) + cell('P4', 2) + cell('Q4', 0),
        ]
        xml = f'<worksheet xmlns="{ns}"><sheetData>' + ''.join(
            f'<row r="{i}">{r}</row>' for i, r in enumerate(rows, 1)
        ) + '</sheetData></worksheet>'
        path = self.root / 'tables.xlsx'
        with zipfile.ZipFile(path, 'w') as archive:
            archive.writestr('xl/sharedStrings.xml', shared)
            for n in (2, 3, 4):
                archive.writestr(f'xl/worksheets/sheet{n}.xml', xml)
        hit = audit_tables(path)['peritoneum']['Col5a1'][0]
        self.assertEqual(hit['accession'], 'A;B')
        self.assertEqual(hit['spectral_columns']['original']['positive'], 1)
        self.assertEqual(hit['spectral_columns']['far']['positive'], 0)

    def test_mascot_requires_unique_rank_and_unambiguous_design(self):
        design = self.root / 'design.tsv'
        design.write_text(
            'comment[data file]\tcharacteristics[sample material]\t'
            'characteristics[organism part]\tcharacteristics[individual]\n'
            'FIA1X01.raw\tbiotin-labelled matrix at the original labelling site\tperitoneum\tnot available\n'
            'FIA1X02.raw\tbiotin-labelled matrix transferred to the distant wound\tperitoneum\tnot available\n'
        )
        xml = self.root / 'result.xml'
        xml.write_text(
            '<root><protein accession="O88207">'
            '<peptide rank="1" isunique="1"><pep_seq>AAA</pep_seq>'
            '<pep_scan_title>FIA1X01 scan</pep_scan_title>'
            '<pep_var_mod>CAMthiopropanoyl (K)</pep_var_mod></peptide>'
            '<peptide rank="2" isunique="1"><pep_seq>BBB</pep_seq>'
            '<pep_scan_title>FIA1X02 scan</pep_scan_title></peptide>'
            '</protein></root>'
        )
        buckets = audit_mascot(xml, design)['O88207']['buckets']
        self.assertEqual(len(buckets), 1)
        self.assertEqual(buckets[0]['group'], 'original')
        self.assertEqual(buckets[0]['modification'], 'tagged')
        self.assertEqual(audit_design(design)['individuals_recorded'], 0)

    def test_ambiguous_and_missing_prefixes_remain_unmapped(self):
        design = self.root / 'design.tsv'
        design.write_text(
            'comment[data file]\tcharacteristics[sample material]\n'
            'FIA1X01a.raw\tbiotin-labelled matrix at the original labelling site\n'
            'FIA1X01b.raw\tbiotin-labelled matrix transferred to the distant wound\n'
        )
        xml = self.root / 'result.xml'
        xml.write_text(
            '<root><protein accession="O88207">'
            '<peptide rank="1" isunique="1"><pep_seq>A</pep_seq>'
            '<pep_scan_title>FIA1X01</pep_scan_title></peptide>'
            '<peptide rank="1" isunique="1"><pep_seq>B</pep_seq>'
            '<pep_scan_title>unknown</pep_scan_title></peptide>'
            '</protein></root>'
        )
        buckets = audit_mascot(xml, design)['O88207']['buckets']
        self.assertEqual(buckets[0]['group'], 'unmapped')
        self.assertEqual(buckets[0]['matches'], 2)


if __name__ == '__main__':
    unittest.main()
