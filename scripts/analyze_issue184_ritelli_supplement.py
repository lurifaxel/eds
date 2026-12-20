#!/usr/bin/env python3
"""Aggregate-only analysis of the Ritelli et al. 2020 cEDS supplements (issue #184).

Inputs (local only, never committed; data/ is gitignored):
  data/issue-184-ceds-gi-phenotype/MOESM1_ESM.xls   per-patient workbook (75 people, 31 relatives)
  data/issue-184-ceds-gi-phenotype/MOESM2_ESM.docx  published Additional Table 2

Output: aggregate counts and denominators only, as JSON to stdout or --out.
Nothing per-patient is written anywhere. Cells with 1-4 people are withheld
("<5"), with complementary suppression where a withheld cell could be
recovered from published margins. Individuals are NOT independent (relatives
from 44 families), so no p-values are computed.

Usage: python3 -I scripts/analyze_issue184_ritelli_supplement.py [--data DIR] [--out FILE]
Requires: xlrd (legacy .xls). Standard library otherwise.
"""
import argparse
import hashlib
import itertools
import json
import re
import sys
import zipfile
from pathlib import Path

SUPPRESS_BELOW = 5
SUPPRESSED = "<5"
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


def disclose_partition(counts):
    """Counts that sum to a published total: if exactly one is withheld, also
    withhold the next-smallest so the withheld one cannot be recovered."""
    out = [disclose(c) for c in counts]
    hidden = [i for i, v in enumerate(out) if v == SUPPRESSED]
    if len(hidden) == 1:
        rest = [i for i, v in enumerate(out) if v != SUPPRESSED and counts[i] > 0]
        if rest:
            out[min(rest, key=lambda i: counts[i])] = SUPPRESSED
    return out


def classify_variant(text):
    """OUR inference from HGVS notation (the authors give no per-patient mechanism).
    null_type: nonsense/frameshift (predicted NMD); structural: missense/in-frame;
    unresolved: canonical splice, genomic/multi-exon rearrangement, unparsed."""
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


def cooccurrence(data, keys=CORE):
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
            "diagonal = n positive; expected count is descriptive only (independence is not valid)",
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
    n = len(data["_ids"])
    cls = [classify_variant(v) for v in data["_variant"]]
    groups = {}
    labelled = {"gene (stated by authors)": data["_gene"], "variant class (OUR inference from notation)": cls}
    for title, vec in labelled.items():
        levels = sorted(set(vec))
        table = {}
        sizes = [sum(v == lv for v in vec) for lv in levels]
        size_disc = disclose_partition(sizes)
        for key in ("abdominal_pain", "delayed_transit", "defecatory_dysfunction", "reflux",
                    "dysphagia", "food_intolerance"):
            raw = [sum(vec[i] == lv and data[key][i] == 1 for i in range(n)) for lv in levels]
            table[key] = dict(zip(levels, disclose_partition(raw)))
        groups[title] = {"n_by_level": dict(zip(levels, size_disc)), "n_positive_by_level": table}
    return {"note": "Per-patient mechanism is not stated in the workbook; gene is. Variant class is "
            "derived by regular expression from HGVS notation (null_type = nonsense/frameshift, "
            "structural = missense/in-frame, unresolved = splice/rearrangement/unparsed) and is our "
            "inference, not the authors' prediction. Counts of 1-4 withheld, with complementary "
            "suppression across levels.", **groups}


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
    """Compare published Additional Table 2 GI rows with counts recomputed from the workbook,
    and check the table's own internal arithmetic. Published values are public aggregates."""
    out = {}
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
        sex = data["_sex"]
        adl = data["_adult"]
        wb_m = sum(v == 1 and s == "M" for v, s in zip(vals, sex))
        wb_f = sum(v == 1 and s == "F" for v, s in zip(vals, sex))
        wb_a = sum(v == 1 and a is True for v, a in zip(vals, adl))
        wb_y = sum(v == 1 and a is False for v, a in zip(vals, adl))
        problems = []
        if tot and tot != (n, T):
            problems.append("total differs from workbook")
        if male and fem and tot and male[0] + fem[0] != tot[0]:
            problems.append("published male+female numerators do not sum to published total")
        if minor and adult and tot and minor[0] + adult[0] != tot[0]:
            problems.append("published <18 + >=18 numerators do not sum to published total")
        if male and (wb_m != male[0]) or fem and (wb_f != fem[0]):
            problems.append("sex split differs from workbook")
        if minor and (wb_y != minor[0]) or adult and (wb_a != adult[0]):
            problems.append("age split differs from workbook")
        try:
            pct = float(cells[2])
            if tot and abs(100 * tot[0] / tot[1] - pct) > 0.06:
                problems.append("published % does not equal published N/T")
        except ValueError:
            pass
        split = {"workbook_male": f"{wb_m}/{sex.count('M')}", "workbook_female": f"{wb_f}/{sex.count('F')}",
                 "workbook_lt18": f"{wb_y}/{adl.count(False)}", "workbook_ge18": f"{wb_a}/{adl.count(True)}",
                 "published_male": f"{male[0]}/{male[1]}" if male else None,
                 "published_female": f"{fem[0]}/{fem[1]}" if fem else None,
                 "published_lt18": f"{minor[0]}/{minor[1]}" if minor else None,
                 "published_ge18": f"{adult[0]}/{adult[1]}" if adult else None}
        out[key] = {"splits": split, "published_total": f"{tot[0]}/{tot[1]}" if tot else None,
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
        "cooccurrence_one_person_per_family": cooccurrence(subset(data, one_per_family(data))),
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
