import sys
import unittest
import zipfile
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from issue228_coverage import audit, rows


class CoverageTests(unittest.TestCase):
    def test_rejects_unpinned_input(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "input"
            path.write_bytes(b"invalid")
            with self.assertRaises(ValueError):
                audit(path)

    def test_sparse_cells_and_shared_strings(self):
        xml = (
            '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
            '<sheetData><row><c r="A1" t="s"><v>0</v></c>'
            '<c r="C1"><v>12</v></c></row></sheetData></worksheet>'
        )
        with TemporaryDirectory() as directory:
            path = Path(directory) / "test.zip"
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr("sheet.xml", xml)
            with zipfile.ZipFile(path) as archive:
                self.assertEqual(list(rows(archive, "sheet.xml", ["gene"])), [{"A": "gene", "C": "12"}])
