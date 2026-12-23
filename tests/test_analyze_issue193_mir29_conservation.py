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


HUMAN_CTX = rand_seq(150, 11) + "TGGTGCTA" + rand_seq(150, 12)  # one planted 8mer among random flanks


class PrimaryMethodTests(unittest.TestCase):
    human = HUMAN_CTX

    def planted(self):
        return [s for s in c.scan_seed_sites(self.human) if s["site_type"] == "8mer" and s["utr_start_1based"] == 151][0]

    def test_identical_utr_gives_a_conserved_site(self):
        out = c.pair_site(self.human, self.planted(), self.human)
        self.assertEqual(out["category"], "conserved_site")
        self.assertEqual(out["best_flank_identity"], 1.0)
        self.assertEqual(out["ortho_site_type"], "8mer")

    def test_the_site_itself_does_not_count_towards_recognising_its_flank(self):
        # prespecification: 30 flanking nt, site excluded. Destroying the site must not lower
        # flank identity, and a site planted on random flanks must not make them recognisable.
        site = self.planted()
        no_site = self.human[:150] + "CCCCCCCC" + self.human[158:]
        out = c.pair_site(self.human, site, no_site)
        self.assertEqual(out["best_flank_identity"], 1.0)
        self.assertEqual(out["category"], "flank_found_core_lost")
        unrelated = rand_seq(len(self.human), 5)
        unrelated = unrelated[:150] + "TGGTGCTA" + unrelated[158:]
        self.assertLess(c.pair_site(self.human, site, unrelated)["best_flank_identity"], 0.8)

    def test_unrelated_utr_with_a_core_elsewhere_is_reported_as_such(self):
        site = self.planted()
        other = rand_seq(300, 21)
        other = other[:40] + "GGTGCT" + other[40:]
        out = c.pair_site(self.human, site, other)
        self.assertEqual(out["category"], "seed_match_elsewhere_flank_not_recognised")

    def test_unrelated_utr_with_no_core_is_not_found(self):
        site = self.planted()
        other = rand_seq(300, 22).replace("GGTGCT", "GGTGCC")
        self.assertEqual(c.pair_site(self.human, site, other)["category"], "not_found")

    def test_identity_threshold_is_80_percent(self):
        site = self.planted()
        ortho = list(self.human)
        for i in range(135, 150, 3):   # 5 mismatches in the 15-nt left flank = 25/30 = 0.833
            ortho[i] = "A" if ortho[i] != "A" else "C"
        out = c.pair_site(self.human, site, "".join(ortho))
        self.assertEqual(out["category"], "conserved_site")
        for i in range(135, 150):      # 15 mismatches = 15/30 = 0.5
            ortho[i] = "A" if self.human[i] != "A" else "C"
        self.assertNotEqual(c.pair_site(self.human, site, "".join(ortho))["category"], "conserved_site")

    def test_a_one_base_indel_in_a_flank_defeats_the_gapless_method(self):
        site = self.planted()
        shifted = self.human[:140] + self.human[141:]          # 1-nt deletion 10 nt upstream
        self.assertLess(c.pair_site(self.human, site, shifted)["best_flank_identity"], 1.0)
        far = self.human[:100] + self.human[104:]              # 4-nt unit deleted 50 nt upstream: flank intact
        self.assertEqual(c.pair_site(self.human, site, far)["category"], "conserved_site")

    def test_species_verdict_precedence(self):
        v = c.species_verdict
        self.assertEqual(v([{"category": "conserved_site"}, {"category": "conserved_site"}]), "present")
        self.assertEqual(v([{"category": "conserved_site"}, {"category": "not_found"}]), "present_in_some_records")
        self.assertEqual(v([{"category": "flank_found_core_lost"}]), "flank_found_core_lost")
        self.assertEqual(v([{"category": "seed_match_elsewhere_flank_not_recognised"}]),
                         "seed_match_elsewhere_flank_not_recognised")
        self.assertEqual(v([{"category": "not_found"}]), "not_found")

    def test_composition_shuffle_preserves_composition_and_is_seeded(self):
        a = c.composition_shuffle("GGTGCTAACCGT", random.Random(5))
        b = c.composition_shuffle("GGTGCTAACCGT", random.Random(5))
        self.assertEqual(a, b)
        self.assertEqual(sorted(a), sorted("GGTGCTAACCGT"))


def pos(human, site):
    return {f"{x['site_type']}@{x['utr_start_1based']}": x for x in c.scan_seed_sites(human)}


