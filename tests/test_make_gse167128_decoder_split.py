import unittest

from scripts.make_gse167128_decoder_split import build_split


def sample(run, condition, tag, qualified="TRUE", cell="GM00942", drug="S1", drug1="", drug2=""):
    return {
        "sampleID_demultiplexed": f"{run}_{condition}_{tag}",
        "experiment": run,
        "condition": condition,
        "read_qualified": qualified,
        "cellType": cell,
        "Catalog.No.": drug,
        "Catalog.No._drug1": drug1,
        "Catalog.No._drug2": drug2,
    }


class DecoderSplitTests(unittest.TestCase):
    def test_split_is_deterministic_grouped_and_excludes_singletons(self):
        rows = [
            sample("run1", "single", "a"), sample("run1", "single", "b"),
            sample("run1", "combo", "a", drug="", drug1="S2", drug2="S3"),
            sample("run1", "combo", "b", drug="", drug1="S2", drug2="S3"),
            sample("run1", "singleton", "a"),
            sample("run1", "singleton", "b", qualified="FALSE"),
            sample("run1", "control", "a", drug="", cell="GM00942"),
        ]
        rows[-1]["condition"] = "DMSOonly-control"
        first = build_split(rows, seed=7, source_manifest_sha256="abc")
        second = build_split(rows, seed=7, source_manifest_sha256="abc")
        self.assertEqual(first, second)
        self.assertEqual(len(first), 4)
        by_condition = {}
        for row in first:
            by_condition.setdefault(row["condition"], set()).add(row["split"])
            self.assertEqual(row["source_manifest_sha256"], "abc")
        self.assertEqual(set(by_condition), {"single", "combo"})
        self.assertTrue(all(len(splits) == 1 for splits in by_condition.values()))

    def test_rejects_compound_overlap_between_conditions(self):
        rows = [
            sample("run1", "a", "1", drug="S1"), sample("run1", "a", "2", drug="S1"),
            sample("run1", "b", "1", drug="S1"), sample("run1", "b", "2", drug="S1"),
        ]
        with self.assertRaisesRegex(ValueError, "crosses intervention groups"):
            build_split(rows)


if __name__ == "__main__":
    unittest.main()
