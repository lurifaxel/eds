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
    def test_unique_ids_and_cross_references(self):
        tables = {name: read(name) for name in ("sources", "evidence", "hypotheses", "compounds", "tracks")}
        ids = {}
        for name, rows in tables.items():
            values = [row["id"] for row in rows]
            self.assertTrue(all(values), name)
            self.assertEqual(len(values), len(set(values)), name)
            ids[name] = set(values)
        urls = [row["url"] for row in tables["sources"]]
        self.assertEqual(len(urls), len(set(urls)))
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

    def test_track_score_totals(self):
        fields = ("impact", "plausibility", "computational_feasibility", "value_of_information",
                  "experimental_testability", "resource_feasibility")
        for row in read("tracks"):
            scores = [int(row[field]) for field in fields]
            self.assertTrue(all(1 <= score <= 3 for score in scores), row["id"])
            self.assertEqual(sum(scores), int(row["total"]), row["id"])


if __name__ == "__main__":
    unittest.main()
