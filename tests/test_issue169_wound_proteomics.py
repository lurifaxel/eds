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

    def test_verifies_the_published_40_character_sha1_digest(self):
        content = b"processed workbook fixture"
        expected = audit.hashlib.sha1(content).hexdigest()
        self.assertTrue(audit.workbook_sha1_matches(content, expected))
        self.assertFalse(audit.workbook_sha1_matches(content, expected[:32]))
        self.assertFalse(audit.workbook_sha1_matches(content, None))


if __name__ == "__main__":
    unittest.main()
