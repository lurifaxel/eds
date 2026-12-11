import unittest

from scripts import audit_issue169_wound_proteomics as audit


class WoundProteomicsAuditTest(unittest.TestCase):
    def test_parses_pooled_reference_channel(self):
        self.assertEqual(
            audit.parse_channel_header("F8, 134N, Control, pooled"),
            ("F8", "pooled_control", "control"),
        )

    def test_parses_donor_and_day_without_using_abundance_values(self):
        self.assertEqual(
            audit.parse_channel_header("F8, 127C, P4 /:2, Day7"),
            ("F8", "P4", "7"),
        )

    def test_rejects_heading_without_a_stage(self):
        self.assertIsNone(audit.parse_channel_header("F8, 126, P4 sample"))


if __name__ == "__main__":
    unittest.main()
