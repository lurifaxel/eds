import gzip
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from analyze_col5a1_mir29_sites import (
    genome_position_to_transcript,
    map_site,
    read_polyasite_atlas,
    scan_seed_sites,
    transcript_position_to_genome,
)


class SeedSiteTests(unittest.TestCase):
    def test_classifies_m8_8mer_a1_and_6mer_sites(self):
        cases = [
            ("AATGGTGCT", "8mer", 2),
            ("CTGGTGCT", "7mer-m8", 2),
            ("AGGTGCT", "7mer-A1", 1),
            ("GGTGCT", "6mer", 1),
        ]
        for sequence, expected_type, expected_start in cases:
            with self.subTest(sequence=sequence):
                sites = scan_seed_sites(sequence)
                self.assertEqual([site["site_type"] for site in sites], [expected_type])
                self.assertEqual(sites[0]["utr_start_1based"], expected_start)

    def test_suppresses_weaker_overlapping_seed_match(self):
        sites = scan_seed_sites("ATGGTGCT")
        self.assertEqual([site["site_type"] for site in sites], ["8mer"])


class CoordinateTests(unittest.TestCase):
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
        row = "130\tENSG00000130635.1\tCOL5A1\tTE\t1.5\t20\t0.8\n"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "atlas.tsv.gz"
            with gzip.open(path, "wt", encoding="utf-8") as output:
                output.write(header)
                output.write(row)
            sites = read_polyasite_atlas(path, genes)["COL5A1"]
        self.assertEqual(len(sites), 1)
        self.assertEqual(sites[0]["transcript_positions"]["ENST_TEST"]["utr3_position_1based"], 6)
        self.assertEqual(sites[0]["transcript_positions"]["ENST_TEST"]["relative_to_seed_sites"], ["upstream"])


if __name__ == "__main__":
    unittest.main()
