"""Tests for the miR-29 seed-site analysis of collagen transcripts (issue #70)."""

import importlib.util
import json
import os
import unittest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(HERE, "scripts", "analyze_issue70_mir29_seed_sites.py")
OUTPUT = os.path.join(HERE, "research", "issue-70-mir29-seed-sites.json")
FASTA = os.path.join(HERE, "research", "issue-70-mir29-seed-sites", "refseq-mrna.fasta")
PRECURSOR = os.path.join(
    HERE, "research", "issue-70-mir29-seed-sites", "mir29a-precursor.fasta"
)

spec = importlib.util.spec_from_file_location("issue70_seed_sites", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

GENES = ["COL5A1", "COL5A2", "COL1A1", "COL1A2", "COL3A1"]


class SeedDefinitions(unittest.TestCase):
    def test_site_strings_derive_from_the_mir29_seed(self):
        """Each site class must be the reverse complement of the stated seed."""
        seed = module.MIR29A_3P[1:8]  # nucleotides 2-8
        self.assertEqual(seed, "AGCACCA")
        complement = {"A": "T", "C": "G", "G": "C", "U": "A"}
        site_7mer_m8 = "".join(complement[base] for base in reversed(seed))
        classes = dict(module.SITE_CLASSES)
        self.assertEqual(classes["7mer-m8"], site_7mer_m8)
        self.assertEqual(classes["6mer"], site_7mer_m8[1:])
        self.assertEqual(classes["8mer"], classes["7mer-m8"] + "A")
        self.assertEqual(classes["7mer-A1"], classes["6mer"] + "A")

    def test_mature_sequence_occurs_in_the_committed_precursor(self):
        """The mature miR-29a-3p sequence must be verifiable against NR_029503.1."""
        with open(PRECURSOR, encoding="utf-8") as handle:
            lines = [line.strip() for line in handle if line.strip()]
        self.assertTrue(lines[0].startswith(">"))
        self.assertIn("NR_029503.1", lines[0])
        precursor = "".join(lines[1:])
        self.assertEqual(set(precursor) <= set("ACGU"), True)
        self.assertIn(module.MIR29A_3P, precursor)

    def test_binomial_tail_against_known_values(self):
        self.assertAlmostEqual(module.binomial_tail(0, 5, 0.3), 1.0, places=9)
        self.assertAlmostEqual(module.binomial_tail(6, 5, 0.3), 0.0, places=9)
        self.assertAlmostEqual(module.binomial_tail(1, 1, 0.25), 0.25, places=9)
        self.assertAlmostEqual(module.binomial_tail(2, 2, 0.5), 0.25, places=9)
        self.assertAlmostEqual(module.binomial_tail(1, 2, 0.5), 0.75, places=9)

    def test_classify_sites_drops_a_weaker_match_that_merely_touches(self):
        """Documented limitation, pinned so it is not mistaken for containment.

        Two distinct 6mer cores sharing one nucleotide with an 8mer: the weaker
        one is dropped. This is the rule's behaviour, not a bug in this report,
        where every dropped match is strictly contained. Pinned so that reusing
        the function on other sequence cannot quietly under-count.
        """
        sites = module.classify_sites("AAAGGTGCTGGTGCTAAAA")
        self.assertEqual([(s["start"], s["class"]) for s in sites], [(9, "8mer")])

    def test_counting_overlaps(self):
        self.assertEqual(module.count_overlapping("AAAA", "AA"), 3)
        self.assertEqual(module.count_overlapping("GGTGCTGGTGCTA", "GGTGCT"), 2)
        self.assertEqual(module.find_positions("GGTGCTGGTGCT", "GGTGCT"), [1, 7])

    def test_expected_occurrences_is_bounded_and_scales(self):
        uniform = "ACGT" * 250
        expected = module.expected_occurrences(uniform, "GGTGCT")
        self.assertGreater(expected, 0.0)
        self.assertLess(expected, len(uniform))
        longer = module.expected_occurrences(uniform * 2, "GGTGCT")
        self.assertGreater(longer, expected)
        self.assertEqual(module.expected_occurrences("", "GGTGCT"), 0.0)


class FastaIntegrity(unittest.TestCase):
    def setUp(self):
        self.records = module.read_fasta(FASTA)

    def test_every_expected_gene_is_present_once(self):
        names = [fields["gene"] for fields, _ in self.records]
        self.assertEqual(sorted(names), sorted(GENES))

    def test_sequence_lengths_and_reading_frames(self):
        for fields, sequence in self.records:
            gene = fields["gene"]
            self.assertEqual(len(sequence), int(fields["length"]), gene)
            self.assertEqual(set(sequence) <= set("ACGTN"), True, gene)
            start, end = int(fields["start"]), int(fields["end"])
            cds = sequence[start - 1 : end]
            self.assertEqual(len(cds) % 3, 0, gene)
            self.assertIn(cds[-3:], ("TAA", "TAG", "TGA"), gene)
            self.assertEqual(cds[:3], "ATG", gene)


class Results(unittest.TestCase):
    def setUp(self):
        with open(OUTPUT, encoding="utf-8") as handle:
            self.result = json.load(handle)

    def test_output_regenerates_byte_identically(self):
        """Regenerate into a temp file, so a failing run cannot self-heal.

        An earlier version called main(), which writes the tracked JSON in
        place: a first failing run would repair the file and the second run
        would pass. This compares without touching the working tree.
        """
        with open(OUTPUT, "rb") as handle:
            committed = handle.read()
        expected = json.loads(committed)
        regenerated = module.analyse(module.read_fasta(FASTA))
        # Runtime provenance may differ across supported Python versions.
        self.assertRegex(expected["environment"]["python"], r"^\d+\.\d+\.\d+$")
        regenerated["environment"]["python"] = expected["environment"]["python"]
        self.assertEqual(committed.decode("utf-8"), json.dumps(regenerated, indent=2, sort_keys=True) + "\n")

    def test_every_cds_match_is_an_in_frame_gly_ala_codon_pair(self):
        """The coding-sequence artefact claim: no CDS match is out of frame."""
        summary = self.result["cds_artefact_summary"]
        self.assertEqual(
            summary["7mer_m8_matches_in_cds_across_genes"],
            summary["of_those_in_frame_as_gly_ala"],
        )
        self.assertGreater(summary["7mer_m8_matches_in_cds_across_genes"], 0)
        self.assertEqual(summary["of_those_out_of_frame"], 0)
        for gene in GENES:
            frames = self.result["genes"][gene]["cds_7mer_m8_codon_frames"]
            self.assertEqual(
                set(frames) - {"0"}, set(), "%s has out-of-frame CDS matches" % gene
            )

    def test_counts_are_internally_consistent(self):
        for gene in GENES:
            entry = self.result["genes"][gene]
            self.assertEqual(
                entry["utr5_length"] + entry["cds_length"] + entry["utr3_length"],
                entry["mrna_length"],
                gene,
            )
            for name in dict(module.SITE_CLASSES):
                self.assertLessEqual(
                    entry["sites_3utr"][name] + entry["sites_cds"][name],
                    entry["sites_full_mrna"][name],
                    "%s %s" % (gene, name),
                )
            self.assertEqual(
                len(entry["positions_3utr_7mer_m8"]), entry["sites_3utr"]["7mer-m8"], gene
            )
            self.assertLessEqual(
                entry["sites_3utr"]["8mer"], entry["sites_3utr"]["7mer-m8"], gene
            )
            self.assertLessEqual(
                entry["sites_3utr"]["7mer-m8"], entry["sites_3utr"]["6mer"], gene
            )

    def test_reported_positions_fall_inside_the_three_prime_utr(self):
        records = {fields["gene"]: (fields, seq) for fields, seq in module.read_fasta(FASTA)}
        for gene in GENES:
            fields, sequence = records[gene]
            utr3 = sequence[int(fields["end"]) :]
            for position in self.result["genes"][gene]["positions_3utr_7mer_m8"]:
                self.assertEqual(utr3[position - 1 : position + 6], "TGGTGCT", gene)

    def test_reproduces_the_col5a1_site_map_recorded_for_issue_75(self):
        """E127 and research/col5a1-mir29-transcript-map.md record five sites.

        That map came from a different code path, against Ensembl and RefSeq.
        This analysis must land on the same five positions and classes, or one
        of the two is wrong.
        """
        expected = [
            (553, "6mer"),
            (1039, "7mer-m8"),
            (1079, "8mer"),
            (1413, "8mer"),
            (1794, "7mer-m8"),
        ]
        observed = [
            (site["start"], site["class"])
            for site in self.result["genes"]["COL5A1"]["distinct_sites_3utr"]
        ]
        self.assertEqual(observed, expected)

    def test_every_dropped_match_is_strictly_contained_in_a_kept_one(self):
        """The report and the script docstring claim this; here it is checked.

        The de-overlap rule drops any weaker match sharing a nucleotide with a
        stronger one, not only one contained in it. For the committed inputs
        every dropped match is strictly contained, so the rule costs nothing
        here. If that ever stops being true the counts need revisiting.
        """
        records = {fields["gene"]: (fields, seq) for fields, seq in module.read_fasta(FASTA)}
        for gene in GENES:
            fields, sequence = records[gene]
            utr3 = sequence[int(fields["end"]) :]
            kept = [
                (site["start"], site["start"] + len(site["site"]))
                for site in self.result["genes"][gene]["distinct_sites_3utr"]
            ]
            kept_starts = {site["start"] for site in self.result["genes"][gene]["distinct_sites_3utr"]}
            for name, motif in module.SITE_CLASSES:
                for start in module.find_positions(utr3, motif):
                    end = start + len(motif)
                    if start in kept_starts and any(
                        start == k_start and end == k_end for k_start, k_end in kept
                    ):
                        continue
                    contained = any(
                        k_start <= start and end <= k_end for k_start, k_end in kept
                    )
                    self.assertTrue(
                        contained,
                        "%s: %s match at %d is dropped without being contained"
                        % (gene, name, start),
                    )

    def test_distinct_sites_do_not_overlap(self):
        for gene in GENES:
            entry = self.result["genes"][gene]
            claimed = set()
            for site in entry["distinct_sites_3utr"]:
                span = set(range(site["start"], site["start"] + len(site["site"])))
                self.assertEqual(span & claimed, set(), gene)
                claimed |= span
            self.assertEqual(
                sum(entry["distinct_site_counts_3utr"].values()),
                entry["distinct_site_total_3utr"],
                gene,
            )

    def test_density_rank_of_col5a1_is_exactly_fourth_of_five(self):
        """Honesty check, asserted as a rank so the prose cannot drift.

        An earlier draft of the report said third of five. It is fourth, and
        three genes are denser. The claim is load-bearing, so it is pinned.
        """
        density = {
            gene: self.result["genes"][gene]["distinct_sites_per_kb_3utr"]
            for gene in GENES
        }
        order = sorted(GENES, key=lambda gene: density[gene], reverse=True)
        self.assertEqual(order.index("COL5A1") + 1, 4)
        self.assertEqual(
            [gene for gene in order if density[gene] > density["COL5A1"]],
            ["COL1A2", "COL3A1", "COL1A1"],
        )
        self.assertGreater(density["COL5A1"], density["COL5A2"])

    def test_transcript_partition_accounts_for_every_match(self):
        """5' UTR plus CDS plus 3' UTR must equal the full-transcript count.

        Without the 5' UTR column the published table left four counts
        unexplained, which is how an overreaching artefact claim slipped in.
        """
        for gene in GENES:
            entry = self.result["genes"][gene]
            for name in list(dict(module.SITE_CLASSES)) + [
                "workbook_ATGGTGCT",
                "workbook_ATGGTGCTA",
            ]:
                self.assertEqual(
                    entry["sites_5utr"][name]
                    + entry["sites_cds"][name]
                    + entry["sites_3utr"][name],
                    entry["sites_full_mrna"][name],
                    "%s %s" % (gene, name),
                )

    def test_five_prime_utr_matches_are_not_attributed_to_the_codon_artefact(self):
        """COL5A2 and COL3A1 carry 5' UTR matches the Gly-Ala story cannot cover."""
        self.assertEqual(
            self.result["genes"]["COL5A2"]["positions_5utr_7mer_m8"], [18, 58, 91]
        )
        self.assertEqual(self.result["genes"]["COL3A1"]["positions_5utr_7mer_m8"], [50])
        for gene in ("COL5A1", "COL1A1", "COL1A2"):
            self.assertEqual(self.result["genes"][gene]["positions_5utr_7mer_m8"], [])

    def test_the_col5a1_col5a2_difference_is_not_significant(self):
        """The comparison the report rests on must carry its own uncertainty."""
        comparison = self.result["col5a1_vs_col5a2"]
        self.assertEqual(comparison["total_sites"], 7)
        for null in ("length_only_null", "composition_matched_null"):
            self.assertGreater(comparison[null]["p_col5a1_at_least_observed"], 0.05, null)

    def test_the_composition_null_is_the_preferred_one_and_is_less_kind(self):
        """The site string is GC-rich and the two UTRs differ in GC content.

        A length-only null favours COL5A1. The report must read the
        composition-matched null, under which the observed share is below
        expectation, so this pins both the preference and its direction.
        """
        comparison = self.result["col5a1_vs_col5a2"]
        self.assertEqual(comparison["preferred_null"], "composition_matched_null")
        composition = comparison["composition_matched_null"]["col5a1_expected_share"]
        length_only = comparison["length_only_null"]["col5a1_expected_share"]
        self.assertGreater(composition, length_only)
        self.assertLess(comparison["col5a1_observed_share"], composition)
        self.assertGreater(
            self.result["genes"]["COL5A1"]["gc_fraction_3utr"],
            self.result["genes"]["COL5A2"]["gc_fraction_3utr"],
        )

    def test_col5a1_is_last_of_five_on_observed_over_expected(self):
        """The metric the report must not omit: it cuts hardest against COL5A1."""
        ratio = {
            gene: self.result["genes"][gene]["observed_over_expected_3utr"]
            for gene in GENES
        }
        order = sorted(GENES, key=lambda gene: ratio[gene], reverse=True)
        self.assertEqual(order[-1], "COL5A1")
        self.assertLess(ratio["COL5A1"], ratio["COL5A2"])

    def test_col5a1_has_the_most_three_prime_utr_sites(self):
        """The finding the report rests on, asserted so a data change breaks it."""
        counts = {
            gene: self.result["genes"][gene]["sites_3utr"]["7mer-m8"] for gene in GENES
        }
        self.assertEqual(max(counts, key=counts.get), "COL5A1")
        self.assertGreater(counts["COL5A1"], counts["COL5A2"])


if __name__ == "__main__":
    unittest.main()
