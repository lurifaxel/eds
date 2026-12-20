#!/usr/bin/env python3
"""Arithmetic on PUBLISHED aggregate counts for the issue #187 anorectal appraisal.

No patient-level data are read: every input is a count printed in the cited article
(Choudhary 2022, PMID 35758859, Tables 3 and 4; Zhou 2022, Stanford, PMID 36564719, Table 2).
Standard library only. Output: JSON on stdout.

Computes (1) 2x2 contrasts with exact Fisher p, odds ratio and Woolf 95% CI, and an
uncorrected Pearson chi-square p used only to check the authors' printed p-values;
(2) the cross-study comparison of case and control hyposensitivity rates, and a z-test on the
log odds ratios; (3) approximate per-group n for a two-proportion test. Item (3) is a
planning calculation, not a result.
"""
import json
import math
from statistics import NormalDist

N = NormalDist()


def fisher_two_sided(a, b, c, d):
    """Exact two-sided Fisher p by summing hypergeometric tables no more probable than observed."""
    r1, r2, c1, n = a + b, c + d, a + c, a + b + c + d
    lo, hi = max(0, c1 - r2), min(r1, c1)

    def pmf(x):
        return math.comb(r1, x) * math.comb(r2, c1 - x) / math.comb(n, c1)

    p_obs = pmf(a)
    return min(1.0, sum(pmf(x) for x in range(lo, hi + 1) if pmf(x) <= p_obs * (1 + 1e-9)))


def chi2_p(a, b, c, d):
    n = a + b + c + d
    stat = n * (a * d - b * c) ** 2 / ((a + b) * (c + d) * (a + c) * (b + d))
    return math.erfc(math.sqrt(stat / 2))  # chi-square 1 df upper tail


def or_ci(a, b, c, d):
    o = (a * d) / (b * c)
    se = math.sqrt(1 / a + 1 / b + 1 / c + 1 / d)
    return o, o * math.exp(-1.96 * se), o * math.exp(1.96 * se), math.log(o), se


def contrast(name, pos1, n1, pos2, n2):
    a, b, c, d = pos1, n1 - pos1, pos2, n2 - pos2
    o, lo, hi, _, _ = or_ci(a, b, c, d)
    return {"contrast": name, "group1": f"{pos1}/{n1}", "group2": f"{pos2}/{n2}",
            "pct1": round(100 * pos1 / n1, 1), "pct2": round(100 * pos2 / n2, 1),
            "fisher_p": float(f"{fisher_two_sided(a, b, c, d):.2g}"),
            "chi2_p": float(f"{chi2_p(a, b, c, d):.2g}"),
            "OR": round(o, 2), "OR_95CI": [round(lo, 2), round(hi, 2)]}


def contrast_zero_safe(name, pos1, n1, pos2, n2):
    """Like contrast(), but reports OR as undefined when any cell is zero (Woolf CI needs all cells >0)."""
    a, b, c, d = pos1, n1 - pos1, pos2, n2 - pos2
    if min(a, b, c, d) > 0:
        return contrast(name, pos1, n1, pos2, n2)
    return {"contrast": name, "group1": f"{pos1}/{n1}", "group2": f"{pos2}/{n2}",
            "pct1": round(100 * pos1 / n1, 1), "pct2": round(100 * pos2 / n2, 1),
            "fisher_p": float(f"{fisher_two_sided(a, b, c, d):.2g}"),
            "chi2_p": float(f"{chi2_p(a, b, c, d):.2g}"),
            "OR": None, "OR_95CI": None, "note": "a zero cell: odds ratio and Woolf CI undefined"}


def log_or_difference(x, y):
    """z-test that two independent 2x2 tables share one odds ratio."""
    _, _, _, l1, s1 = or_ci(*x)
    _, _, _, l2, s2 = or_ci(*y)
    z = (l1 - l2) / math.hypot(s1, s2)
    return {"ratio_of_ORs": round(math.exp(l1 - l2), 2), "z": round(z, 2),
            "p_two_sided": float(f"{2 * (1 - N.cdf(abs(z))):.2g}")}


