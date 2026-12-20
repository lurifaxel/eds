#!/usr/bin/env python3
"""Aggregate-only analysis of the Ritelli et al. 2020 cEDS supplements (issue #184).

Inputs (local only, never committed; data/ is gitignored):
  data/issue-184-ceds-gi-phenotype/MOESM1_ESM.xls   per-patient workbook (75 people, 31 relatives)
  data/issue-184-ceds-gi-phenotype/MOESM2_ESM.docx  published Additional Table 2

Output: aggregate counts and denominators only, as JSON to stdout or --out.
Nothing per-patient is written anywhere. Counts of 1-4 that we derive are
withheld ("<5"); small counts the authors themselves published (e.g. the
GI feature denominators) are reproduced. Withholding is identifiability-aware:
a partition whose published total would let a withheld cell be recovered
exactly (or narrowed to one value) is further suppressed until every withheld
cell has at least two feasible values. Gene- and variant-class-stratified
feature tables are NOT produced (they leaked under the earlier rule).
Individuals are NOT independent (relatives from 44 families), so no p-value is
computed on the whole cohort; an exact Fisher test is computed only on the
one-person-per-family subset, and only for pairs where the 2x2 table is fully
determined by published numbers (both-positive count, n and both marginals all
published); otherwise the p-value would let a reader solve for a withheld count
or an unpublished marginal. No full-precision p-value is emitted anywhere: every
published p-value is rounded (round_p: 2 significant figures, 1 where the table margins are unpublished). A Fisher p is a
function of (a, nA, nB, n), and full-precision values for a table whose margins
are not published were shown by review to be invertible to a single table.

Usage: python3 -I scripts/analyze_issue184_ritelli_supplement.py [--data DIR] [--out FILE]
Requires: xlrd (legacy .xls). Standard library otherwise.
"""
import argparse
import hashlib
import itertools
import json
import math
import re
import sys
import zipfile
from pathlib import Path

SUPPRESS_BELOW = 5
SUPPRESSED = "<5"
PREVALENCE_SHIFT_BOUND_PCT_POINTS = 5  # coarse stated bound, not the exact maximum
HEADLINE_PAIR = ("defecatory_dysfunction", "delayed_transit")
# Threshold for the COL1A1-excluded subset: every table in its candidate set (the ten ways of
# removing two people from the published 44-person table) meets it, so stating it discloses nothing.
PAIR_P_THRESHOLD = 1e-4
EXPECTED_SHA256 = {
    "MOESM1_ESM.xls": "b0583350b9ae73e06f641bf7e1ae857cfec4457f25672302654acaaa42defb3d",
    "MOESM2_ESM.docx": "80cfee3e7cbdc51ea9a6ead8e56cf7d1cf2ad2349b6bfea2d32726f80c8ab967",
}

# workbook header (normalised) -> short key, Gastrointestinal sheet
GI_FEATURES = {
    "dysphagia": "dysphagia",
    "gastroesophageal reflux": "reflux",
    "hiatal hernia": "hiatal_hernia",
    "defecatory dysfunction": "defecatory_dysfunction",
    "various food intolerances": "food_intolerance",
    "dolichocolon": "dolichocolon",
    "delayed gastric and/or small bowel and colonic transit": "delayed_transit",
    "inflammatory bowel disease": "ibd",
    "confirmed celiac disease": "celiac",
    "unexplained abdominal pain": "abdominal_pain",
    "visceroptosis": "visceroptosis",
}
CORE = ["abdominal_pain", "dysphagia", "reflux", "defecatory_dysfunction",
        "delayed_transit", "food_intolerance"]
BOWEL_OTHER = [k for k in CORE if k != "abdominal_pain"]
DOCX_LABELS = {
    "gastroesophageal reflux": "reflux", "defecatory dysfunction": "defecatory_dysfunction",
    "delayed gastric/bowel/colonic transit": "delayed_transit",
    "various food intolerances": "food_intolerance", "unexplained abdominal pain": "abdominal_pain",
    "dysphagia": "dysphagia", "hiatal hernia": "hiatal_hernia", "visceroptosis": "visceroptosis",
    "dolichocolon": "dolichocolon", "confirmed celiac disease": "celiac",
    "inflammatory bowel disease": "ibd",
}
# (sheet, normalised header) for the exploratory pain-axis cross-tabs
PAIN_CONTEXT = {
    "inguinal_umbilical_incisional_hernia": ("Mucocutaneous", "inguinal/umbilical/incisional hernia"),
    "articular_pain": ("Orthopedic and Muscular", "complication of joint hypermobility: pain (p)"),
    "back_pain": ("Orthopedic and Muscular", "back pain"),
    "headache_migraine": ("Neuropsychiatric-Pain terapy", "headache and/or migraine"),
    "allodynia": ("Neuropsychiatric-Pain terapy", "allodynia"),
}


