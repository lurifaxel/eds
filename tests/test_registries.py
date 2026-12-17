import csv
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRIES = ROOT / "registries"


def read(name):
    with (REGISTRIES / f"{name}.csv").open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


class RegistryTests(unittest.TestCase):
    def test_registry_rows_match_header_width(self):
        for path in REGISTRIES.glob("*.csv"):
            with path.open(newline="", encoding="utf-8") as file:
                rows = list(csv.reader(file))
            self.assertTrue(rows, path.name)
            for line_number, row in enumerate(rows[1:], start=2):
                self.assertEqual(len(row), len(rows[0]), f"{path.name}:{line_number}")

    def test_comma_containing_dosage_sources_preserve_columns(self):
        sources = {row["id"]: row for row in read("sources")}
        evidence = {row["id"]: row for row in read("evidence")}
        self.assertIn("Knockout of collagen V in development, but not in skeletal maturity",
                      sources["S86"]["title"])
        self.assertEqual(sources["S86"]["url"],
                         "https://pmc.ncbi.nlm.nih.gov/articles/PMC13063014/")
        self.assertIn("juvenile molecular measurements do not calibrate adult injury mechanics",
                      evidence["E49"]["limitations"].casefold())
        self.assertIn("postnatal-day-30", evidence["E49"]["context"])
        self.assertEqual(evidence["E49"]["status"], "verified source")

    def test_repaired_evidence_rows_preserve_field_meaning(self):
        evidence = {row["id"]: row for row in read("evidence")}
        self.assertIn("row count, set size, lead overlaps",
                      evidence["E156"]["status"])
        self.assertIn("do not establish assembly, function or treatment effect",
                      evidence["E158"]["limitations"])
        self.assertIn("Checksum-verified CC0 txt.zip", evidence["E158"]["status"])
        self.assertIn("not direct replication or equivalence",
                      evidence["E219"]["status"])
        self.assertIn("nonmatched variants, cohorts and/or unspecified assays",
                      evidence["E220"]["context"])
        self.assertIn("Issue #157", evidence["E220"]["status"])

    def test_source_aliases_and_cross_references(self):
        tables = {name: read(name) for name in ("sources", "evidence", "hypotheses", "compounds", "tracks")}
        ids = {}
        for name, rows in tables.items():
            values = [row["id"] for row in rows]
            self.assertTrue(all(values), name)
            self.assertEqual(len(values), len(set(values)), name)
            ids[name] = set(values)
        sources = {row["id"]: row for row in tables["sources"]}
        by_url = {}
        for row in tables["sources"]:
            by_url.setdefault(row["url"], []).append(row)
        for url, rows in by_url.items():
            if len(rows) == 1:
                self.assertNotRegex(rows[0]["notes"], r"\bAlias of S\d+\b")
                continue
            canonical = [row for row in rows
                         if not re.search(r"\bAlias of S(\d+)\b", row["notes"])]
            self.assertEqual(len(canonical), 1, url)
            canonical_id = canonical[0]["id"]
            for row in rows:
                if row["id"] == canonical_id:
                    continue
                alias = re.search(r"\bAlias of S(\d+)\b", row["notes"])
                self.assertIsNotNone(alias, (row["id"], url))
                target = sources[f"S{alias.group(1)}"]
                self.assertEqual(target["url"], url, row["id"])
                self.assertNotRegex(target["notes"], r"\bAlias of S\d+\b", row["id"])
        for name, field, target in (
            ("evidence", "source_ids", "sources"),
            ("hypotheses", "evidence_ids", "evidence"),
            ("hypotheses", "context_or_counterevidence_ids", "evidence"),
            ("compounds", "evidence_ids", "evidence"),
        ):
            for row in tables[name]:
                references = set(filter(None, row[field].split(";")))
                self.assertFalse(references - ids[target], (row["id"], field))
        decisions = set(re.findall(r"^## (D\d+):", (ROOT / "research/decisions.md").read_text(), re.MULTILINE))
        for row in tables["tracks"]:
            self.assertIn(row["decision"], decisions, row["id"])

    def test_track_effort_allocation(self):
        effort = [int(row["effort_percent"]) for row in read("tracks")]
        self.assertTrue(all(0 <= share <= 100 for share in effort))
        self.assertEqual(sum(effort), 100)

    def test_track_score_totals(self):
        fields = ("impact", "plausibility", "computational_feasibility", "value_of_information",
                  "experimental_testability", "resource_feasibility")
        for row in read("tracks"):
            scores = [int(row[field]) for field in fields]
            self.assertTrue(all(1 <= score <= 3 for score in scores), row["id"])
            self.assertEqual(sum(scores), int(row["total"]), row["id"])


if __name__ == "__main__":
    unittest.main()