def n_per_group(p1, p2, alpha=0.05, power=0.8):
    za, zb = N.inv_cdf(1 - alpha / 2), N.inv_cdf(power)
    pbar = (p1 + p2) / 2
    num = (za * math.sqrt(2 * pbar * (1 - pbar)) + zb * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2
    return math.ceil(num / (p1 - p2) ** 2)


def detectable_prevalence(p0, n, alpha=0.05, power=0.8):
    """Smallest case prevalence above control prevalence p0 detectable with n per group (bisection)."""
    lo, hi = p0, 0.999
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if n_per_group(mid, p0, alpha, power) > n else (lo, mid)
    return round(hi, 3)


def main():
    # Rectal hyposensitivity counts as printed (35758859 Tables 3 and 4; 36564719 Table 2).
    rl_cases1, rl_n1 = 29, 67      # Royal London cohort 1
    rl_cases2, rl_n2 = 33, 72      # Princess Grace validation cohort 2
    rl_ctrl, rl_nc = 27, 134       # Royal London controls (shared by both cohorts)
    st_cases, st_n = 28, 72        # Stanford HSD/hEDS
    st_ctrl, st_nc = 26, 72        # Stanford controls
    out = {"within_study": [
        contrast("Royal London cohort 1 vs controls", rl_cases1, rl_n1, rl_ctrl, rl_nc),
        contrast("Royal London cohort 2 vs the same controls (unadjusted)", rl_cases2, rl_n2, rl_ctrl, rl_nc),
        contrast("Stanford hEDS/HSD vs controls", st_cases, st_n, st_ctrl, st_nc)]}
    out["across_study"] = [
        contrast("cases: Royal London cohort 1 vs Stanford", rl_cases1, rl_n1, st_cases, st_n),
        contrast("cases: Royal London cohort 2 vs Stanford", rl_cases2, rl_n2, st_cases, st_n),
        contrast("controls: Royal London vs Stanford", rl_ctrl, rl_nc, st_ctrl, st_nc)]
    t1 = (rl_cases1, rl_n1 - rl_cases1, rl_ctrl, rl_nc - rl_ctrl)
    t3 = (st_cases, st_n - st_cases, st_ctrl, st_nc - st_ctrl)
    out["heterogeneity_of_OR_RoyalLondon1_vs_Stanford"] = log_or_difference(t1, t3)
    # Per-threshold breakdown printed in Choudhary Tables 3 (cohort 1) and 4 (cohort 2); controls in both:
    # one abnormal threshold 13, two 6, three 8 (sum 27 = the 27 hyposensitive controls).
    c1_two, c1_three, c2_two, c2_three = 6, 16, 15, 11
    ctrl_two, ctrl_three = 6, 8
    assert c1_two + c1_three + 7 == rl_cases1 and c2_two + c2_three + 7 == rl_cases2
    assert 13 + ctrl_two + ctrl_three == rl_ctrl
    ge2_ctrl = ctrl_two + ctrl_three
    out["stanford_rule_applied_to_Royal_London_data"] = {
        "note": ("Stanford defines hyposensitivity as '2 abnormal sensory levels' (read here as at least two). "
                 "Applying that count rule to London's own per-threshold counts; the thresholds themselves "
                 "remain London's 97.5th centiles. Counts: cases = two + three abnormal thresholds."),
        "contrasts": [
            contrast(">=2 abnormal thresholds, cohort 1 vs controls", c1_two + c1_three, rl_n1, ge2_ctrl, rl_nc),
            contrast(">=2 abnormal thresholds, cohort 2 vs controls", c2_two + c2_three, rl_n2, ge2_ctrl, rl_nc),
            contrast("exactly two abnormal thresholds, cohort 2 vs controls (Table 4 row)", c2_two, rl_n2, ctrl_two, rl_nc),
            contrast("three abnormal thresholds, cohort 1 vs controls (Table 3 row)", c1_three, rl_n1, ctrl_three, rl_nc),
            contrast("three abnormal thresholds, cohort 2 vs controls (Table 4 row)", c2_three, rl_n2, ctrl_three, rl_nc)],
        "control_rate_discordance_with_Stanford_controls": {
            "London controls under >=1 rule": contrast("controls: London >=1 vs Stanford", rl_ctrl, rl_nc, st_ctrl, st_nc),
            "London controls under >=2 rule": contrast("controls: London >=2 vs Stanford", ge2_ctrl, rl_nc, st_ctrl, st_nc),
            "ratio Stanford/London control rate, >=1 rule": round((st_ctrl / st_nc) / (rl_ctrl / rl_nc), 2),
            "ratio Stanford/London control rate, >=2 rule": round((st_ctrl / st_nc) / (ge2_ctrl / rl_nc), 2)}}
    out["stanford_rule_heterogeneity_of_OR_RoyalLondon1_ge2_vs_Stanford"] = log_or_difference(
        (c1_two + c1_three, rl_n1 - c1_two - c1_three, ge2_ctrl, rl_nc - ge2_ctrl), t3)
    out["cohort_2_rectal_hypersensitivity_Table_4"] = contrast_zero_safe(
        "hypersensitivity, cohort 2 vs controls (printed p = 0.018)", 0, rl_n2, 10, rl_nc)
    out["delayed_whole_gut_transit_in_Royal_London"] = [
        contrast("cohort 1 vs controls (among those with a transit study)", 18, 51, 35, 84),
        contrast("cohort 2 vs controls (among those with a transit study)", 20, 47, 35, 84)]
    out["planning_n_per_group_80pct_power_alpha_0.05"] = {
        "20.1% vs 43.3% (the Royal London contrast)": n_per_group(0.433, 0.201),
        "20.1% vs 30%": n_per_group(0.30, 0.201),
        "36.1% vs 38.9% (the Stanford contrast)": n_per_group(0.389, 0.361),
        "note": "normal-approximation planning arithmetic, unrelated individuals assumed; not a result"}
    out["detectable_case_prevalence_80pct_power_control_20.1pct"] = {
        f"n={n} per group": detectable_prevalence(0.201, n) for n in (19, 44)}
    out["delayed_transit_n_per_group_for_35.3_vs_41.7pct"] = n_per_group(0.353, 0.417)
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
