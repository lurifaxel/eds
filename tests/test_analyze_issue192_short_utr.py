import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from analyze_issue192_short_utr import SHORT_ID, LONG_ID, refseq_utr_summary, short_model_summary, polyasite_scope


def tx(tid, exons, utr3, cds, translated=True):
    return {"transcript_id": tid, "transcript_version": 1, "biotype": "protein_coding",
            "is_canonical": tid == LONG_ID, "transcript_support_level": None, "tags": [],
            "exon_count": len(exons), "cdna_length": 100, "cds_length": cds, "utr3_length": utr3,
            "exons": [{"start": s, "end": e} for s, e in exons]}


class ShortModelTests(unittest.TestCase):
    def gene(self):
        return {"transcripts": [
            tx(LONG_ID, [(1, 10), (20, 30), (100, 120)], 50, 90),
            tx(SHORT_ID, [(1, 10), (20, 30), (50, 70)], 99, 30)]}

    def test_last_exon_inside_intron_of_long_model(self):
        s = short_model_summary(self.gene())
        self.assertFalse(s["last_exon_overlaps_long_exon"])
        self.assertEqual(s["preceding_exons_shared_with_long"], 2)
        self.assertEqual(s["three_prime_end_1based"], 70)
        self.assertEqual(s["long_exons_flanking_last_exon"], [{"start": 20, "end": 30}, {"start": 100, "end": 120}])
        self.assertEqual(s["cds_fraction_of_long"], 0.333)

    def test_unrecorded_support_fields_flagged(self):
        s = short_model_summary(self.gene())
        self.assertTrue(s["all_recorded_tsl_none"])
        self.assertTrue(s["all_recorded_tags_empty"])

    def test_overlapping_last_exon_detected(self):
        g = self.gene()
        g["transcripts"][1]["exons"][-1] = {"start": 105, "end": 110}
        self.assertTrue(short_model_summary(g)["last_exon_overlaps_long_exon"])

    def test_refseq_utr_summary(self):
        text = "LOCUS       NM_X 20 bp mRNA linear\nVERSION     NM_X.1\nFEATURES\n     CDS             4..12\n"
        r = refseq_utr_summary(text)
        self.assertEqual((r["utr3_length"], r["cds_end_1based"]), (8, 12))

    def test_refseq_join_cds_uses_last_end(self):
        text = "LOCUS       XM_X 30 bp mRNA linear\nVERSION     XM_X.1\n     CDS             join(4..8,10..20)\n"
        self.assertEqual(refseq_utr_summary(text)["utr3_length"], 10)

    def test_polyasite_scope(self):
        d = {"polyasite": {"skin_supported_sites": {"COL5A1": [
            {"representative_site_1based": 5, "transcript_positions": {LONG_ID: 1, "ENST00000371820": 1}},
            {"representative_site_1based": 9, "transcript_positions": {LONG_ID: 1, "ENST00000371820": 1}}]}}}
        self.assertEqual(polyasite_scope(d), {"retained_sites": 2, "min": 5, "max": 9, "all_map_to_long_transcripts": True})


if __name__ == "__main__":
    unittest.main()
