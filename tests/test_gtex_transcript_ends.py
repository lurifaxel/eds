import unittest

from scripts.analyze_gtex_transcript_ends import (
    sample_classified_columns,
    matching_transcript_id,
    site_class,
    summarize,
    validate_count_columns,
)


class SampleClassifiedColumnTests(unittest.TestCase):
    def test_groups_sample_classified_repeats_without_calling_them_controls(self):
        columns = [
            "GTEX-AAAA-0008-SM-12345",
            "GTEX-BBBB-0008-SM-12346_ctrl1",
            "GTEX-AAAA-0008-SM-12345_rep",
            "GTEX-BBBB-0008-SM-12346_exp2",
            "K562_ampure",
        ]
        self.assertEqual(sample_classified_columns(columns), {"GTEX-AAAA": [0, 2]})


class TranscriptRowMappingTests(unittest.TestCase):
    def test_maps_flair_gene_suffix_to_gtf_transcript_id(self):
        transcript_id = "abc-uuid_ENSG00000130635.15"
        row_id = transcript_id + "_ENSG00000130635.15"
        self.assertEqual(matching_transcript_id(row_id, {transcript_id}), transcript_id)

    def test_requires_identical_count_matrix_column_order(self):
        expected = ["GTEX-AAAA-0008-SM-1", "GTEX-BBBB-0008-SM-2"]
        validate_count_columns(expected, expected)
        with self.assertRaises(ValueError):
            validate_count_columns(expected[::-1], expected)


class SiteClassTests(unittest.TestCase):
    def test_classifies_five_col5a1_sites_from_explicit_utr(self):
        model = {
            "utrs": [(134842800, 134844200)],
            "exons": [(134842800, 134844200)],
        }
        self.assertEqual(site_class(model, "COL5A1", explicit_utr=True), ("all_sites", 5))

    def test_marks_exonic_site_overlap_unresolved_without_utr_annotation(self):
        model = {
            "utrs": [],
            "exons": [(134842800, 134842950)],
        }
        self.assertEqual(site_class(model, "COL5A1", explicit_utr=True), ("unresolved", 0))
        self.assertEqual(site_class(model, "COL5A1", explicit_utr=False), ("exonic_overlap_1_of_5", 1))


class DonorSummaryTests(unittest.TestCase):
    def test_does_not_sum_library_repeats_to_cross_read_threshold(self):
        model = {
            "gene": "COL5A1",
            "gene_linkage": "gene_id",
            "utrs": [(134842800, 134844200)],
            "exons": [(134842800, 134844200)],
        }
        summary = summarize(
            {"transcript-1": model},
            {"transcript-1": [6, 8]},
            {"GTEX-AAAA": [0, 1]},
            explicit_utr=True,
        )
        cls = summary["COL5A1"]["classes"]["all_sites"]
        self.assertEqual(cls["donors_with_any_reads"], 1)
        self.assertEqual(cls["donors_with_at_least_10_reads"], 0)
        self.assertFalse(cls["recurrent_at_10_reads"])


if __name__ == "__main__":
    unittest.main()
