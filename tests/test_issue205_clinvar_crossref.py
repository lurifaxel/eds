"""Offline tests for the ClinVar cross-reference and its fetcher (issue #205).

No test reaches the network. What is tested is everything that could silently produce a wrong
clinical-sounding claim: how ClinVar's free-text classifications are grouped, how a variant's
distance from an exon is measured, how variants are sorted into targets and controls, and how
the positive-call rate among benign-labelled variants is computed from the benign set.
"""

from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import crossref_clinvar_splice_candidates as cross  # noqa: E402
import fetch_clinvar_variants as fetch  # noqa: E402


class SpdiTests(unittest.TestCase):
    """Positions come from ClinVar's normalised SPDI, which is 0-based."""

    def test_a_substitution_is_parsed_and_shifted_to_one_based(self):
        parsed = fetch.parse_spdi("NC_000009.12:134754177:C:T")
        self.assertEqual(parsed["position"], 134754178)
        self.assertEqual((parsed["ref"], parsed["alt"]), ("C", "T"))

    def test_a_deletion_is_refused_rather_than_coerced(self):
        self.assertIsNone(fetch.parse_spdi("NC_000009.12:134738737:AATTC:"))

    def test_an_insertion_is_refused(self):
        self.assertIsNone(fetch.parse_spdi("NC_000009.12:134738737::GG"))

    def test_a_multi_base_substitution_is_refused(self):
        self.assertIsNone(fetch.parse_spdi("NC_000009.12:134738737:AT:GC"))

    def test_a_malformed_spdi_is_refused(self):
        self.assertIsNone(fetch.parse_spdi("nonsense"))
        self.assertIsNone(fetch.parse_spdi(""))

    def test_a_non_numeric_position_is_refused(self):
        self.assertIsNone(fetch.parse_spdi("NC_000009.12:abc:C:T"))

    def test_lower_case_bases_are_normalised(self):
        parsed = fetch.parse_spdi("NC_000009.12:100:c:t")
        self.assertEqual((parsed["ref"], parsed["alt"]), ("C", "T"))


class ClassificationTests(unittest.TestCase):
    def test_likely_pathogenic_counts_as_pathogenic_despite_its_lower_case_p(self):
        # Matching "Pathogenic" case-sensitively silently drops every "Likely pathogenic",
        # which is most of them.
        self.assertEqual(cross.classify("Likely pathogenic"), "pathogenic")

    def test_benign_and_likely_benign_group_together(self):
        self.assertEqual(cross.classify("Benign/Likely benign"), "benign")
        self.assertEqual(cross.classify("Likely benign"), "benign")

    def test_conflicting_is_its_own_group_even_though_it_contains_pathogenicity(self):
        self.assertEqual(
            cross.classify("Conflicting classifications of pathogenicity"), "conflicting"
        )

    def test_an_empty_or_missing_classification_is_uncertain(self):
        self.assertEqual(cross.classify(""), "uncertain")
        self.assertEqual(cross.classify(None), "uncertain")
        self.assertEqual(cross.classify("not provided"), "uncertain")

    def test_uncertain_significance_is_uncertain(self):
        self.assertEqual(cross.classify("Uncertain significance"), "uncertain")


class DistanceTests(unittest.TestCase):
    EXONS = [(100, 200), (500, 600)]

    def test_a_position_inside_an_exon_is_zero(self):
        self.assertEqual(cross.distance_to_exon(150, self.EXONS), 0)

    def test_a_position_just_outside_an_exon_is_one(self):
        self.assertEqual(cross.distance_to_exon(201, self.EXONS), 1)
        self.assertEqual(cross.distance_to_exon(99, self.EXONS), 1)

    def test_the_nearest_exon_wins(self):
        self.assertEqual(cross.distance_to_exon(450, self.EXONS), 50)

    def test_an_exon_boundary_itself_is_inside(self):
        self.assertEqual(cross.distance_to_exon(100, self.EXONS), 0)
        self.assertEqual(cross.distance_to_exon(600, self.EXONS), 0)