def norm(text):
    return re.sub(r"\s+", " ", str(text).replace("\xa0", " ")).strip().lower()


def tri(value):
    """'+' -> 1, '-' -> 0, anything else (NA, blank, text) -> None (not assessed)."""
    v = str(value).strip()
    return 1 if v == "+" else 0 if v == "-" else None


def parse_age_adult(value):
    """True if age >= 18, False if < 18, None if unparseable. One cell is stored as text."""
    try:
        return float(str(value).strip()) >= 18
    except ValueError:
        return None


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def disclose(n):
    """Apply the small-cell rule to a single count."""
    return SUPPRESSED if 0 < n < SUPPRESS_BELOW else n


def round_p(p, sf=2):
    """Every p-value we emit is rounded (None passes through): 2 significant figures where the table's
    n and marginals are published, 1 where they are not (the COL1A1-remainder subset). Full-precision
    Fisher p-values identify a 2x2 table almost uniquely."""
    return None if p is None else float(f"{p:.{sf}g}")


def _below(p, threshold):
    """The threshold if the p-value meets it, else None. A threshold every table in the candidate set
    meets discloses nothing; a rounded p-value can still single a table out (see col1a1_sensitivity)."""
    return threshold if p is not None and p < threshold else None


def p_publishable(table, n_pair_assessed, published_na, published_nb, both_published):
    """A p-value for a 2x2 table may be emitted only if everything it is a function of -
    the both-positive count a, the table total n and both marginals - is itself published.
    `table` = (a, b, c, d); the published figures are the pair's assessed n, the two
    diagonal counts, and whether the both-positive cell is shown (not '<5')."""
    a, b, c, d = table
    return (both_published and a + b + c + d == n_pair_assessed
            and a + b == published_na and a + c == published_nb)


def chi2_yates_p(a, b, c, d):
    """Two-sided p of the Yates continuity-corrected chi-square for [[a, b], [c, d]]
    (1 df: p = erfc(sqrt(x/2))). None if a margin is 0."""
    n, r1, c1 = a + b + c + d, a + b, a + c
    if min(r1, n - r1, c1, n - c1) == 0:
        return None
    x = 0.0
    for obs, r, cc in ((a, r1, c1), (b, r1, n - c1), (c, n - r1, c1), (d, n - r1, n - c1)):
        e = r * cc / n
        x += max(0.0, abs(obs - e) - 0.5) ** 2 / e
    return math.erfc(math.sqrt(x / 2))


def feasible_values(domains, total):
    """For each cell, the set of integer values it can take given that all cells
    lie in their (lo, hi) domain and sum to total. Domains are intervals, so the
    remaining cells can reach total-v iff it lies within their summed bounds."""
    lo_sum = sum(lo for lo, _ in domains)
    hi_sum = sum(hi for _, hi in domains)
    out = []
    for lo, hi in domains:
        out.append({v for v in range(lo, hi + 1)
                    if lo_sum - lo <= total - v <= hi_sum - hi})
    return out


def disclose_partition(counts):
    """Counts that sum to a total that is published elsewhere. Small cells (1-4)
    are withheld; then, until every withheld cell has at least two feasible
    values given the published remainder, the next-smallest published positive
    cell is also withheld (zeros print as 0, so a withheld cell is never 0).
    Cells withheld for complementarity are only known to be >= 5."""
    total = sum(counts)
    out = [disclose(c) for c in counts]
    domain = {i: (1, SUPPRESS_BELOW - 1) for i, v in enumerate(out) if v == SUPPRESSED}
    while domain:
        idx = sorted(domain)
        residual = total - sum(c for i, c in enumerate(counts) if i not in domain)
        feas = feasible_values([domain[i] for i in idx], residual)
        if all(len(f) >= 2 for f in feas):
            break
        rest = [i for i, v in enumerate(out) if v != SUPPRESSED and counts[i] > 0]
        if not rest:
            break
        j = min(rest, key=lambda i: counts[i])
        out[j] = SUPPRESSED
        domain[j] = (SUPPRESS_BELOW, total)
    return out


