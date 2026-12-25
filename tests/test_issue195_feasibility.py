import importlib.util
import unittest

for dependency in ['xlrd']:
    if importlib.util.find_spec(dependency) is None:
        raise unittest.SkipTest(f"Optional dependency {dependency} is required")


from scripts.analyze_issue195_feasibility import comparable, discordant


class FamilyScreenTests(unittest.TestCase):
    def test_discordance_requires_matched_observed_extensibility(self):
        self.assertTrue(discordant((25, '+', '+'), (30, '+', '-')))
        self.assertTrue(discordant((25, '-', '+'), (30, '-', '-')))
        self.assertFalse(discordant((25, '+', '+'), (30, '-', '-')))
        self.assertFalse(discordant((25, '+', ''), (30, '+', '-')))

    def test_age_screen_excludes_missing_and_crosses_age_boundary(self):
        self.assertTrue(comparable((20, '+', '+'), (30, '+', '-')))
        self.assertFalse(comparable((None, '+', '+'), (20, '+', '-')))
        self.assertFalse(comparable((17, '+', '+'), (18, '+', '-')))
        self.assertFalse(comparable((20, '+', '+'), (31, '+', '-')))


if __name__ == '__main__':
    unittest.main()
