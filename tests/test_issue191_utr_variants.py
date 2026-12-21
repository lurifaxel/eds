import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import analyze_issue191_utr_variants as m  # noqa: E402

GB = """LOCUS       TEST
     CDS             4..9
ORIGIN
        1 atgaaatagt ggtgctacgg tgctaaaaat ggtgcttt
//
"""


class UtrVariantTests(unittest.TestCase):
    def test_genbank_parse_and_utr_split(self):
        seq, (start, end) = m.parse_genbank(GB)
        self.assertEqual((start, end), (4, 9))
        self.assertEqual(seq[end:end + 4], "TGGT")  # first UTR bases follow the CDS end
        self.assertEqual(len(seq), 38)

    def test_seed_site_classification(self):
        utr = "AAATGGTGCTAAAGGTGCTCCGGTGCTAAATGGTGCTTT"
        sites = m.find_seed_sites(utr)
        got = [(s["type"], s["utr_start"], s["utr_end"], s["target"]) for s in sites]
        self.assertEqual(got, [
            ("8mer", 4, 11, "TGGTGCTA"),
            ("6mer", 14, 19, "GGTGCT"),
            ("7mer-A1", 22, 28, "GGTGCTA"),
            ("7mer-m8", 31, 37, "TGGTGCT"),
        ])

    def test_hgvs_parsing(self):
        snv = m.parse_hgvs_genomic("HGVS=NC_000009.12:g.134842570C>T,NM_000093.5:c.*267C>T|SEQ=[C/T]")
        self.assertEqual((snv["kind"], snv["start"], snv["ref"]), ("snv", 134842570, "C"))
        dele = m.parse_hgvs_genomic("HGVS=NC_000009.12:g.134843389_134843396del,NC_000009.12:g.134843389ATCT[1]")
        self.assertEqual((dele["kind"], dele["start"], dele["end"]), ("del", 134843389, 134843396))
        rep = m.parse_hgvs_genomic("HGVS=NC_000009.12:g.134843731TGTT[3],NM_000093.5:c.*1428TGTT[3]")
        self.assertEqual((rep["kind"], rep["start"], rep["end"]), ("repeat", 134843731, 134843742))
        ins = m.parse_hgvs_genomic("HGVS=NC_000009.12:g.134844834_134844835insT")
        self.assertEqual((ins["kind"], ins["start"], ins["end"]), ("ins", 134844834, 134844835))
        self.assertIsNone(m.parse_hgvs_genomic("no hgvs"))

    def test_genomic_to_utr_frame_matches_named_variants(self):
        self.assertEqual(m.to_utr(134842386), 83)    # rs13946
        self.assertEqual(m.to_utr(134842570), 267)   # rs12722
        self.assertEqual(m.to_utr(134843036), 733)   # rs3196378

    def test_relation_to_site(self):
        site = {"utr_start": 1079, "utr_end": 1086}
        rel = lambda s, e, k="del": m.relation_to_site({"utr_start": s, "utr_end": e, "kind": k}, site)
        self.assertEqual(rel(83, 83, "snv"), "none")
        self.assertEqual(rel(1086, 1093), "inside")        # repeat starting on the last site base
        self.assertEqual(rel(1087, 1093), "adjacent")
        self.assertEqual(rel(1070, 1078), "adjacent")
        self.assertEqual(rel(1081, 1082, "ins"), "inside")
        self.assertEqual(rel(1086, 1087, "ins"), "adjacent")
        self.assertEqual(rel(1200, 1201, "ins"), "none")

    def test_frequency_parsing_ignores_tiny_denominators(self):
        freqs = m.allele_frequencies([
            {"study": "A", "freq": "T=0.35/1750"},
            {"study": "B", "freq": "C=0.9/10"},
            {"study": "C", "freq": "garbage"},
        ])
        self.assertEqual(len(freqs), 2)
        self.assertEqual(m.max_frequency(freqs), 0.35)
        self.assertIsNone(m.max_frequency([]))

    def test_repeat_allele_preserves_8mer(self):
        pre, post = "AATGGTGCT", "GTTTTAAGG"
        for copies in (1, 2, 3):
            sites = m.find_seed_sites(pre + "ATCT" * copies + post)
            self.assertEqual([s["type"] for s in sites], ["8mer"])


class GtexScriptTests(unittest.TestCase):
    def test_named_positions_agree_with_utr_frame(self):
        import extract_issue191_gtex_col5a1 as g
        for genomic, name in g.NAMED.items():
            expected = {"rs13946": 83, "rs12722": 267, "rs3196378": 733, "rs11103544": 894}[name]
            self.assertEqual(m.to_utr(genomic), expected)
        self.assertEqual(g.position("chr9_134842570_C_T_b38"), 134842570)


if __name__ == "__main__":
    unittest.main()
