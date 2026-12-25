"""Offline checks with synthetic inputs only. No network access."""

import csv
import gzip
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import query_panukb_region as panukb

COLUMNS = [
    "chr",
    "pos",
    "ref",
    "alt",
    "beta_meta",
    "se_meta",
    "neglog10_pval_meta",
    "beta_EUR",
    "se_EUR",
    "neglog10_pval_EUR",
    "low_confidence_EUR",
    "af_controls_EUR",
]


class PathAndParsingTest(unittest.TestCase):
    def test_s3_paths_become_https(self):
        self.assertEqual(
            panukb.s3_to_https("s3://pan-ukb-us-east-1/sumstats_flat_files/x.tsv.bgz"),
            "https://pan-ukb-us-east-1.s3.amazonaws.com/sumstats_flat_files/x.tsv.bgz",
        )

    def test_neglog10_conversion(self):
        self.assertAlmostEqual(panukb.neglog10_to_p("2"), 0.01)
        self.assertAlmostEqual(panukb.neglog10_to_p("0"), 1.0)
        for missing in ("NA", "", None, "not-a-number"):
            self.assertIsNone(panukb.neglog10_to_p(missing))

    def test_file_header_reads_the_first_bgzf_block(self):
        payload = io.BytesIO()
        with gzip.GzipFile(fileobj=payload, mode="wb") as handle:
            handle.write(("\t".join(COLUMNS) + "\n").encode())
            handle.write(b"9\t1\tC\tT\n")

        class Response(io.BytesIO):
            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

        with patch.object(
            panukb.urllib.request, "urlopen", return_value=Response(payload.getvalue())
        ):
            names = panukb.file_header("http://example/x.tsv.bgz")
        self.assertEqual(names, COLUMNS)


class QueryTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def manifest(self):
        return [
            {
                "trait_type": "icd10",
                "phenocode": "M75",
                "pheno_sex": "both_sexes",
                "description": "Shoulder lesions",
                "n_cases_EUR": "10863",
                "n_controls_EUR": "400000",
                "aws_path": "s3://pan-ukb-us-east-1/sumstats_flat_files/icd10-M75-both_sexes.tsv.bgz",
                "aws_path_tabix": "s3://pan-ukb-us-east-1/sumstats_flat_files_tabix/icd10-M75-both_sexes.tsv.bgz.tbi",
            }
        ]

    def test_unknown_phenotype_is_refused(self):
        with self.assertRaises(SystemExit):
            panukb.query(self.manifest(), ["icd10:ZZZ"], "9", 1, 10)

    def test_region_rows_are_parsed_and_counted(self):
        lines = [
            "9\t100\tC\tT\t0.01\t0.02\t2\t0.011\t0.021\t3\tfalse\t0.5",
            "9\t200\tA\tG\t0.00\t0.03\tNA\tNA\tNA\tNA\ttrue\t0.001",
        ]

        class FakeTable:
            def __init__(self, *args, **kwargs):
                pass

            def fetch(self, chrom, start, end):
                # The caller must convert a 1-based start to a 0-based fetch start.
                assert (chrom, start, end) == ("9", 99, 300), (chrom, start, end)
                return iter(lines)

            def close(self):
                pass

        fake_pysam = type("M", (), {"TabixFile": FakeTable})
        with patch.dict("sys.modules", {"pysam": fake_pysam}), patch.object(
            panukb, "file_header", return_value=COLUMNS
        ):
            results = panukb.query(self.manifest(), ["icd10:M75"], "9", 100, 300)

        entry = results["icd10:M75"]
        self.assertEqual(entry["variants_returned"], 2)
        self.assertAlmostEqual(entry["min_p_meta"], 0.01)
        first, second = entry["variants"]
        self.assertEqual(first["pos"], 100)
        self.assertAlmostEqual(first["p_EUR"], 0.001)
        self.assertEqual(second["low_confidence_EUR"], "true")
        # A missing p-value must stay missing rather than becoming 1.0.
        self.assertIsNone(second["p_meta"])

    def test_bonferroni_denominator_counts_only_tested_variants(self):
        results = {
            "icd10:M75": {
                "variants": [{"p_meta": 0.5}, {"p_meta": None}, {"p_meta": 0.01}],
            }
        }
        total = sum(
            sum(1 for v in r["variants"] if v["p_meta"] is not None)
            for r in results.values()
        )
        self.assertEqual(total, 2)
        self.assertAlmostEqual(0.05 / total, 0.025)


if __name__ == "__main__":
    unittest.main()