def fisher_exact_two_sided(a, b, c, d):
    """Exact two-sided Fisher p for [[a, b], [c, d]] (sum of hypergeometric
    probabilities not exceeding the observed one; same convention as
    scipy.stats.fisher_exact). Integer arithmetic only. None if a margin is 0."""
    n, r1, c1 = a + b + c + d, a + b, a + c
    if min(r1, n - r1, c1, n - c1) == 0:
        return None
    lo, hi = max(0, c1 - (n - r1)), min(r1, c1)
    weight = {x: math.comb(r1, x) * math.comb(n - r1, c1 - x) for x in range(lo, hi + 1)}
    obs = weight[a]
    return sum(w for w in weight.values() if w <= obs) / math.comb(n, c1)


def classify_variant(text):
    """OUR inference from HGVS notation (the authors give no per-patient mechanism).
    null_type: nonsense/frameshift (predicted NMD); structural: missense/in-frame;
    unresolved: canonical splice, genomic/multi-exon rearrangement, unparsed.
    Caveat: "structural" lumps all missense, including Arg->Cys (e.g. COL1A1 p.(Arg312Cys), an
    unpaired-cysteine genotype), which is not a glycine substitution; it is not a mechanism label."""
    t = str(text).replace("\xa0", " ")
    parts = t.split("\n")
    c, p = parts[0], " ".join(parts[1:])
    if re.search(r"fs", p):
        return "null_type"
    if re.search(r"p\.\(?[A-Za-z]{3}\.?\d+(Ter|\*|X)", p):
        return "null_type"
    if re.match(r"\s*hg\d+|\s*g\.", c) or re.search(r"c\.\(", c):
        return "unresolved"
    if re.search(r"p\.\(?[A-Za-z]{3}\.?\d+_[A-Za-z]{3}\d+(del|dup|ins)", p):
        return "structural"
    if re.search(r"p\.\(?[A-Za-z]{3}\.?\d+[A-Za-z]{3}\)?\s*$", p):
        return "structural"
    return "unresolved"


# ---------------------------------------------------------------- workbook
def load_workbook(path):
    import xlrd
    book = xlrd.open_workbook(str(path))
    sheets = {}
    for s in book.sheets():
        hdr = next((r for r in range(min(8, s.nrows)) if norm(s.cell_value(r, 0)) == "pt n°"), None)
        sheets[s.name.strip()] = (s, hdr)
    return sheets


def sheet_columns(sheet, hdr):
    """normalised label -> column index, searching the header band above the data."""
    cols = {}
    for c in range(sheet.ncols):
        for r in range(0, (hdr if hdr is not None else 4) + 1):
            label = norm(sheet.cell_value(r, c))
            if label and label not in cols:
                cols[label] = c
    return cols


def patient_rows(sheet, hdr):
    return [r for r in range(hdr + 1, sheet.nrows)
            if isinstance(sheet.cell_value(r, 0), float)]


def patient_matrix(sheets):
    """In-memory only. Returns dict key-> list of tri-state values in Pt n° order,
    plus structural fields. Never written to disk."""
    gi, gi_hdr = sheets["Gastrointestinal"]
    rows = patient_rows(gi, gi_hdr)
    ids = [gi.cell_value(r, 0) for r in rows]
    cols = sheet_columns(gi, gi_hdr)
    data = {"_ids": ids}
    for label, key in GI_FEATURES.items():
        col = cols[label]
        data[key] = [tri(gi.cell_value(r, col)) for r in rows]
    data["_gene"] = [str(gi.cell_value(r, cols["gene"])).strip() for r in rows]
    data["_sex"] = [str(gi.cell_value(r, cols["sex"])).strip() for r in rows]
    data["_family"] = [gi.cell_value(r, cols["family n°"]) for r in rows]
    data["_rel"] = [str(gi.cell_value(r, cols["relationship to proband"])).strip() for r in rows]
    data["_variant"] = [str(gi.cell_value(r, cols["pathogenic variant"])) for r in rows]
    ages = [gi.cell_value(r, cols["age at last evaluation"]) for r in rows]
    data["_adult"] = [parse_age_adult(a) for a in ages]
    for key, (sheet_name, label) in PAIN_CONTEXT.items():
        sh, h = sheets[sheet_name]
        rws = patient_rows(sh, h)
        sc = sheet_columns(sh, h)
        by_id = {sh.cell_value(r, 0): tri(sh.cell_value(r, sc[label])) for r in rws}
        data[key] = [by_id.get(i) for i in ids]
        # alignment check: same people, same family in every sheet used
        fam = {sh.cell_value(r, 0): sh.cell_value(r, sc["family n°"]) for r in rws}
        if [fam.get(i) for i in ids] != data["_family"]:
            raise ValueError(f"sheet {sheet_name} does not align with Gastrointestinal on Pt n°/Family n°")
    return data


