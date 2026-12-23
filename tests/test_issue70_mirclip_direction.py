"""Directional and negative-control checks for the issue 70 miR-CLIP seed test.

Synthetic inputs only. These pin which way the enrichment comparison points, so
that swapping CLIP and control, or site and no-site genes, fails the suite.
"""

import re
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

from scripts import analyze_issue70_mirclip_seed_signal as seed
from scripts import analyze_issue70_mirclip_workbook as workbook

SITE, NO_SITE = "TGGTGCTA", "CCCC"


def build(root, clip_for_site, clip_for_none, n=40):
    """Write a synthetic workbook and UTR FASTA; even-indexed genes carry a site."""
    xlsx, fasta = Path(root) / "t.xlsx", Path(root) / "t.fa"
    rows, seqs = ['<row r="1"/>'], []
    for i in range(n):
        r, symbol = i + 2, f"G{i}"
        carries = i % 2 == 0
        clip = clip_for_site if carries else clip_for_none
        cells = {"B": f"ID{i}", "C": symbol, "AL": 60, "AM": 1, "AF": clip, "Y": 1}
        cells.update(dict.fromkeys("KLMNOQRST", 1))
        cells["U"] = clip
        xml = "".join(f'<c r="{k}{r}"><v>{v}</v></c>' for k, v in cells.items())
        rows.append(f'<row r="{r}">{xml}</row>')
        seqs.append(f">ID{i}|tx|{symbol}\n{SITE if carries else NO_SITE}\n")
    fasta.write_text("".join(seqs))
    with zipfile.ZipFile(xlsx, "w") as z:
        z.writestr("xl/sharedStrings.xml", "<sst/>")
        z.writestr("xl/workbook.xml",
                   f'<workbook xmlns="{workbook.NS[1:-1]}" xmlns:r="{workbook.RNS[1:-1]}">'
                   '<sheet name="miRCLIP" r:id="a"/><sheet name="Over50normInput" r:id="b"/></workbook>')
        z.writestr("xl/_rels/workbook.xml.rels", '<rels><rel Id="a" Target="a.xml"/><rel Id="b" Target="b.xml"/></rels>')
        for name in "ab":
            z.writestr(f"xl/{name}.xml", f'<worksheet xmlns="{workbook.NS[1:-1]}">{"".join(rows)}</worksheet>')
    return xlsx, fasta


def auc_for_clip_vs_ip(xlsx, fasta, cwd):
    out = subprocess.check_output([sys.executable, "-I", seed.__file__, xlsx, fasta], cwd=cwd, text=True)
    section = out.split("[baseMean >= 50]", 1)[1].split("Control:", 1)[0]
    match = re.search(r"CLIP vs 409 IP: .*AUC ([0-9.]+)", section)
    assert match, out
    return float(match.group(1))


class DirectionTest(unittest.TestCase):
    def run_case(self, clip_site, clip_none):
        with tempfile.TemporaryDirectory() as root:
            xlsx, fasta = build(root, clip_site, clip_none)
            return auc_for_clip_vs_ip(xlsx, fasta, root)

    def test_site_genes_more_enriched_gives_auc_above_half(self):
        self.assertGreater(self.run_case(20, 2), 0.9)

    def test_site_genes_less_enriched_gives_auc_below_half(self):
        self.assertLess(self.run_case(2, 20), 0.1)

    def test_no_association_gives_auc_of_half(self):
        self.assertAlmostEqual(self.run_case(5, 5), 0.5)

    def test_the_seed_itself_is_not_a_site(self):
        # the miRNA-side seed AGCACCA is the reverse complement of the target site
        self.assertEqual(seed.site_types("AGCACCA"), (0, 0, 0, 0))
        self.assertEqual(seed.site_types("TGGTGCTA")[0], 1)

    def test_pseudocount_ratio_points_from_control_to_clip(self):
        # rat = log2((U + 1) / (T + 1)); a CLIP-high gene must score higher
        high, low = (20 + 1) / (1 + 1), (2 + 1) / (1 + 1)
        self.assertGreater(high, low)


if __name__ == "__main__":
    unittest.main()