class CooptimalAlignmentTests(unittest.TestCase):
    h = HUMAN_CTX

    def run_pair(self, ortho):
        sites = [s for s in c.scan_seed_sites(self.h) if s["site_type"] == "8mer"]
        return c.analyse_pair(self.h, sites, ortho, background=False)["per_site"]["8mer@151"]

    def test_scores_of_identical_sequences_are_all_matches(self):
        best = c.affine_best("ACGTACGT", "ACGTACGT")
        self.assertEqual(c.optimum(best)[0], 8 * c.MATCH)

    def test_extra_orthologue_sequence_after_the_site_costs_nothing(self):
        out = self.run_pair(self.h + rand_seq(90, 77))
        self.assertEqual((out["category"], out["deficit"]), ("core_conserved", 0))
        out = self.run_pair(rand_seq(90, 78) + self.h)   # and before it: a leading free gap is not needed
        self.assertEqual((out["category"], out["deficit"]), ("core_conserved", 0))

    def test_scoring_constants_are_the_documented_ones(self):
        self.assertEqual((c.MATCH, c.MISMATCH, c.GAP_OPEN, c.GAP_EXT, c.COOPTIMAL_TOLERANCE), (2, -3, -8, -1, 0))

    def test_mismatch_and_gap_scoring_are_applied(self):
        # literal numbers on purpose, so that changing a constant cannot pass silently
        self.assertEqual(c.optimum(c.affine_best("ACGT", "ACGA"))[0], 3 * 2 - 3)
        a = "ACGTACGTACGT" * 3
        b = a[:18] + "TT" + a[18:]          # a 2-nt insertion: open -8, extend -1
        self.assertEqual(c.optimum(c.affine_best(a, b))[0], len(a) * 2 - 8 - 1)

    def test_a_core_is_conserved_even_when_the_orthologue_ends_before_the_human_utr_does(self):
        # needs the free trailing gap on the suffix side: the unaligned human tail must cost nothing
        out = self.run_pair(self.h[:220])
        self.assertEqual((out["category"], out["deficit"]), ("core_conserved", 0))

    def test_masked_bases_score_zero_against_anything(self):
        self.assertEqual(c.optimum(c.affine_best("ACNNGT", "ACGGGT"))[0], 4 * c.MATCH)

    def test_identical_utr_is_conserved_with_zero_deficit_even_when_the_core_is_masked(self):
        out = self.run_pair(self.h)
        self.assertEqual((out["category"], out["deficit"], out["masked_deficit"]), ("core_conserved", 0, 0))
        self.assertTrue(out["class_retained_at_any_placement"])

    def test_deletion_far_beyond_a_narrow_band_is_still_found(self):
        # offset 300 nt: the previous banded implementation (band 250) lost these
        left, right = rand_seq(400, 31), rand_seq(150, 32)
        human = rand_seq(300, 33) + left + "TGGTGCTA" + right
        ortho = left + "TGGTGCTA" + right
        site = [s for s in c.scan_seed_sites(human) if s["utr_start_1based"] == 701][0]
        out = c.analyse_pair(human, [site], ortho, background=False)["per_site"]["8mer@701"]
        self.assertEqual((out["category"], out["deficit"]), ("core_conserved", 0))

    def test_repeat_unit_deleted_beside_the_core_is_conserved_not_a_gap(self):
        # human carries two ATCT units after the 8mer, the orthologue one: a single traceback may
        # put the gap inside the core; the co-optimality rule must not
        left, right = rand_seq(120, 41), rand_seq(120, 42)
        human = left + "TGGTGCTA" + "ATCTATCT" + right
        ortho = left + "TGGTGCTA" + "ATCT" + right
        site = [s for s in c.scan_seed_sites(human) if s["utr_start_1based"] == 121][0]
        out = c.analyse_pair(human, [site], ortho, background=False)["per_site"]["8mer@121"]
        self.assertEqual((out["category"], out["deficit"]), ("core_conserved", 0))
        self.assertTrue(out["class_retained_at_any_placement"])

    def test_masked_deficit_is_computed_on_the_masked_sequence(self):
        # with the core masked the human side scores 0 on those bases, so the masked deficit differs
        # from the unmasked one; here 505 versus 515 (pinned by direct computation)
        ortho = self.h.replace("TGGTGCTA", "TGCTGCCA") + "GGTGCT" + rand_seq(60, 51)
        out = self.run_pair(ortho)
        self.assertGreater(out["masked_deficit"], out["deficit"])

    def test_a_core_changed_in_the_orthologue_is_not_conserved(self):
        out = self.run_pair(self.h.replace("TGGTGCTA", "TGCTGCCA"))
        self.assertEqual(out["category"], "no_core_in_orthologue_utr")

    def test_a_core_present_elsewhere_but_not_aligned_is_suboptimal_not_conserved(self):
        ortho = self.h.replace("TGGTGCTA", "TGCTGCCA") + "GGTGCT" + rand_seq(60, 51)
        out = self.run_pair(ortho)
        self.assertEqual(out["category"], "core_suboptimal")
        self.assertGreater(out["deficit"], 0)

    def test_class_change_is_reported(self):
        out = self.run_pair(self.h.replace("TGGTGCTA", "CGGTGCTC"))
        self.assertEqual(out["category"], "core_conserved")
        self.assertFalse(out["class_retained_at_any_placement"])
        self.assertEqual(out["classes_at_cooptimal_placements"], ["6mer"])

    def test_a_truncated_orthologue_cannot_speak_to_the_site(self):
        out = self.run_pair(self.h[:140])
        self.assertEqual(out["category"], "orthologue_utr_ends_before_site")

    def test_an_unrelated_orthologue_does_not_conserve_the_core(self):
        other = rand_seq(len(self.h), 61).replace("GGTGCT", "GGTGCC")
        self.assertNotEqual(self.run_pair(other)["category"], "core_conserved")


