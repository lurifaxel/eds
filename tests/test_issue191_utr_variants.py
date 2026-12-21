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

    # UTR 1075-1100 of NM_000093.5; the rs16399 ATCT repeat is UTR 1086-1093 (two reference copies).
    RS16399_WINDOW = "CTTGTGGTGCTATCTATCTGTTTTAA"

    def _allele(self, copies):
        w = self.RS16399_WINDOW
        return w[:11] + "ATCT" * copies + w[19:]

    def test_rs16399_alleles_zero_copy_downgrades_8mer_to_7mer_m8(self):
        self.assertEqual(self.RS16399_WINDOW[11:19], "ATCTATCT")  # the reference repeat run
        got = {}
        for copies in (0, 1, 2, 3):
            sites = m.find_seed_sites(self._allele(copies))
            self.assertEqual(len(sites), 1, copies)
            got[copies] = (sites[0]["type"], sites[0]["utr_start"] + 1074, sites[0]["utr_end"] + 1074, sites[0]["target"])
        # one, two (reference) and three copies keep the 8mer at UTR 1079-1086
        for copies in (1, 2, 3):
            self.assertEqual(got[copies], ("8mer", 1079, 1086, "TGGTGCTA"), copies)
        # zero copies deletes UTR 1086-1093: the A1 position (1086) becomes G, the seed core and m8 survive
        self.assertEqual(got[0], ("7mer-m8", 1079, 1085, "TGGTGCT"))
        self.assertEqual(self._allele(0)[10:12], "TG")

    def test_repeat_allele_sites_checks_reference_and_reports_each_allele(self):
        utr = "AATGGTGCT" + "ATCT" * 2 + "GTTTTAAGG"
        for copies, expected in ((0, "7mer-m8"), (1, "8mer"), (2, "8mer"), (3, "8mer")):
            sites = m.repeat_allele_sites(utr, "ATCT", 10, 2, copies)
            self.assertEqual([s["type"] for s in sites], [expected], copies)
        with self.assertRaises(ValueError):
            m.repeat_allele_sites(utr, "ATCT", 10, 3, 1)  # reference does not carry three copies there

    def test_uid_accounting_logs_out_of_bounds_and_unparsed_records(self):
        gb = "LOCUS TEST\n     CDS             4..9\nORIGIN\n        1 atgaaatagt ggtgctacgg tgctaaaaat ggtgcttt\n//\n"
        base = m.UTR_GENOMIC_START

        def entry(snp_id, docsum):
            return {"snp_id": snp_id, "docsum": docsum, "global_mafs": []}

        summaries = {
            "1": entry(1, f"HGVS=NC_000009.12:g.{base + 2}T>G"),            # inside the 29-nt UTR
            "2": entry(1, f"HGVS=NC_000009.12:g.{base + 2}T>G"),            # duplicate uid of rs1
            "3": entry(2, f"HGVS=NC_000009.12:g.{base + 27}_{base + 31}dup"),  # straddles the UTR end
            "4": entry(3, "no hgvs"),
        }
        r = m.analyse(gb, summaries)
        self.assertEqual(r["utr3_length"], 29)
        self.assertEqual(r["uid_accounting"], {
            "uids_returned": 4, "distinct_records_parsed": 1, "duplicate_uids_collapsed": 1,
            "unparsed": 1, "outside_utr_bounds": 1})
        self.assertEqual(r["records_outside_utr_bounds"][0]["rs"], "rs2")
        acc = r["uid_accounting"]
        self.assertEqual(acc["uids_returned"], acc["distinct_records_parsed"] + acc["duplicate_uids_collapsed"]
                         + acc["unparsed"] + acc["outside_utr_bounds"])


class GtexScriptTests(unittest.TestCase):
    def test_named_positions_agree_with_utr_frame(self):
        import extract_issue191_gtex_col5a1 as g
        for genomic, name in g.NAMED.items():
            expected = {"rs13946": 83, "rs12722": 267, "rs3196378": 733, "rs11103544": 894}[name]
            self.assertEqual(m.to_utr(genomic), expected)
        self.assertEqual(g.position("chr9_134842570_C_T_b38"), 134842570)


if __name__ == "__main__":
    unittest.main()
