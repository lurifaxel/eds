import importlib.util
import unittest

for dependency in ['PIL']:
    if importlib.util.find_spec(dependency) is None:
        raise unittest.SkipTest(f"Optional dependency {dependency} is required")

import tempfile
from pathlib import Path

try:
    import numpy as np
except ImportError:
    np = None

if np is not None:
    from scripts.prototype_issue119_tem import (
        equivalent_diameter,
        label_components,
        otsu_threshold,
        run,
    )


@unittest.skipIf(np is None, "Install NumPy and Pillow to run the image-prototype checks")
class TemPrototypeTests(unittest.TestCase):
    def test_otsu_separates_dark_profiles_from_light_background(self):
        image = np.full((20, 20), 220, dtype=np.uint8)
        image[5:15, 5:15] = 60
        threshold = otsu_threshold(image)
        self.assertGreater(threshold, 60)
        self.assertLess(threshold, 220)

    def test_connected_component_labeling_keeps_diagonal_pixels_together(self):
        mask = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1]], dtype=bool)
        labels, stats = label_components(mask)
        self.assertEqual(1, len(stats))
        self.assertEqual(3, stats[int(labels[0, 0])]["area_px"])

    def test_equivalent_diameter_of_unit_circle(self):
        self.assertAlmostEqual(2.0, equivalent_diameter(np.pi))

    def test_published_figure_demo_records_threshold_instability(self):
        root = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as temporary:
            result = run(
                root / "research/issue-119-tem/images/angwin-2019-figure-2.jpg",
                root / "research/issue-119-tem/manual-reference.json",
                Path(temporary),
            )
        summary = result["manual_reference_summary"]
        self.assertEqual(10, summary["profile_count"])
        self.assertEqual(10, summary["segmented_count"])
        self.assertEqual(6, summary["threshold_stable_count"])
        self.assertFalse(summary["gates"]["overall_pass"])


if __name__ == "__main__":
    unittest.main()
