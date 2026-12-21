"""Offline checks with synthetic inputs only."""

import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

from scripts import analyze_issue70_mirclip_seed_signal as seed
from scripts import analyze_issue70_mirclip_workbook as workbook
from scripts import fetch_issue70_utr3 as fetch


class MirclipTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def test_sites_and_ties(self):
        self.assertEqual(seed.site_types("TGGTGCTA"), (1, 0, 0, 0))
        self.assertEqual(seed.site_types("TGGTGCTNGGTGCTANGGTGCT"), (0, 1, 1, 1))
        self.assertEqual(seed.mwu([2], [1, 2])[0], 0.75)
        self.assertEqual(seed.mwu([1], [1]), (0.5, 0, 1))
        self.assertAlmostEqual(seed.spearman([1, 1, 3], [2, 1, 3]), 3**0.5 / 2)

    def test_count_interval(self):
        lo, hi = workbook.poisson_ratio_ci(0, 1)
        self.assertEqual(lo, 0)
        self.assertAlmostEqual(hi, 39)

    @patch.object(fetch.time, "sleep")
    @patch.object(fetch, "post")
    def test_public_ids_only(self, post, sleep):
        source, output = self.root / "ids", self.root / "out.fa"
        source.write_text("invalid")
        with self.assertRaises(ValueError):
            fetch.main(source, output)
        post.assert_not_called()
        gene = "ENSG00000000000"
        source.write_text(gene)
        post.side_effect = [
            {gene: {"canonical_transcript": "TX.2", "biotype": "protein_coding"}},
            [{"id": "TX.2", "seq": "aaaATGCCCTAGtgct"}],
        ]
        fetch.main(source, output)
        self.assertEqual(output.read_text(), f">{gene}|TX||protein_coding\nTGCT\n")

    def test_isolated_commands(self):
        path, fasta = self.root / "test.xlsx", self.root / "test.fa"
        rows = ['<row r="1"/>']
        sequences = []
        for i, symbol in enumerate(workbook.GENES, 2):
            cells = {"B": i, "C": symbol, "AL": 60, "AM": i, "AF": i, "Y": 1}
            cells.update(dict.fromkeys("KLMNOQRSTU", 1))
            cells["U"] = i
            xml = "".join(f'<c r="{k}{i}"><v>{v}</v></c>' for k, v in cells.items())
            rows.append(f'<row r="{i}">{xml}</row>')
            seq = "TGGTGCTA" if i % 2 else "CCCC"
            sequences.append(f">{i}|tx|{symbol}\n{seq}\n")
        fasta.write_text("".join(sequences))
        with zipfile.ZipFile(path, "w") as archive:
            archive.writestr("xl/sharedStrings.xml", "<sst/>")
            archive.writestr("xl/workbook.xml",
                             f'<workbook xmlns="{workbook.NS[1:-1]}" xmlns:r="{workbook.RNS[1:-1]}">'
                             '<sheet name="miRCLIP" r:id="a"/>'
                             '<sheet name="Over50normInput" r:id="b"/></workbook>')
            archive.writestr("xl/_rels/workbook.xml.rels",
                             '<rels><rel Id="a" Target="a.xml"/><rel Id="b" Target="b.xml"/></rels>')
            for name in "ab":
                archive.writestr(f"xl/{name}.xml",
                                 f'<worksheet xmlns="{workbook.NS[1:-1]}">{"".join(rows)}</worksheet>')
        for module, args, expected in [(workbook, [], "95% Poisson CI"), (seed, [fasta], "AUC 0.500")]:
            result = subprocess.check_output(
                [sys.executable, "-I", module.__file__, path, *args], cwd=self.root, text=True
            )
            self.assertIn(expected, result)
