import importlib.util
import csv
import gzip
import hashlib
import tempfile
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "analyze_gse167339_faki", Path(__file__).parents[1] / "scripts/analyze_gse167339_faki.py"
)
analysis = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(analysis)


class AnalysisTests(unittest.TestCase):
    def test_pinned_source_manifest_verifies_size_and_hash(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            manifest = root / "manifest.tsv"
            rows = []
            for gsm in analysis.SAMPLES:
                for suffix in ("barcodes.tsv.gz", "features.tsv.gz", "matrix.mtx.gz"):
                    name = f"{gsm}_fixture_{suffix}"
                    payload = gzip.compress(name.encode())
                    (root / name).write_bytes(payload)
                    rows.append({"file": name, "gsm": gsm, "bytes": len(payload),
                                 "sha256": hashlib.sha256(payload).hexdigest()})
            with manifest.open("w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=["file", "gsm", "bytes", "sha256"], delimiter="\t")
                writer.writeheader(); writer.writerows(rows)
            analysis.verify_source_manifest(root, manifest)
            target = root / rows[0]["file"]
            target.write_bytes(target.read_bytes() + b"tampered")
            with self.assertRaisesRegex(ValueError, "Pinned source mismatch"):
                analysis.verify_source_manifest(root, manifest)

    def test_pool_sums_counts_cells_and_umis(self):
        a = {"cells": 2, "total_umis": 100, "counts": {g: 3 for g in analysis.PANEL},
             "detected_cells": {g: 1 for g in analysis.PANEL}}
        b = {"cells": 4, "total_umis": 500, "counts": {g: 5 for g in analysis.PANEL},
             "detected_cells": {g: 2 for g in analysis.PANEL}}
        out = analysis.pool([a, b])
        self.assertEqual((out["cells"], out["total_umis"]), (6, 600))
        self.assertEqual(out["counts"]["COL5A1"], 8)
        self.assertEqual(out["detected_cells"]["COL5A1"], 3)

    def test_fixed_panel_unique_identifiers(self):
        self.assertEqual(len(analysis.PANEL), 14)
        self.assertEqual(len(set(analysis.PANEL.values())), 14)
        self.assertEqual(analysis.PANEL["TIMP2"], "ENSG00000035862")

    def test_summary_has_prespecified_contrasts(self):
        sample = {"cells": 10, "total_umis": 1000,
                  "counts": {g: 10 for g in analysis.PANEL},
                  "detected_cells": {g: 2 for g in analysis.PANEL}}
        samples = {gsm: dict(sample) for gsm in analysis.SAMPLES}
        rows = analysis.summarize(samples)
        contrasts = {r["contrast"] for r in rows}
        self.assertIn("donor1_strain_faki_vs_strain_vehicle", contrasts)
        self.assertIn("donor2_strain_faki_vs_pooled_strain_vehicle", contrasts)
        self.assertIn("donor2_strain_faki_vs_vehicle_v1", contrasts)
        self.assertIn("donor2_strain_faki_vs_vehicle_repeat", contrasts)
        self.assertIn("donor1_strain_vehicle_vs_control", contrasts)
        self.assertIn("donor2_strain_vehicle_vs_control", contrasts)
        row = next(r for r in rows if r["contrast"] == "donor1_strain_faki_vs_strain_vehicle")
        self.assertEqual(row["delta_cpm10k"], 0)
        self.assertEqual(row["delta_detection_percentage_points"], 0)


if __name__ == "__main__":
    unittest.main()