class BackgroundTests(unittest.TestCase):
    def test_background_of_identical_sequences_is_one(self):
        s = rand_seq(150, 3)
        out = c.analyse_pair(s, [], s)["background_6mer_cooptimal"]
        self.assertEqual(out["all"]["fraction"], 1.0)
        self.assertEqual(out["all"]["windows"], len(s) - 5)

    def test_background_counts_only_cooptimal_placements_not_any_identical_6mer(self):
        human = rand_seq(100, 9) + "AAAAAA" + rand_seq(44, 10) + "CCCCCC" + rand_seq(50, 11)
        ortho = human[:100] + "TTTTTT" + human[106:144] + "AAAAAA" + human[150:]
        out = c.analyse_pair(human, [], ortho)["background_6mer_cooptimal"]["all"]
        # 22 of the 201 windows overlap a mutated block; the AAAAAA window exists in the orthologue, at the
        # wrong place, and must not be counted
        self.assertEqual((out["windows"], out["cooptimal_identical"]), (201, 179))

    def test_pinned_prespecified_parameters(self):
        self.assertEqual((c.FLANK, c.MIN_IDENTITY, c.KEEP_PREFIXES, c.SEED_CORE), (15, 0.8, ("NM_", "XM_"), "GGTGCT"))

    def test_background_of_unrelated_sequences_is_low(self):
        out = c.analyse_pair(rand_seq(300, 3), [], rand_seq(300, 4))["background_6mer_cooptimal"]
        self.assertLess(out["all"]["fraction"], 0.3)

    def test_gc_matched_windows_are_a_subset_with_four_gc(self):
        s = rand_seq(150, 8)
        out = c.analyse_pair(s, [], s)["background_6mer_cooptimal"]
        n_gc4 = sum(sum(ch in "GC" for ch in s[i:i + 6]) == 4 for i in range(len(s) - 5))
        self.assertEqual(out["gc_matched"]["windows"], n_gc4)

    def test_binomial_tail_known_values(self):
        self.assertAlmostEqual(c.binomial_tail(0, 5, 0.3), 1.0)
        self.assertAlmostEqual(c.binomial_tail(5, 5, 0.5), 1 / 32)
        self.assertAlmostEqual(c.binomial_tail(1, 2, 0.5), 0.75)

    def test_site_level_summary_counts_truncated_sites_as_not_evaluable(self):
        ps = {"a": {"category": "core_conserved"}, "b": {"category": "core_conserved"},
              "c": {"category": "core_suboptimal"}, "d": {"category": "orthologue_utr_ends_before_site"}}
        out = c.site_level_summary(ps, 0.2)
        self.assertEqual((out["evaluable"], out["core_conserved"], out["core_not_conserved"],
                          out["orthologue_utr_ends_before_site"]), (3, 2, 1, 1))
        self.assertAlmostEqual(out["p_binomial_tail"], round(c.binomial_tail(2, 3, 0.2), 4))


if __name__ == "__main__":
    unittest.main()
