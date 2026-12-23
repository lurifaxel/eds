"""Offline checks for the issue 193 conservation analysis, with synthetic records only."""

import random
import unittest

from scripts import analyze_issue193_mir29_conservation as c


def rand_seq(n, seed):
    rng = random.Random(seed)
    return "".join(rng.choice("ACGT") for _ in range(n))


def genbank(seq, cds_line="1..30", extra_features="", accession="NM_000001.1", organism="Mus musculus"):
    body = "\n".join(f"{i + 1:>9} {seq[i:i + 60].lower()}" for i in range(0, len(seq), 60))
    cds = f"     CDS             {cds_line}\n" if cds_line else ""
    return (
        f"LOCUS       {accession}   {len(seq)} bp    mRNA    linear   ROD 01-JAN-2026\n"
        f"DEFINITION  Mus musculus collagen type V alpha 1 chain (Col5a1), mRNA.\n"
        f"VERSION     {accession}\n"
        f"  ORGANISM  {organism}\n"
        f"FEATURES             Location/Qualifiers\n"
        f"     gene            1..{len(seq)}\n"
        f'                     /gene="Col5a1"\n'
        f"{cds}{extra_features}ORIGIN\n{body}\n//\n"
    )


CDS = "ATG" + "GCT" * 8 + "TAA"                      # 30 nt
UTR = "CCATTGGTGCTACCGATTACCGGATTCAAGGTCCATTGACCGGA"    # contains TGGTGCTA (an 8mer)


class ParseTests(unittest.TestCase):
    def test_simple_cds_gives_the_utr(self):
        rec = c.parse_species_record(genbank(CDS + UTR))
        self.assertTrue(rec["parsed"])
        self.assertEqual(rec["utr3"], UTR)
        self.assertEqual((rec["cds_start_1based"], rec["cds_end_1based"]), (1, 30))
        self.assertTrue(rec["cds_starts_ATG"] and rec["cds_ends_stop"] and rec["cds_multiple_of_3"])

    def test_record_without_a_cds_feature_is_unparsed_not_guessed(self):
        rec = c.parse_species_record(genbank(CDS + UTR, cds_line=""))
        self.assertFalse(rec["parsed"])
        self.assertIn("0 CDS features", rec["reason"])
        self.assertNotIn("utr3", rec)

    def test_join_cds_is_unparsed(self):
        rec = c.parse_species_record(genbank(CDS + UTR, cds_line="join(1..10,12..30)"))
        self.assertFalse(rec["parsed"])

    def test_partial_and_complement_cds_are_unparsed(self):
        for line in ("<1..30", "1..>30", "complement(1..30)"):
            self.assertFalse(c.parse_species_record(genbank(CDS + UTR, cds_line=line))["parsed"], line)

    def test_two_cds_features_are_unparsed(self):
        two = genbank(CDS + UTR, extra_features="     CDS             5..20\n")
        rec = c.parse_species_record(two)
        self.assertFalse(rec["parsed"])
        self.assertIn("2 CDS features", rec["reason"])

    def test_length_mismatch_is_unparsed(self):
        text = genbank(CDS + UTR).replace(f"{len(CDS + UTR)} bp", "999 bp")
        self.assertFalse(c.parse_species_record(text)["parsed"])


class PrimaryMethodTests(unittest.TestCase):
    human = "GATTACAGATTACAGATTACA" + "CCATTGGTGCTACCGATT" + "ACCGGATTCAAGGTCCATTGACCGGA"

    def sites(self):
        return c.scan_seed_sites(self.human)

    def test_identical_utr_gives_a_conserved_site(self):
        site = self.sites()[0]
        out = c.pair_site(self.human, site, self.human)
        self.assertEqual(out["category"], "conserved_site")
        self.assertEqual(out["best_window_identity"], 1.0)

    def test_unrelated_utr_is_not_recognised(self):
        site = self.sites()[0]
        other = rand_seq(len(self.human), 1)
        self.assertIn(c.pair_site(self.human, site, other)["category"],
                      ("flank_not_recognised", "flank_found_core_lost"))

    def test_mutated_core_with_intact_flank_is_core_lost(self):
        site = self.sites()[0]
        mutated = self.human.replace("GGTGCT", "GCTGCC")
        self.assertEqual(c.pair_site(self.human, site, mutated)["category"], "flank_found_core_lost")

    def test_a_gap_in_the_flank_defeats_the_gapless_method(self):
        # the documented weakness that motivated the post-hoc secondary
        site = self.sites()[0]
        with_indel = self.human[:8] + self.human[11:]  # three bases deleted upstream
        self.assertEqual(c.pair_site(self.human, site, with_indel)["category"], "conserved_site")
        with_indel2 = self.human[:30] + "AGAGAGAGAG" + self.human[30:]  # inserted inside the right flank
        self.assertNotEqual(c.pair_site(self.human, site, with_indel2)["best_window_identity"], 1.0)

    def test_species_verdict_precedence(self):
        v = c.species_verdict
        self.assertEqual(v([{"category": "conserved_site"}, {"category": "conserved_site"}]), "present")
        self.assertEqual(v([{"category": "conserved_site"}, {"category": "flank_not_recognised"}]), "present_in_some_records")
        self.assertEqual(v([{"category": "flank_found_core_lost"}]), "flank_found_core_lost")
        self.assertEqual(v([{"category": "flank_not_recognised"}]), "not_found")

    def test_composition_shuffle_preserves_composition_and_is_seeded(self):
        a = c.composition_shuffle("GGTGCTAACCGT", random.Random(5))
        b = c.composition_shuffle("GGTGCTAACCGT", random.Random(5))
        self.assertEqual(a, b)
        self.assertEqual(sorted(a), sorted("GGTGCTAACCGT"))


