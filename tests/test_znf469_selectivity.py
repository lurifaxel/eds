import csv
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "research" / "issue-144-znf469-selectivity-results"


def read_tsv(name):
    with (RESULTS / name).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


class ZNF469SelectivityResultsTests(unittest.TestCase):
    def test_artifacts_and_direct_gene_mapping_are_complete(self):
        expected = {
            "report.md",
            "gene-summary.tsv",
            "sample-normalized-counts.tsv",
            "GSE290035-sample-map.tsv",
            "GSE266939-sample-map.tsv",
            "panel-gene-mapping.tsv",
            "source-manifest.tsv",
        }
        self.assertTrue(expected.issubset({path.name for path in RESULTS.iterdir()}))
        mappings = read_tsv("panel-gene-mapping.tsv")
        self.assertEqual(len(mappings), 21)
        self.assertEqual(len({row["symbol"] for row in mappings}), 21)
        self.assertTrue(all(row["GSE290035_gene_id"] and row["GSE266939_gene_id"] for row in mappings))

    def test_geo_sample_crosswalks_match_prespecified_groups(self):
        skin = read_tsv("GSE290035-sample-map.tsv")
        hepatic = read_tsv("GSE266939-sample-map.tsv")
        self.assertEqual(len(skin), 6)
        self.assertEqual(len(hepatic), 6)
        self.assertEqual([row["geo_accession"] for row in skin], [f"GSM880420{i}" for i in range(3, 9)])
        self.assertEqual([row["group"] for row in skin], ["control"] * 3 + ["perturbation"] * 3)
        self.assertEqual([row["geo_accession"] for row in hepatic], ["GSM8257189", "GSM8257190", "GSM8257191", "GSM8257201", "GSM8257202", "GSM8257203"])
        self.assertEqual([row["group"] for row in hepatic], ["control"] * 3 + ["perturbation"] * 3)

    def test_selectivity_statistics_are_present_only_for_target_rows(self):
        rows = read_tsv("gene-summary.tsv")
        self.assertEqual(len(rows), 42)
        target_rows = [row for row in rows if row["panel"] == "target"]
        self.assertEqual(len(target_rows), 4)
        self.assertTrue(all(row["median_abs_fibrillar_log2ratio"] for row in target_rows))
        self.assertEqual([(row["dataset"], row["gene_symbol"], row["rank_abs_among_six_collagen_genes"]) for row in target_rows], [("GSE290035", "COL5A1", "6"), ("GSE290035", "COL5A2", "4"), ("GSE266939", "COL5A1", "6"), ("GSE266939", "COL5A2", "5")])
        self.assertTrue(all(row["rank_abs_among_six_collagen_genes"] == "NA" for row in rows if row["panel"] not in ("target", "fibrillar_comparator")))
        self.assertTrue(all(row["median_abs_fibrillar_log2ratio"] == "NA" for row in rows if row["panel"] != "target"))
        self.assertTrue(all("pvalue" not in key.lower() and "padj" not in key.lower() for key in rows[0]))

    def test_target_direction_and_comparator_gate_fail_as_reported(self):
        rows = read_tsv("gene-summary.tsv")
        targets = [row for row in rows if row["panel"] == "target"]
        self.assertTrue(all(float(row["perturbation_vs_control_log2_ratio"]) < 0 for row in targets))
        self.assertTrue(all(abs(float(row["perturbation_vs_control_log2_ratio"])) < float(row["median_abs_fibrillar_log2ratio"]) for row in targets))
        skin_targets = [row for row in targets if row["dataset"] == "GSE290035"]
        hepatic_targets = [row for row in targets if row["dataset"] == "GSE266939"]
        self.assertTrue(all(row["proliferation_suppression_flag"] == "TRUE" for row in skin_targets))
        self.assertTrue(all(row["proliferation_suppression_flag"] == "FALSE" for row in hepatic_targets))

    def test_sample_normalized_values_cover_every_prespecified_gene(self):
        rows = read_tsv("sample-normalized-counts.tsv")
        self.assertEqual(len(rows), 21 * 12)
        self.assertTrue(all(row["normalized_count"] not in ("", "NA") for row in rows))
        self.assertNotIn("raw_count", rows[0])
        self.assertTrue(all(row["size_factor"] not in ("", "NA") for row in rows))

    def test_source_manifest_pins_accessions_and_hashes(self):
        rows = read_tsv("source-manifest.tsv")
        self.assertEqual(len(rows), 5)
        self.assertTrue(all(row["url"].startswith("https://") for row in rows))
        self.assertTrue(all(row["access_date"] == "2026-12-06" for row in rows))
        self.assertTrue(all(len(row["sha256"]) == 64 for row in rows))


if __name__ == "__main__":
    unittest.main()
