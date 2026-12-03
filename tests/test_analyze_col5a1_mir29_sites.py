import gzip
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from analyze_col5a1_mir29_sites import (
    genome_position_to_transcript,
    map_site,
    parse_genbank_transcript,
    read_polyasite_atlas,
    scan_seed_sites,
    transcript_position_to_genome,
)


class SeedSiteTests(unittest.TestCase):
    def test_classifies_m8_8mer_a1_and_6mer_sites(self):
        cases = [
            ("TGGTGCTA", "8mer", 1),
            ("CTGGTGCT", "7mer-m8", 2),
            ("GGTGCTA", "7mer-A1", 1),
            ("GGTGCT", "6mer", 1),
        ]
        for sequence, expected_type, expected_start in cases:
            with self.subTest(sequence=sequence):
                sites = scan_seed_sites(sequence)
                self.assertEqual([site["site_type"] for site in sites], [expected_type])
                self.assertEqual(sites[0]["utr_start_1based"], expected_start)

    def test_suppresses_weaker_overlapping_seed_match(self):
        sites = scan_seed_sites("TGGTGCTA")
        self.assertEqual([site["site_type"] for site in sites], ["8mer"])


class CoordinateTests(unittest.TestCase):
    def test_parses_refseq_cds_and_sequence_from_genbank(self):
        text = (
            "LOCUS       NM_TEST 12 bp mRNA linear PRI 01-JAN-2026\n"
            "FEATURES             Location/Qualifiers\n"
            "     CDS             3..8\n"
            "ORIGIN\n"
            "        1 acgtacgtac gt\n"
            "//\n"
        )
        record = parse_genbank_transcript(text)
        self.assertEqual(record["transcript_length"], 12)
        self.assertEqual(record["cds_start_1based"], 3)
        self.assertEqual(record["cds_end_1based"], 8)
        self.assertEqual(record["sequence"], "ACGTACGTACGT")

    def test_maps_plus_and_minus_strand_exons_round_trip(self):
        plus = [{"start": 100, "end": 103}, {"start": 200, "end": 204}]
        minus = [{"start": 300, "end": 303}, {"start": 400, "end": 404}]
        self.assertEqual(transcript_position_to_genome(5, plus, 1), 200)
        self.assertEqual(transcript_position_to_genome(5, minus, -1), 400)
        self.assertEqual(genome_position_to_transcript(202, plus, 1), 7)
        self.assertEqual(genome_position_to_transcript(401, minus, -1), 4)
        self.assertIsNone(genome_position_to_transcript(150, plus, 1))

    def test_seed_site_mapping_includes_five_prime_utr(self):
        exons = [{"start": 100, "end": 149}]
        mapped = map_site({"utr_start_1based": 10, "utr_end_1based": 16}, 5, 20, exons, 1)
        self.assertEqual(mapped["cdna_start_1based"], 35)
        self.assertEqual(mapped["genomic_segments_1based"], [[134, 140]])


class PolyASiteTests(unittest.TestCase):
    def test_retains_skin_supported_polyadenylation_sites_in_utr(self):
        genes = {
            "COL5A1": {
                "gene_id": "ENSG00000130635",
                "strand": 1,
                "transcripts": [{
                    "transcript_id": "ENST_TEST",
                    "has_translation": True,
                    "cds_start_0based": 5,
                    "cds_length": 20,
                    "utr3_length": 20,
                    "exons": [{"start": 100, "end": 149}],
                    "sites": [{"utr_start_1based": 10, "utr_end_1based": 16}],
                }],
            }
        }
        header = "rep\tgene_id\tgene_name\tannotation\tskin\tperc_tissues\tstringency_level\n"
        rows = [
            "130\tENSG00000130635.1\tCOL5A1\tTE\t1.5\t20\t0.8\n",
            "134\tENSG00000130635.1\tCOL5A1\tTE\t1.5\t20\t0.8\n",
            "140\tENSG00000130635.1\tCOL5A1\tTE\t1.5\t20\t0.8\n",
        ]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "atlas.tsv.gz"
            with gzip.open(path, "wt", encoding="utf-8") as output:
                output.write(header)
                output.writelines(rows)
            sites = read_polyasite_atlas(path, genes)["COL5A1"]
        self.assertEqual(len(sites), 3)
        positions = [site["transcript_positions"]["ENST_TEST"] for site in sites]
        self.assertEqual([x["utr3_position_1based"] for x in positions], [6, 10, 16])
        self.assertEqual([x["site_relations"] for x in positions], [
            ["before"], ["within"], ["at_or_after_end"]
        ])


if __name__ == "__main__":
    unittest.main()