class GroupingTests(unittest.TestCase):
    def _row(self, classification, distance):
        return {"classification": classification, "distance_to_exon": distance}

    def test_a_deep_uncertain_variant_is_a_target(self):
        self.assertEqual(cross.group_of(self._row("Uncertain significance", 200)),
                         "unresolved_deep")

    def test_an_uncertain_variant_beside_an_exon_is_not_a_target(self):
        # Two bases from an exon it would be disrupting the existing site, a different and
        # much easier mechanism than creating a new one.
        self.assertEqual(cross.group_of(self._row("Uncertain significance", 2)),
                         "unresolved_near_exon")

    def test_a_deep_benign_variant_is_a_control(self):
        self.assertEqual(cross.group_of(self._row("Likely benign", 300)), "benign_deep")

    def test_a_pathogenic_variant_at_a_canonical_site_is_a_pipeline_check(self):
        self.assertEqual(cross.group_of(self._row("Pathogenic", 1)), "pathogenic_near_exon")

    def test_the_depth_boundary_is_exclusive(self):
        self.assertEqual(cross.group_of(self._row("Benign", cross.DEEP)), "benign_near_exon")
        self.assertEqual(cross.group_of(self._row("Benign", cross.DEEP + 1)), "benign_deep")

    def test_conflicting_variants_count_as_unresolved(self):
        self.assertEqual(
            cross.group_of(self._row("Conflicting classifications of pathogenicity", 100)),
            "unresolved_deep",
        )


class FalsePositiveTests(unittest.TestCase):
    """The benign deep-intronic set is what finally gives the method a rough positive-call rate among benign-labelled variants."""

    def _rows(self, gains):
        return [{"group": "benign_deep", "gain": gain} for gain in gains]

    def test_the_rate_is_the_share_of_benign_controls_above_each_threshold(self):
        rates = cross.positive_call_rates(self._rows([0.9, 0.6, 0.3, 0.01]))
        self.assertEqual(rates["0.8"]["above"], 1)
        self.assertEqual(rates["0.5"]["above"], 2)
        self.assertEqual(rates["0.2"]["above"], 3)
        self.assertAlmostEqual(rates["0.8"]["rate"], 0.25)

    def test_unscored_controls_are_not_counted_as_passing(self):
        rows = self._rows([0.9]) + [{"group": "benign_deep"}]
        rates = cross.positive_call_rates(rows)
        self.assertEqual(rates["0.8"]["of"], 1)

    def test_only_deep_benign_variants_are_controls(self):
        rows = self._rows([0.9]) + [{"group": "benign_near_exon", "gain": 0.95}]
        self.assertEqual(cross.positive_call_rates(rows)["0.8"]["of"], 1)

    def test_no_controls_yet_reports_no_rate_rather_than_zero(self):
        rates = cross.positive_call_rates([])
        self.assertIsNone(rates["0.5"]["rate"])
        self.assertEqual(rates["0.5"]["above"], 0)


class BestGainTests(unittest.TestCase):
    def test_the_larger_of_the_two_gains_is_taken(self):
        self.assertAlmostEqual(
            cross.best_gain({"acceptor_gain": 0.2, "donor_gain": 0.7}), 0.7
        )
        self.assertAlmostEqual(
            cross.best_gain({"acceptor_gain": 0.8, "donor_gain": 0.1}), 0.8
        )


class ExonLoadingTests(unittest.TestCase):
    def test_only_the_mane_transcripts_exons_are_loaded(self):
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "exons.json")
            with open(path, "w") as handle:
                json.dump(
                    {
                        "100-200": [[cross.MANE, "protein_coding"]],
                        "300-400": [["ENST00000371820", "protein_coding"]],
                        "500-600": [["ENST00000371820", "protein_coding"],
                                    [cross.MANE, "protein_coding"]],
                    },
                    handle,
                )
            self.assertEqual(cross.mane_exons(path), [(100, 200), (500, 600)])


if __name__ == "__main__":
    unittest.main()


class ExonicGroupingTests(unittest.TestCase):
    """A variant inside an exon is not 'near an exon'; the scan never scores it."""

    def test_an_exonic_variant_gets_its_own_group(self):
        self.assertEqual(
            cross.group_of({"classification": "Benign", "distance_to_exon": 0}),
            "benign_exonic",
        )

    def test_exonic_variants_do_not_pad_the_near_exon_counts(self):
        exonic = cross.group_of({"classification": "Uncertain significance",
                                 "distance_to_exon": 0})
        near = cross.group_of({"classification": "Uncertain significance",
                               "distance_to_exon": 1})
        self.assertNotEqual(exonic, near)

    def test_conflicting_and_uncertain_exonic_variants_group_together(self):
        # The same merge the intronic groups make, so the two halves count alike.
        self.assertEqual(
            cross.group_of({"classification": "Conflicting classifications of pathogenicity",
                            "distance_to_exon": 0}),
            "unresolved_exonic",
        )
        self.assertEqual(
            cross.group_of({"classification": "Uncertain significance",
                            "distance_to_exon": 0}),
            "unresolved_exonic",
        )

    def test_an_exonic_pathogenic_variant_is_not_a_pipeline_check(self):
        self.assertEqual(
            cross.group_of({"classification": "Pathogenic", "distance_to_exon": 0}),
            "pathogenic_exonic",
        )
