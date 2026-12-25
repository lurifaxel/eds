"""Offline checks with synthetic inputs only."""

import json
import tempfile
import unittest
from pathlib import Path

from scripts import analyze_col5a1_utr_site_constraint as sites
from scripts import fetch_ucsc_conservation_window as wigfix
from scripts import query_panukb_region as panukb


class SiteFindingTest(unittest.TestCase):
    def test_site_classes(self):
        found = sites.find_sites("AAATGGTGCTAAAA")
        self.assertEqual(found[0]["class"], "8mer")
        self.assertEqual(found[0]["sequence"], "TGGTGCTA")
        self.assertEqual(sites.find_sites("AAATGGTGCTCCC")[0]["class"], "7mer-m8")
        self.assertEqual(sites.find_sites("AAAGGGTGCTACC")[0]["class"], "7mer-A1")
        self.assertEqual(sites.find_sites("AAAGGGTGCTCCC")[0]["class"], "6mer")

    def test_overlapping_cores_are_all_reported(self):
        # Two cores six bases apart must both be found, not merged.
        found = sites.find_sites("GGTGCTGGTGCT")
        self.assertEqual(len(found), 2)

    def test_site_coordinates_are_one_based_and_inclusive(self):
        found = sites.find_sites("AGGTGCT")
        self.assertEqual(found[0]["utr_start_1based"], 2)
        self.assertEqual(found[0]["utr_end_1based"], 7)


class CoordinateMappingTest(unittest.TestCase):
    def record(self, strand):
        return {
            "exons": [{"start": 101, "end": 105}, {"start": 201, "end": 205}],
            "cdna_length": 10,
            "cds_start_0based": 2,
            "cds_length": 4,
            "utr3_length": 4,
            "gene_strand": strand,
            "chromosome": "9",
        }

    def test_forward_strand_positions(self):
        positions = sites.utr3_genomic_positions(self.record(1))
        self.assertEqual(positions, [202, 203, 204, 205])

    def test_reverse_strand_positions(self):
        positions = sites.utr3_genomic_positions(self.record(-1))
        self.assertEqual(positions, [104, 103, 102, 101])

    def test_length_mismatch_is_refused(self):
        bad = self.record(1)
        bad["cdna_length"] = 11
        with self.assertRaises(ValueError):
            sites.utr3_genomic_positions(bad)


class VariantReadingTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def test_only_pass_snvs_with_counts_are_kept(self):
        path = self.root / "v.vcf"
        path.write_text(
            "##header\n"
            "chr9\t100\t.\tC\tT\t.\tPASS\tAC=2;AN=1000\n"
            "chr9\t101\t.\tC\tT\t.\tAC0\tAC=2;AN=1000\n"
            "chr9\t102\t.\tC\tCT\t.\tPASS\tAC=2;AN=1000\n"
            "chr9\t103\t.\tC\tT\t.\tPASS\tAC=0;AN=1000\n"
            "chr9\t999\t.\tC\tT\t.\tPASS\tAC=2;AN=1000\n"
        )
        found = sites.read_pass_snvs(str(path), {100, 101, 102, 103})
        self.assertEqual(list(found), [100])
        self.assertAlmostEqual(found[100], 0.002)

    def test_multiple_alternate_alleles_at_one_position_are_summed(self):
        path = self.root / "v.vcf"
        path.write_text(
            "chr9\t100\t.\tC\tT\t.\tPASS\tAC=1;AN=1000\n"
            "chr9\t100\t.\tC\tG\t.\tPASS\tAC=3;AN=1000\n"
        )
        found = sites.read_pass_snvs(str(path), {100})
        self.assertAlmostEqual(found[100], 0.004)


class NullModelTest(unittest.TestCase):
    def test_matched_window_null_counts_and_excludes(self):
        # Windows of length four with four G or C bases: starts 0..4 inclusive.
        utr = "GGGGCCCCAAAATTTT"
        variants = {1: 0.1, 6: 0.1}
        unexcluded = sites.window_null(utr, variants, length=4, gc=4, exclude=set())
        self.assertEqual(unexcluded["windows"], 5)
        # Variant at index 1 falls in windows 0 and 1; index 6 in windows 3, 4 and 5,
        # of which 3 and 4 are GC-matched. Counts: 1, 1, 0, 1, 1.
        self.assertAlmostEqual(unexcluded["mean_variants"], 0.8)
        self.assertAlmostEqual(unexcluded["windows_with_zero_variants_fraction"], 0.2)

        excluded = sites.window_null(utr, variants, length=4, gc=4, exclude={0, 1, 2, 3})
        # Excluding positions 0-3 removes every window that overlaps them: starts 0-3.
        self.assertEqual(excluded["windows"], 1)
        self.assertAlmostEqual(excluded["mean_variants"], 1.0)

    def test_cpg_free_null_drops_windows_containing_cpg(self):
        utr = "GCGCGCGCGGCCGGCC"
        variants: dict[int, float] = {}
        allw = sites.window_null(utr, variants, length=4, gc=4, exclude=set())
        cpg_free = sites.window_null(
            utr, variants, length=4, gc=4, exclude=set(), cpg_free=True
        )
        self.assertGreater(allw["windows"], cpg_free["windows"])
        self.assertGreater(cpg_free["windows"], 0)

    def test_context_expectation_is_a_per_base_probability(self):
        utr = "ACGTACGTACGT"
        contexts = sites.context_expectation(utr, {4: 0.1})
        self.assertTrue(all(0.0 <= v <= 1.0 for v in contexts.values()))
        self.assertGreater(contexts["TAC"], 0.0)


class WigFixTest(unittest.TestCase):
    def test_fixed_step_parsing_and_early_exit(self):
        import gzip
        import io
        from unittest.mock import patch

        payload = io.BytesIO()
        with gzip.GzipFile(fileobj=payload, mode="wb") as handle:
            handle.write(b"fixedStep chrom=chr9 start=100 step=1\n")
            for value in (1.0, 2.0, 3.0, 4.0):
                handle.write(f"{value}\n".encode())
        payload.seek(0)

        class Response(io.BytesIO):
            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

        with patch.object(
            wigfix.urllib.request, "urlopen", return_value=Response(payload.getvalue())
        ):
            values = wigfix.extract("http://example/x.gz", "chr9", 101, 102)
        self.assertEqual(values, {101: 2.0, 102: 3.0})


class PanUkbTest(unittest.TestCase):
    def test_s3_paths_become_https(self):
        self.assertTrue(
            panukb.s3_to_https("s3://pan-ukb-us-east-1/sumstats_flat_files/x.tsv.bgz")
            .startswith("https://pan-ukb-us-east-1.s3.amazonaws.com/")
        )

    def test_neglog10_conversion(self):
        self.assertAlmostEqual(panukb.neglog10_to_p("2"), 0.01)
        self.assertIsNone(panukb.neglog10_to_p("NA"))
        self.assertIsNone(panukb.neglog10_to_p(""))


if __name__ == "__main__":
    unittest.main()
