"""Offline checks with synthetic inputs only."""

import contextlib
import importlib.util
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from scripts import analyze_gnomad_plof_burden as burden

VEP_HEADER = (
    '##INFO=<ID=vep,Number=.,Type=String,Description="Consequence annotations from '
    'Ensembl VEP. Format: Allele|Consequence|SYMBOL|Feature|MANE_SELECT|LoF|LoF_filter|'
    'LoF_flags">\n'
)


def csq(consequence, symbol="COL5A1", mane="NM_000093.5", lof="HC", flags=""):
    return f"A|{consequence}|{symbol}|ENST00000371817|{mane}|{lof}||{flags}"


def vcf_line(pos, ref, alt, consequence, ac, an, filt="PASS", **kwargs):
    info = f"AC={ac};AN={an};nhomalt=0;AC_nfe={ac};AN_nfe={an};vep={csq(consequence, **kwargs)}"
    return f"chr9\t{pos}\t.\t{ref}\t{alt}\t.\t{filt}\t{info}\n"


class PlofBurdenTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def write(self, lines):
        path = self.root / "slice.vcf"
        with open(path, "w") as handle:
            handle.write(VEP_HEADER)
            handle.write("#CHROM\tPOS\tID\tREF\tALT\tQUAL\tFILTER\tINFO\n")
            for line in lines:
                handle.write(line)
        return str(path)

    def test_vep_header_parsing(self):
        names = burden.vep_field_names([VEP_HEADER])
        self.assertEqual(names[1], "Consequence")
        self.assertEqual(names[4], "MANE_SELECT")

    def test_selects_only_the_named_transcript_and_symbol(self):
        path = self.write(
            [
                vcf_line(100, "C", "T", "stop_gained", 1, 1000),
                vcf_line(200, "C", "T", "stop_gained", 5, 1000, symbol="OTHER"),
                vcf_line(300, "C", "T", "stop_gained", 7, 1000, mane="NM_999999.1"),
            ]
        )
        records, tally = burden.collect(path, "COL5A1", "NM_000093.5")
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0].ac, 1)
        # The third line carries the same Ensembl feature but a different MANE Select
        # accession, so asking for NM_000093.5 must not pick it up.
        self.assertEqual(tally["records_on_transcript"], 1)

    def test_filters_and_loftee_are_enforced(self):
        path = self.write(
            [
                vcf_line(100, "C", "T", "stop_gained", 1, 1000, filt="AC0"),
                vcf_line(200, "C", "T", "stop_gained", 2, 1000, lof="LC"),
                vcf_line(300, "C", "T", "missense_variant", 9, 1000),
                vcf_line(400, "C", "T", "splice_donor_variant", 3, 1000),
            ]
        )
        records, tally = burden.collect(path, "COL5A1", "NM_000093.5")
        self.assertEqual([r.ac for r in records], [3])
        self.assertEqual(tally["records_filtered_out"], 1)
        self.assertEqual(tally["records_loftee_rejected"], 1)
        self.assertEqual(tally["records_plof_consequence"], 3)

    def test_compound_consequence_terms_are_recognised(self):
        path = self.write(
            [vcf_line(100, "C", "T", "frameshift_variant&splice_region_variant", 4, 1000)]
        )
        records, _ = burden.collect(path, "COL5A1", "NM_000093.5")
        self.assertEqual(len(records), 1)

    @unittest.skipUnless(importlib.util.find_spec("scipy"), "SciPy required for exact intervals")
    def test_class_split_separates_snvs_from_indels(self):
        path = self.write(
            [
                vcf_line(100, "C", "T", "stop_gained", 1, 2000),
                vcf_line(200, "G", "GC", "frameshift_variant", 9, 2000),
            ]
        )
        records, tally = burden.collect(path, "COL5A1", "NM_000093.5")
        summary = burden.summarise(records, tally)
        self.assertEqual(summary["summed_allele_count"], 10)
        self.assertEqual(summary["by_variant_class"]["snv"]["summed_allele_count"], 1)
        self.assertEqual(summary["by_variant_class"]["indel"]["summed_allele_count"], 9)
        self.assertEqual(summary["by_variant_class"]["snv"]["singletons"], 1)
        # Carrier frequency counts two chromosomes per carrier.
        self.assertAlmostEqual(
            summary["by_variant_class"]["snv"]["carrier_frequency_per_100k"],
            1e5 * 2 * 1 / 2000,
        )
        self.assertEqual(summary["recurrent_alleles"][0]["ac"], 9)

    def test_missing_scipy_refuses_to_write_intervals(self):
        path = self.write([vcf_line(100, "C", "T", "stop_gained", 1, 1000)])
        out = self.root / "out.json"
        errors = io.StringIO()
        with mock.patch.dict(sys.modules, {"scipy.stats": None}), contextlib.redirect_stderr(errors):
            with self.assertRaisesRegex(RuntimeError, "SciPy is required"):
                burden.poisson_ci(16)
            code = burden.main(["--vcf", path, "--symbol", "COL5A1",
                                "--transcript", "NM_000093.5", "--json-out", str(out)])
        self.assertEqual(code, 2)
        self.assertIn("SciPy is required", errors.getvalue())
        self.assertFalse(out.exists())

    @unittest.skipUnless(importlib.util.find_spec("scipy"), "SciPy required for exact intervals")
    def test_poisson_interval_brackets_the_count(self):
        low, high = burden.poisson_ci(16)
        self.assertLess(low, 16)
        self.assertGreater(high, 16)
        self.assertAlmostEqual(burden.poisson_ci(0)[0], 0.0)

    @unittest.skipUnless(importlib.util.find_spec("scipy"), "SciPy required for exact intervals")
    def test_cli_writes_json(self):
        path = self.write([vcf_line(100, "C", "T", "stop_gained", 1, 1000)])
        out = self.root / "out.json"
        burden.main(
            [
                "--vcf",
                path,
                "--symbol",
                "COL5A1",
                "--transcript",
                "NM_000093.5",
                "--json-out",
                str(out),
            ]
        )
        payload = json.loads(out.read_text())
        self.assertEqual(payload["gene"], "COL5A1")
        self.assertEqual(payload["summed_allele_count"], 1)


if __name__ == "__main__":
    unittest.main()