BASE_SEQ = rand_seq(400, 7)


class AlignmentTests(unittest.TestCase):
    base = BASE_SEQ

    def test_identical_sequences_map_to_themselves(self):
        mapping = c.banded_alignment_map(self.base, self.base)
        self.assertEqual(mapping, list(range(len(self.base))))

    def test_a_deletion_shifts_the_downstream_mapping(self):
        ortho = self.base[:150] + self.base[160:]  # delete 10 nt after position 150
        mapping = c.banded_alignment_map(self.base, ortho)
        self.assertEqual(mapping[100], 100)
        self.assertEqual(mapping[300], 290)
        self.assertTrue(all(m is None for m in mapping[150:160]) or mapping[155] is None)

    def test_a_truncated_orthologue_leaves_the_tail_unmapped(self):
        mapping = c.banded_alignment_map(self.base, self.base[:250])
        self.assertEqual(mapping[200], 200)
        self.assertIsNone(mapping[350])

    def test_posthoc_site_conserved_changed_and_beyond_the_end(self):
        human = "ACGTACGTAC" + "TGGTGCTA" + "GATTCGATCGGATTACG" * 3
        site = c.scan_seed_sites(human)[0]
        mp = c.banded_alignment_map(human, human)
        out = c.posthoc_site(human, site, human, mp)
        self.assertEqual((out["category"], out["ortho_site_type"], out["class_retained"]), ("core_conserved", "8mer", True))
        changed = human.replace("GGTGCT", "GCTGCC")
        out = c.posthoc_site(human, site, changed, c.banded_alignment_map(human, changed))
        self.assertEqual(out["category"], "core_changed")
        short = human[:14]
        out = c.posthoc_site(human, site, short, c.banded_alignment_map(human, short))
        self.assertEqual(out["category"], "orthologue_utr_ends_before_site")

    def test_a_negative_control_unrelated_utr_does_not_conserve_the_core(self):
        human = self.base[:100] + "TGGTGCTA" + self.base[100:200]
        other = rand_seq(len(human), 99)
        site = c.scan_seed_sites(human)
        site = [s for s in site if s["utr_start_1based"] == 101][0]
        out = c.posthoc_site(human, site, other, c.banded_alignment_map(human, other))
        self.assertNotEqual(out["category"], "core_conserved")


class BackgroundTests(unittest.TestCase):
    def test_baseline_of_identical_sequences_is_one(self):
        s = rand_seq(120, 3)
        out = c.baseline_core_identity(s, s, list(range(len(s))))
        self.assertEqual(out["fraction_identical"], 1.0)
        self.assertEqual(out["windows_compared"], len(s) - 5)

    def test_baseline_of_unrelated_sequences_is_low(self):
        a, b = rand_seq(400, 3), rand_seq(400, 4)
        out = c.baseline_core_identity(a, b, list(range(400)))
        self.assertLess(out["fraction_identical"], 0.05)

    def test_binomial_tail_known_values(self):
        self.assertAlmostEqual(c.binomial_tail(0, 5, 0.3), 1.0)
        self.assertAlmostEqual(c.binomial_tail(5, 5, 0.5), 1 / 32)
        self.assertAlmostEqual(c.binomial_tail(1, 2, 0.5), 0.75)

    def test_conservative_test_is_never_smaller_than_the_aligned_only_test(self):
        ps = {"a": {"category": "core_conserved"}, "b": {"category": "core_conserved"},
              "c": {"category": "core_in_alignment_gap"}, "d": {"category": "orthologue_utr_ends_before_site"}}
        out = c.site_level_summary(ps, 0.2)
        self.assertEqual((out["evaluable"], out["core_conserved"], out["core_unaligned_or_split"],
                          out["orthologue_utr_ends_before_site"]), (3, 2, 1, 1))
        self.assertGreaterEqual(out["p_conservative_unaligned_counted_as_not_conserved"],
                                out["p_conserved_given_aligned_only"])


if __name__ == "__main__":
    unittest.main()