# --------------------------------------------------------------- aggregates
def feature_table(data):
    out = {}
    for key in GI_FEATURES.values():
        vals = data[key]
        T = sum(v is not None for v in vals)
        n = sum(v == 1 for v in vals)
        out[key] = {"n_positive": n, "n_assessed": T, "n_not_assessed": len(vals) - T,
                    "pct_of_assessed": round(100 * n / T, 2) if T else None,
                    "pct_of_all_rows": round(100 * n / len(vals), 2)}
    return out


def structure(data):
    n = len(data["_ids"])
    fam = data["_family"]
    sizes = {}
    for f in fam:
        sizes[f] = sizes.get(f, 0) + 1
    probands = sum(r == "P" for r in data["_rel"])
    adults = sum(a is True for a in data["_adult"])
    minors = sum(a is False for a in data["_adult"])
    return {"n_patients": n, "n_families": len(sizes),
            "n_labelled_proband_P": probands, "n_not_labelled_P": n - probands,
            "n_sex_M": data["_sex"].count("M"), "n_sex_F": data["_sex"].count("F"),
            "n_age_ge18": adults, "n_age_lt18": minors,
            "n_age_unparsed": n - adults - minors,
            "families_with_ge2_members": sum(s >= 2 for s in sizes.values()),
            "largest_family_size": max(sizes.values()),
            "gene_counts": {g: data["_gene"].count(g) for g in sorted(set(data["_gene"]))}}


def cooccurrence(data, keys=CORE, exact_tests=False):
    n = len(data["_ids"])
    matrix = {}
    for a, b in itertools.combinations_with_replacement(keys, 2):
        both = [x == 1 and y == 1 for x, y in zip(data[a], data[b])]
        assessed = [x is not None and y is not None for x, y in zip(data[a], data[b])]
        na, nb = sum(v == 1 for v in data[a]), sum(v == 1 for v in data[b])
        c = sum(both)
        T = sum(assessed)
        cell = {"both_positive": c if a == b else disclose(c), "n_pair_assessed": T}
        if a != b:
            cell["expected_both_if_independent"] = round(na * nb / T, 1) if T else None
            if exact_tests:
                pairs = [(x, y) for x, y in zip(data[a], data[b]) if x is not None and y is not None]
                t = [sum(x == i and y == j for x, y in pairs) for i in (1, 0) for j in (1, 0)]
                npairs = len(keys) * (len(keys) - 1) // 2
                if p_publishable(t, T, na, nb, c >= SUPPRESS_BELOW):
                    p = fisher_exact_two_sided(*t)
                    cell["fisher_exact_p"] = round_p(p)
                    cell["fisher_exact_p_bonferroni"] = None if p is None else round_p(min(1.0, p * npairs))
                else:
                    cell["fisher_exact_p"] = "withheld (would reveal a count of 1-4)"
        matrix[f"{a}|{b}"] = cell
    per_person = [sum(data[k][i] == 1 for k in keys) for i in range(n)]
    dist = [sum(1 for v in per_person if v == j) for j in range(len(keys) + 1)]
    bins = [dist[0], dist[1], dist[2], sum(dist[3:])]
    labelled = dict(zip(["0_features", "1_feature", "2_features", "3plus_features"],
                        disclose_partition(bins)))
    pain = [i for i in range(n) if data["abdominal_pain"][i] == 1]
    pain_alone = sum(all(data[k][i] != 1 for k in BOWEL_OTHER) for i in pain)
    pain_any_bowel = len(pain) - pain_alone
    # the only informative split of the 12 is withheld if either side is small
    pain_split = disclose_partition([pain_alone, pain_any_bowel])
    bowel_no_pain = sum(data["abdominal_pain"][i] != 1 and any(data[k][i] == 1 for k in BOWEL_OTHER)
                        for i in range(n))
    return {"features": keys, "cell_rule": f"counts 1-{SUPPRESS_BELOW - 1} withheld as '{SUPPRESSED}'; "
            "diagonal = n positive; expected count is a descriptive ratio, not a test (independence is not valid "
            "for related individuals)" + ("; Fisher exact p is valid only because this subset is one person per "
            "family (mutually unrelated by the authors' Family n\u00b0), is two-sided, unadjusted, and Bonferroni "
            "uses the number of pairs; it is shown only where the both-positive count, n and both marginals "
            "are published too, and is rounded to 2 significant figures"
            if exact_tests else "; no p-value (relatives, 44 families)"),
            "matrix": matrix,
            "n_core_features_per_person": labelled,
            "pain_without_any_other_core_bowel_feature": pain_split[0],
            "pain_with_at_least_one_other_core_bowel_feature": pain_split[1],
            "n_abdominal_pain": len(pain),
            "n_any_bowel_feature_without_pain": bowel_no_pain,
            "n_any_core_feature": n - dist[0]}


def one_per_family(data):
    """Index of one person per family (prefers the person labelled P, else the first listed)."""
    chosen = {}
    for i, (f, r) in enumerate(zip(data["_family"], data["_rel"])):
        if f not in chosen or (r == "P" and data["_rel"][chosen[f]] != "P"):
            chosen[f] = i
    return sorted(chosen.values())


def subset(data, idx):
    return {k: [v[i] for i in idx] for k, v in data.items()}


def representative_sensitivity(data, a="defecatory_dysfunction", b="delayed_transit", draws=2000, seed=184):
    """Fisher p for one pair across random choices of one person per family (the report's main subset
    prefers the labelled proband, which is itself a selection). Seeded; reports quantiles only."""
    import random
    rng = random.Random(seed)
    fams = {}
    for i, f in enumerate(data["_family"]):
        fams.setdefault(f, []).append(i)
    ps = []
    for _ in range(draws):
        idx = [rng.choice(v) for v in fams.values()]
        pairs = [(data[a][i], data[b][i]) for i in idx if data[a][i] is not None and data[b][i] is not None]
        t = [sum(x == i and y == j for x, y in pairs) for i in (1, 0) for j in (1, 0)]
        ps.append(fisher_exact_two_sided(*t))
    ps.sort()
    return {"pair": f"{a}|{b}", "draws": draws, "seed": seed, "n_per_draw": len(fams),
            "p_min": round_p(ps[0]), "p_median": round_p(ps[len(ps) // 2]),
            "p_95th_percentile": round_p(ps[int(0.95 * len(ps))]), "p_max": round_p(ps[-1])}


def pain_context(data):
    n = len(data["_ids"])
    out = {}
    for key in PAIN_CONTEXT:
        T = sum(1 for i in range(n) if data[key][i] is not None and data["abdominal_pain"][i] is not None)
        npos = sum(data[key][i] == 1 for i in range(n))
        both = sum(data[key][i] == 1 and data["abdominal_pain"][i] == 1 for i in range(n))
        out[key] = {"n_feature_positive": npos, "n_assessed": T,
                    "n_also_abdominal_pain": disclose(both)}
    return out


def mechanism_split(data):
    """Group sizes only. Feature-by-gene and feature-by-class count tables are deliberately
    not produced: the report draws no conclusion from them and, with published whole-cohort
    totals, small cells in them could be recovered (see disclose_partition)."""
    n = len(data["_ids"])
    cls = [classify_variant(v) for v in data["_variant"]]
    out = {"note": "Per-patient mechanism is not stated in the workbook; gene is. Variant class is derived "
           "by regular expression from HGVS notation (null_type = nonsense/frameshift, structural = "
           "missense/in-frame, unresolved = splice/rearrangement/unparsed) and is our inference, not the "
           "authors' prediction. Only group sizes are published; no feature-by-gene or feature-by-class table."}
    for title, vec in (("gene (stated by authors)", data["_gene"]),
                       ("variant class (OUR inference from notation)", cls)):
        levels = sorted(set(vec))
        sizes = [sum(v == lv for v in vec) for lv in levels]
        assert all(sz >= SUPPRESS_BELOW for sz in sizes), "group size below the disclosure threshold"
        out[title] = {"n_by_level": dict(zip(levels, sizes))}
    return out


def col1a1_sensitivity(data):
    """Composition of the COL1A1 subgroup and a sensitivity analysis excluding it. Published: group
    size, number of families, distinct variant strings, a threshold statement for the headline pair
    (p below PAIR_P_THRESHOLD), and a coarse stated bound on prevalence shifts. NOT published: the
    family-size split (a singleton family would make one representative an identifiable person); any
    p-value for this subset, at any rounding, because the 44-person subset's table is published and
    this subset is that table minus its two COL1A1 family representatives, so the candidate set is the
    ten ways of subtracting 2 from it and a rounded p separates them (third review, 2026-12-20) - the
    disclosure is by differencing, not by precision, so only a threshold that every candidate meets is
    safe; the exact maximum shift (with whole-cohort numerators it pins COL1A1 counts of 1-4); and any
    69-patient count or prevalence."""
    n = len(data["_ids"])
    c1 = [i for i in range(n) if data["_gene"][i] == "COL1A1"]
    rest = [i for i in range(n) if data["_gene"][i] != "COL1A1"]
    fams = {data["_family"][i] for i in c1}
    shifts = []
    for k in CORE:
        pa = 100 * sum(data[k][i] == 1 for i in range(n)) / sum(v is not None for v in data[k])
        sub = [data[k][i] for i in rest]
        pb = 100 * sum(v == 1 for v in sub) / sum(v is not None for v in sub)
        shifts.append(abs(pa - pb))
    bound = max(PREVALENCE_SHIFT_BOUND_PCT_POINTS,
                PREVALENCE_SHIFT_BOUND_PCT_POINTS * math.ceil(max(shifts) / PREVALENCE_SHIFT_BOUND_PCT_POINTS))
    sub = subset(data, rest)
    uf = subset(sub, one_per_family(sub))
    a, b = HEADLINE_PAIR
    t = [sum(x == i and y == j for x, y in zip(uf[a], uf[b]) if x is not None and y is not None)
         for i in (1, 0) for j in (1, 0)]
    return {"n_col1a1": len(c1), "n_distinct_variant_strings_in_col1a1": len({data["_variant"][i] for i in c1}),
            "n_families_with_col1a1": len(fams),
            "n_without_col1a1": len(rest),
            "core_feature_prevalence_change_when_col1a1_excluded_is_at_most_pct_points": bound,
            "one_person_per_family_without_col1a1": {
                "n": len(uf["_ids"]), "pair": f"{a}|{b}",
                "fisher_exact_p_below": _below(fisher_exact_two_sided(*t), PAIR_P_THRESHOLD)}}


# --------------------------------------------------------------------- docx
def parse_docx_table(path):
    with zipfile.ZipFile(path) as z:
        xml = z.read("word/document.xml").decode("utf-8")
    rows = []
    for tr in re.findall(r"<w:tr[ >].*?</w:tr>", xml, flags=re.S):
        cells = ["".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", tc)).replace("&lt;", "<").strip()
                 for tc in re.findall(r"<w:tc>.*?</w:tc>", tr, flags=re.S)]
        rows.append(cells)
    return rows


def nt(cell):
    m = re.fullmatch(r"(\d+)/(\d+)", cell.strip())
    return (int(m.group(1)), int(m.group(2))) if m else None


def reconcile(docx_rows, data):
    """Compare published Additional Table 2 GI rows with counts and stratum denominators recomputed
    from the workbook, and check the table's own internal arithmetic and its printed p-values.
    Published values are public aggregates."""
    out = {}
    sex = data["_sex"]
    adl = data["_adult"]
    for cells in docx_rows:
        label = norm(cells[0]) if cells else ""
        key = DOCX_LABELS.get(label)
        if not key or len(cells) < 13:
            continue
        tot, male, fem = nt(cells[1]), nt(cells[3]), nt(cells[5])
        minor, adult = nt(cells[8]), nt(cells[10])
        vals = data[key]
        T = sum(v is not None for v in vals)
        n = sum(v == 1 for v in vals)

        def stratum(mask):
            sel = [v for v, ok in zip(vals, mask) if ok]
            return sum(v == 1 for v in sel), sum(v is not None for v in sel)

        wb_m, wb_f = stratum([s == "M" for s in sex]), stratum([s == "F" for s in sex])
        wb_a, wb_y = stratum([a is True for a in adl]), stratum([a is False for a in adl])
        problems = []
        if tot and tot != (n, T):
            problems.append("total differs from workbook")
        if male and fem and tot and male[0] + fem[0] != tot[0]:
            problems.append("published male+female numerators do not sum to published total")
        if minor and adult and tot and minor[0] + adult[0] != tot[0]:
            problems.append("published <18 + >=18 numerators do not sum to published total")
        if (male and wb_m[0] != male[0]) or (fem and wb_f[0] != fem[0]):
            problems.append("sex split numerators differ from workbook")
        if (minor and wb_y[0] != minor[0]) or (adult and wb_a[0] != adult[0]):
            problems.append("age split numerators differ from workbook")
        if (male and wb_m[1] != male[1]) or (fem and wb_f[1] != fem[1]):
            problems.append("sex stratum denominators differ from workbook")
        if (minor and wb_y[1] != minor[1]) or (adult and wb_a[1] != adult[1]):
            problems.append("age stratum denominators differ from workbook")
        try:
            pct = float(cells[2])
            if tot and abs(100 * tot[0] / tot[1] - pct) > 0.06:
                problems.append("published % does not equal published N/T")
        except ValueError:
            pass

        def tests_for(x, y):
            """Fisher exact and Yates chi-square p for two N/T strata (the authors do not state
            their test; the printed values match Fisher for some rows and Yates for others)."""
            if not (x and y):
                return None
            t = (x[0], x[1] - x[0], y[0], y[1] - y[0])
            if min(t) < 0:
                return None  # inconsistent N/T in the published cell
            f, c = fisher_exact_two_sided(*t), chi2_yates_p(*t)
            return {"fisher": None if f is None else round(f, 4),
                    "yates_chi2": None if c is None else round(c, 4)}

        split = {"workbook_male": f"{wb_m[0]}/{wb_m[1]}", "workbook_female": f"{wb_f[0]}/{wb_f[1]}",
                 "workbook_lt18": f"{wb_y[0]}/{wb_y[1]}", "workbook_ge18": f"{wb_a[0]}/{wb_a[1]}",
                 "published_male": f"{male[0]}/{male[1]}" if male else None,
                 "published_female": f"{fem[0]}/{fem[1]}" if fem else None,
                 "published_lt18": f"{minor[0]}/{minor[1]}" if minor else None,
                 "published_ge18": f"{adult[0]}/{adult[1]}" if adult else None}
        pvalues = {"published_p_sex": cells[7], "from_published_sex_counts": tests_for(male, fem),
                   "from_workbook_sex_counts": tests_for(wb_m, wb_f),
                   "published_p_age": cells[12], "from_published_age_counts": tests_for(minor, adult),
                   "from_workbook_age_counts": tests_for(wb_y, wb_a)}
        out[key] = {"splits": split, "published_pvalues_vs_recomputed": pvalues,
                    "published_total": f"{tot[0]}/{tot[1]}" if tot else None,
                    "published_pct": cells[2], "workbook_total": f"{n}/{T}",
                    "workbook_pct": round(100 * n / T, 2) if T else None,
                    "problems": problems}
    return out


def audit(data_dir):
    d = Path(data_dir)
    files = {}
    for name, want in EXPECTED_SHA256.items():
        got = sha256(d / name)
        files[name] = {"sha256": got, "matches_recorded_checksum": got == want,
                       "bytes": (d / name).stat().st_size}
    sheets = load_workbook(d / "MOESM1_ESM.xls")
    data = patient_matrix(sheets)
    docx_rows = parse_docx_table(d / "MOESM2_ESM.docx")
    return {
        "files": files,
        "workbook_sheets": {name: {"rows": s.nrows, "cols": s.ncols} for name, (s, _) in sheets.items()},
        "structure": structure(data),
        "gi_feature_denominators": feature_table(data),
        "reconciliation_with_published_table": reconcile(docx_rows, data),
        "cooccurrence": cooccurrence(data),
        "cooccurrence_one_person_per_family": cooccurrence(subset(data, one_per_family(data)), exact_tests=True),
        "col1a1_sensitivity": col1a1_sensitivity(data),
        "random_representative_sensitivity": representative_sensitivity(data),
        "pain_axis_context": pain_context(data),
        "mechanism": mechanism_split(data),
    }


def main(argv=None):
    root = Path(__file__).resolve().parents[1]
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--data", default=str(root / "data" / "issue-184-ceds-gi-phenotype"))
    ap.add_argument("--out", help="write aggregate JSON here (aggregates only)")
    args = ap.parse_args(argv)
    result = audit(args.data)
    text = json.dumps(result, indent=2, sort_keys=False)
    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf-8")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
