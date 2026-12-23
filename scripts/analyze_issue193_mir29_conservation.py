#!/usr/bin/env python3
"""Issue #193: presence of the five human COL5A1 3' UTR miR-29 sites in orthologous
RefSeq mRNA 3' UTRs (prespecified orthologue presence; labelled post-hoc co-optimal alignment secondary).

Reuses parse_genbank_transcript and scan_seed_sites from analyze_col5a1_mir29_sites.py.
Orthology is asserted by gene symbol and organism only.
"""

import argparse
import hashlib
import json
import random
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from analyze_col5a1_mir29_sites import parse_genbank_transcript, scan_seed_sites  # noqa: E402

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
SEED_CORE = "GGTGCT"
FLANK = 15
MIN_IDENTITY = 0.8
# Prespecified (commit 9603f3f) species list, in depth order. Tier is the reporting depth.
SPECIES = [
    ("Pan troglodytes", "chimpanzee", "primate"),
    ("Macaca mulatta", "rhesus macaque", "primate"),
    ("Mus musculus", "mouse", "euarchontoglire"),
    ("Rattus norvegicus", "rat", "euarchontoglire"),
    ("Oryctolagus cuniculus", "rabbit", "euarchontoglire"),
    ("Canis lupus familiaris", "dog", "eutherian"),
    ("Bos taurus", "cow", "eutherian"),
    ("Sus scrofa", "pig", "eutherian"),
    ("Equus caballus", "horse", "eutherian"),
    ("Monodelphis domestica", "opossum", "therian"),
    ("Gallus gallus", "chicken", "amniote"),
]
KEEP_PREFIXES = ("NM_", "XM_")
HUMAN_ACCESSION = "NM_000093.5"


def sha256_bytes(value):
    return hashlib.sha256(value).hexdigest()


def esearch(organism, symbol="COL5A1"):
    term = f'{symbol}[gene] AND "{organism}"[orgn] AND srcdb_refseq[prop]'
    url = f"{EUTILS}/esearch.fcgi?" + urllib.parse.urlencode(
        {"db": "nuccore", "term": term, "retmode": "json", "retmax": 500})
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "eds-research/0.1"}), timeout=60) as r:
        body = r.read()
    result = json.loads(body)["esearchresult"]
    return term, result["idlist"], sha256_bytes(body)


def efetch_gb(uid):
    url = f"{EUTILS}/efetch.fcgi?db=nuccore&id={uid}&rettype=gb&retmode=text"
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "eds-research/0.1"}), timeout=60) as r:
        return r.read()


def parse_species_record(text):
    """Parse one GenBank mRNA record. Never guesses: a record without exactly one simple
    `CDS a..b` feature (join, complement, partial `<`/`>`, none, or several) is returned
    with parsed=False and a reason, and has no UTR."""
    version = re.search(r"^VERSION\s+(\S+)", text, re.MULTILINE)
    organism = re.search(r"^\s+ORGANISM\s+(.+)$", text, re.MULTILINE)
    definition = re.search(r"^DEFINITION\s+(.+?)\n(?=\S)", text, re.MULTILINE | re.DOTALL)
    gene = re.search(r'^\s+/gene="([^"]+)"', text, re.MULTILINE)
    out = {
        "accession": version.group(1) if version else None,
        "organism": organism.group(1).strip() if organism else None,
        "definition": re.sub(r"\s+", " ", definition.group(1)).strip() if definition else None,
        "gene_symbol": gene.group(1) if gene else None,
        "record_sha256": sha256_bytes(text.encode("utf-8")),
        "parsed": False,
    }
    cds_lines = re.findall(r"^\s{5}CDS\s+(\S.*)$", text, re.MULTILINE)
    out["cds_feature_lines"] = [c.strip() for c in cds_lines]
    if len(cds_lines) != 1:
        out["reason"] = f"{len(cds_lines)} CDS features (exactly one simple CDS required)"
        return out
    try:
        rec = parse_genbank_transcript(text)
    except ValueError as exc:
        out["reason"] = str(exc)
        return out
    seq, a, b = rec["sequence"], rec["cds_start_1based"], rec["cds_end_1based"]
    cds = seq[a - 1:b]
    utr3 = seq[b:]
    out.update({
        "parsed": True,
        "transcript_length": rec["transcript_length"],
        "cds_start_1based": a,
        "cds_end_1based": b,
        "cds_length": len(cds),
        "cds_multiple_of_3": len(cds) % 3 == 0,
        "cds_starts_ATG": cds[:3] == "ATG",
        "cds_ends_stop": cds[-3:] in ("TAA", "TAG", "TGA"),
        "utr3_length": len(utr3),
        "utr3_sha256": sha256_bytes(utr3.encode("ascii")),
        "utr3": utr3,
    })
    return out


def identity(a, b):
    return sum(x == y for x, y in zip(a, b)) / len(a)


def pair_site(human_utr, site, ortho_utr, flank=FLANK, min_identity=MIN_IDENTITY):
    """Prespecified method (9603f3f): match the 15 nt either side of the human site, 30 nt in
    all and excluding the site itself, against every position of the orthologue UTR with a
    gapless comparison, at >= 80% identity. The site slot is then inspected for the GGTGCT core.
    Not an alignment. (A first run scored the site as well as its flanks, which let the motif
    help recognise its own flank; that deviation is corrected here and disclosed in the report.)"""
    s, e = site["utr_start_1based"] - 1, site["utr_end_1based"]
    site_len = e - s
    left, right = human_utr[max(0, s - flank):s].upper(), human_utr[e:e + flank].upper()
    query = left + right
    res = {"ortho_utr_length": len(ortho_utr), "flank_nt": len(query)}
    last = len(ortho_utr) - site_len - len(right)
    if len(left) < flank or len(right) < flank or last < len(left):
        res["category"] = "orthologue_utr_shorter_than_query"
        res["best_flank_identity"] = None
        return res
    ortho = ortho_utr.upper()
    best_ident, best_p = -1.0, None
    for p in range(len(left), last + 1):
        window = ortho[p - len(left):p] + ortho[p + site_len:p + site_len + len(right)]
        ident = identity(query, window)
        if ident > best_ident:
            best_ident, best_p = ident, p
    res["best_flank_identity"] = round(best_ident, 3)
    res["ortho_site_start_1based"] = best_p + 1
    res["offset_ortho_minus_human"] = best_p - s
    if best_ident < min_identity:
        res["category"] = ("seed_match_elsewhere_flank_not_recognised" if SEED_CORE in ortho
                           else "not_found")
        return res
    slot = ortho[best_p:best_p + site_len]
    res["ortho_target_sequence"] = slot
    if SEED_CORE in slot:
        res["category"] = "conserved_site"
        at = [o for o in scan_seed_sites(ortho) if o["utr_start_1based"] <= best_p + site_len and o["utr_end_1based"] > best_p]
        res["ortho_site_type"] = at[0]["site_type"] if at else "core present, class not called"
    else:
        res["category"] = "flank_found_core_lost"
    return res


def one_sided_flank_hits(human_utr, site, ortho_utr, flank=FLANK, min_identity=MIN_IDENTITY):
    """Secondary: orthologue GGTGCT occurrences whose left or right 15-nt flank alone matches."""
    s, e = site["utr_start_1based"] - 1, site["utr_end_1based"]
    left = human_utr[max(0, s - flank):s].upper()
    right = human_utr[e:e + flank].upper()
    hits = []
    for m in re.finditer(f"(?={SEED_CORE})", ortho_utr.upper()):
        p = m.start()
        ol = ortho_utr[max(0, p - len(left)):p].upper()
        orr = ortho_utr[p + (e - s):p + (e - s) + len(right)].upper()
        li = identity(left, ol) if len(ol) == len(left) and left else 0
        ri = identity(right, orr) if len(orr) == len(right) and right else 0
        if li >= min_identity or ri >= min_identity:
            hits.append({"ortho_core_start_1based": p + 1, "left_identity": round(li, 3), "right_identity": round(ri, 3)})
    return hits


def composition_shuffle(seq, rng):
    """Mononucleotide-composition-preserving shuffle (null for the flank criterion)."""
    letters = list(seq.upper())
    rng.shuffle(letters)
    return "".join(letters)


def null_recognition_rate(human_utr, sites, ortho_utr, n, seed):
    rng = random.Random(seed)
    hits = 0
    total = 0
    for _ in range(n):
        shuf = composition_shuffle(ortho_utr, rng)
        for site in sites:
            total += 1
            if pair_site(human_utr, site, shuf)["category"] in ("conserved_site", "flank_found_core_lost"):
                hits += 1
    return hits, total


def species_verdict(record_results):
    cats = [r["category"] for r in record_results]
    if "conserved_site" in cats:
        return "present" if all(c == "conserved_site" for c in cats) else "present_in_some_records"
    if "flank_found_core_lost" in cats:
        return "flank_found_core_lost"
    if "seed_match_elsewhere_flank_not_recognised" in cats:
        return "seed_match_elsewhere_flank_not_recognised"
    if all(c == "no_utr" for c in cats):
        return "no_usable_record"
    return "not_found"


# --- Post-hoc secondary (NOT prespecified) -------------------------------------
# The prespecified gapless flank method is insensitive to indels (it fails even for chimpanzee at
# a site the orthologue carries). This secondary uses an UNBANDED affine-gap alignment of the two
# 3' UTRs, with free trailing gaps. Single tracebacks are not trusted: ties between equally good
# alignments are broken arbitrarily and a repeat-unit difference beside a site can put a gap
# inside the core. Instead, for every orthologue GGTGCT occurrence the best alignment FORCED to
# place the human core on it is compared with the unconstrained optimum; a core is `conserved`
# if some co-optimal alignment places it contiguously (score deficit 0). The same rule is applied
# to every G/C-matched human 6-mer window to give the background. A second pass masks all five
# human cores (score 0) to show whether the placement survives without the motif's own reward.
MATCH, MISMATCH, GAP_OPEN, GAP_EXT = 2, -3, -8, -1
NEGV = -10 ** 8
COOPTIMAL_TOLERANCE = 0  # a core is conserved only if an alignment placing it ties the unconstrained optimum


def _ycalc(M, X):
    """Y[j] = max over k<j of max(M[k], X[k]) + GAP_OPEN + (j-1-k)*GAP_EXT (gap in a, consuming b)."""
    import numpy as np
    base = np.maximum(M, X)
    idx = np.arange(len(base), dtype=np.int64)
    c = np.maximum.accumulate(base - idx * GAP_EXT)
    Y = np.full(len(base), NEGV, dtype=np.int64)
    Y[1:] = np.maximum(GAP_OPEN + (idx[1:] - 1) * GAP_EXT + c[:-1], NEGV)
    return Y


def affine_best(a, b, free_start=False):
    """Matrix best[i][j] = best score over the three affine states of aligning a[:i] with b[:j].
    `free_start` lets an alignment begin anywhere on the first row or column (used on reversed
    sequences to give free trailing gaps). `N` in `a` scores 0 against anything (masking)."""
    import numpy as np
    A = np.frombuffer(a.upper().encode("ascii"), dtype=np.uint8)
    B = np.frombuffer(b.upper().encode("ascii"), dtype=np.uint8)
    n, m = len(A), len(B)
    best = np.empty((n + 1, m + 1), dtype=np.int32)
    M = np.full(m + 1, NEGV, dtype=np.int64)
    X = M.copy()
    if free_start:
        M[:] = 0
    else:
        M[0] = 0
    Y = _ycalc(M, X)
    best[0] = np.maximum(np.maximum(M, X), Y)
    N_CODE = ord("N")
    for i in range(1, n + 1):
        Mp, Xp, Yp = M, X, Y
        prev_best = np.maximum(np.maximum(Mp, Xp), Yp)
        M = np.full(m + 1, NEGV, dtype=np.int64)
        if A[i - 1] == N_CODE:
            sc = np.zeros(m, dtype=np.int64)
        else:
            sc = np.where(B == A[i - 1], MATCH, MISMATCH)
        M[1:] = np.maximum(prev_best[:-1] + sc, NEGV)
        if free_start:
            M[0] = 0
        X = np.maximum(np.maximum(Mp + GAP_OPEN, Xp + GAP_EXT), Yp + GAP_OPEN)
        X = np.maximum(X, NEGV)
        Y = _ycalc(M, X)
        best[i] = np.maximum(np.maximum(M, X), Y)
    return best


def optimum(best):
    """Best score over end cells (last row or last column: free trailing gaps) and the largest
    human row at which an optimal alignment ends."""
    n, m = best.shape[0] - 1, best.shape[1] - 1
    top = max(int(best[n].max()), int(best[:, m].max()))
    rows = [n] if int(best[n].max()) == top else []
    rows += [int(i) for i in (best[:, m] == top).nonzero()[0]]
    return top, max(rows)


def core_start0(human_utr, site):
    text = human_utr[site["utr_start_1based"] - 1:site["utr_end_1based"]].upper()
    return site["utr_start_1based"] - 1 + text.index(SEED_CORE)


def core_occurrences(ortho_utr):
    return [m.start() for m in re.finditer(f"(?={SEED_CORE})", ortho_utr.upper())]


def forced_totals(Fpre, Frev, i0, positions, n, m, core_score):
    """Score of the best alignment that aligns human [i0, i0+6) to the orthologue at each j."""
    out = {}
    for j in positions:
        if j + 6 > m:
            continue
        out[j] = int(Fpre[i0][j]) + core_score + int(Frev[n - i0 - 6][m - j - 6])
    return out


def analyse_pair(human_utr, sites, ortho_utr, background=True):
    """Co-optimality analysis of every human site core, plus the G/C-matched background."""
    h, o = human_utr.upper(), ortho_utr.upper()
    n, m = len(h), len(o)
    Fpre = affine_best(h, o, False)
    Frev = affine_best(h[::-1], o[::-1], True)
    S, i_end = optimum(Fpre)
    starts = {f"{x['site_type']}@{x['utr_start_1based']}": core_start0(h, x) for x in sites}
    masked = list(h)
    for st in starts.values():
        masked[st:st + 6] = "N" * 6
    hm = "".join(masked)
    Fm = affine_best(hm, o, False)
    Frm = affine_best(hm[::-1], o[::-1], True)
    Sm, _ = optimum(Fm)
    occ = core_occurrences(o)
    ortho_sites = scan_seed_sites(o)
    class_at_core = {}  # 0-based start of GGTGCT -> site class (scanner starts 8mer/7mer-m8 sites one base earlier)
    for t in ortho_sites:
        class_at_core[t["utr_start_1based"] - 1 + t["target_sequence"].upper().index(SEED_CORE)] = t["site_type"]
    per_site = {}
    for x in sites:
        key = f"{x['site_type']}@{x['utr_start_1based']}"
        i0 = starts[key]
        if i0 + 6 > i_end:
            per_site[key] = {"category": "orthologue_utr_ends_before_site"}
            continue
        if not occ:
            per_site[key] = {"category": "no_core_in_orthologue_utr"}
            continue
        tot = forced_totals(Fpre, Frev, i0, occ, n, m, 6 * MATCH)
        totm = forced_totals(Fm, Frm, i0, occ, n, m, 0)
        if not tot:
            per_site[key] = {"category": "no_core_in_orthologue_utr"}
            continue
        deficit = S - max(tot.values())
        deficit_masked = Sm - max(totm.values())
        co = sorted(j for j, v in tot.items() if v == S)
        entry = {"deficit": deficit, "masked_deficit": deficit_masked}
        if deficit <= COOPTIMAL_TOLERANCE:
            entry["category"] = "core_conserved"
            entry["cooptimal_core_starts_1based"] = [j + 1 for j in co[:6]]
            entry["n_cooptimal_placements"] = len(co)
            classes = [class_at_core.get(j, "core only") for j in co]
            entry["classes_at_cooptimal_placements"] = classes[:6]
            entry["class_retained_at_any_placement"] = x["site_type"] in classes
            entry["class_retained_at_all_placements"] = all(c == x["site_type"] for c in classes)
        else:
            entry["category"] = "core_suboptimal"
        per_site[key] = entry
    result = {"optimum_score": S, "optimum_end_human_row": i_end, "masked_optimum_score": Sm,
              "per_site": per_site}
    if background:
        index = {}
        for j in occ_all(o):
            index.setdefault(o[j:j + 6], []).append(j)
        target_gc = sum(c in "GC" for c in SEED_CORE)
        counts = {"all": [0, 0], "gc_matched": [0, 0]}
        for i in range(0, min(i_end, n) - 5):
            kmer = h[i:i + 6]
            if "N" in kmer:
                continue
            hit = any(int(Fpre[i][j]) + 6 * MATCH + int(Frev[n - i - 6][m - j - 6]) == S
                      for j in index.get(kmer, []) if j + 6 <= m)
            groups = ["all"] + (["gc_matched"] if sum(c in "GC" for c in kmer) == target_gc else [])
            for g in groups:
                counts[g][0] += 1
                counts[g][1] += hit
        result["background_6mer_cooptimal"] = {
            g: {"windows": c[0], "cooptimal_identical": c[1],
                "fraction": round(c[1] / c[0], 4) if c[0] else None} for g, c in counts.items()}
    return result


def occ_all(o):
    return range(0, len(o) - 5)


def binomial_tail(k, n, p):
    from math import comb
    return sum(comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))


def site_level_summary(per_site, p):
    cats = [v["category"] for v in per_site.values()]
    truncated = cats.count("orthologue_utr_ends_before_site")
    evaluable = len(cats) - truncated
    conserved = cats.count("core_conserved")
    out = {"sites": len(cats), "orthologue_utr_ends_before_site": truncated, "evaluable": evaluable,
           "core_conserved": conserved, "core_not_conserved": evaluable - conserved,
           "background_p_gc_matched_cooptimal": p}
    if evaluable and p is not None:
        out["p_binomial_tail"] = round(binomial_tail(conserved, evaluable, p), 4)
    return out


def run_posthoc(human_utr, sites, species_summary, data):
    out, cache = [], {}
    for sp in species_summary:
        entry = {"organism": sp["organism"], "tier": sp["tier"], "records": []}
        for r in sp["records"]:
            if r.get("status") != "parsed":
                continue
            utr = parse_species_record((data / f"{r['accession']}.gb").read_text())["utr3"]
            key = r["utr3_sha256"]
            if key not in cache:
                cache[key] = analyse_pair(human_utr, sites, utr)
            res = cache[key]
            p = res["background_6mer_cooptimal"]["gc_matched"]["fraction"]
            entry["records"].append({
                "accession": r["accession"], "utr3_length": len(utr), "utr3_sha256": key,
                "optimum_score": res["optimum_score"], "optimum_end_human_row": res["optimum_end_human_row"],
                "background_6mer_cooptimal": res["background_6mer_cooptimal"],
                "site_level_summary": site_level_summary(res["per_site"], p),
                "per_site": res["per_site"]})
        out.append(entry)
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", required=True)
    parser.add_argument("--map", required=True)
    parser.add_argument("--fetch", action="store_true")
    parser.add_argument("--out")
    parser.add_argument("--null-n", type=int, default=100)
    parser.add_argument("--posthoc", action="store_true", help="add the labelled post-hoc unbanded co-optimal alignment secondary")
    args = parser.parse_args()
    data = Path(args.data_dir)
    data.mkdir(parents=True, exist_ok=True)
    manifest_path = data / "manifest.json"
    if args.fetch:
        manifest = {"accessed": time.strftime("%Y-%m-%d", time.gmtime()), "species": {}}
        for organism, common, tier in [("Homo sapiens", "human", "reference")] + SPECIES:
            term, ids, sh = esearch(organism)
            time.sleep(0.4)
            recs = []
            for uid in ids:
                raw = efetch_gb(uid)
                time.sleep(0.4)
                text = raw.decode("utf-8")
                acc = re.search(r"^VERSION\s+(\S+)", text, re.MULTILINE).group(1)
                (data / f"{acc}.gb").write_bytes(raw)
                recs.append({"uid": uid, "accession": acc, "file_sha256": sha256_bytes(raw)})
            manifest["species"][organism] = {"term": term, "esearch_sha256": sh, "n_hits": len(ids), "records": recs}
        manifest_path.write_text(json.dumps(manifest, indent=1))
    manifest = json.loads(manifest_path.read_text())
    human_map = json.loads(Path(args.map).read_text())["refseq_transcripts"][HUMAN_ACCESSION]
    human = parse_species_record((data / f"{HUMAN_ACCESSION}.gb").read_text())
    human_utr = human["utr3"]
    sites = scan_seed_sites(human_utr)
    expected = [(s["site_type"], s["utr_start_1based"], s["utr_end_1based"]) for s in human_map["sites"]]
    got = [(s["site_type"], s["utr_start_1based"], s["utr_end_1based"]) for s in sites]
    assert got == expected, (got, expected)
    assert human["utr3_sha256"] == human_map["utr3_sha256"]
    summary = {"human_reference": {"accession": HUMAN_ACCESSION, "record_sha256": human["record_sha256"],
                                    "utr3_length": human["utr3_length"], "utr3_sha256": human["utr3_sha256"],
                                    "sites": sites, "reproduces_committed_site_map": True},
               "parameters": {"flank_nt": FLANK, "min_identity": MIN_IDENTITY, "null_shuffles_per_record": args.null_n, "null_seed": 193},
               "species": []}
    for organism, common, tier in SPECIES:
        entry = manifest["species"][organism]
        sp = {"organism": organism, "common": common, "tier": tier, "term": entry["term"],
              "n_esearch_hits": entry["n_hits"], "esearch_sha256": entry["esearch_sha256"], "records": []}
        for r in entry["records"]:
            raw = (data / f"{r['accession']}.gb").read_bytes()
            assert sha256_bytes(raw) == r["file_sha256"]
            rec = parse_species_record(raw.decode("utf-8"))
            row = {"accession": rec["accession"], "file_sha256": r["file_sha256"], "definition": rec["definition"],
                   "organism_in_record": rec["organism"], "gene_symbol": rec["gene_symbol"],
                   "kept_by_prefix_filter": rec["accession"].startswith(KEEP_PREFIXES)}
            if not row["kept_by_prefix_filter"]:
                row["status"] = "dropped_by_prespecified_filter"
            elif not rec["parsed"]:
                row.update({"status": "unparsed", "reason": rec["reason"], "cds_feature_lines": rec["cds_feature_lines"]})
            else:
                utr = rec["utr3"]
                row.update({"status": "parsed", "cds": f"{rec['cds_start_1based']}..{rec['cds_end_1based']}",
                            "cds_multiple_of_3": rec["cds_multiple_of_3"], "cds_starts_ATG": rec["cds_starts_ATG"],
                            "cds_ends_stop": rec["cds_ends_stop"], "utr3_length": rec["utr3_length"],
                            "utr3_sha256": rec["utr3_sha256"],
                            "seed_sites_in_utr": [(s["site_type"], s["utr_start_1based"]) for s in scan_seed_sites(utr)],
                            "per_site": []})
                for h in sites:
                    p = pair_site(human_utr, h, utr)
                    p["human_site"] = f"{h['site_type']}@{h['utr_start_1based']}"
                    p["one_sided_flank_hits"] = one_sided_flank_hits(human_utr, h, utr)
                    row["per_site"].append(p)
                nh, nt = null_recognition_rate(human_utr, sites, utr, args.null_n, 193)
                row["null_flank_recognised"] = f"{nh}/{nt}"
            sp["records"].append(row)
        summary["species"].append(sp)
    # per-site, per-species verdict
    per_site = {}
    for h in sites:
        key = f"{h['site_type']}@{h['utr_start_1based']}"
        per_site[key] = {}
        for sp in summary["species"]:
            parsed = [r for r in sp["records"] if r.get("status") == "parsed"]
            cats = [next(p for p in r["per_site"] if p["human_site"] == key) for r in parsed]
            per_site[key][sp["organism"]] = {
                "verdict": species_verdict([{"category": c["category"]} for c in cats]) if cats else "no_usable_record",
                "records": [{"accession": r["accession"], "category": c["category"], "identity": c["best_flank_identity"],
                             "ortho_site_type": c.get("ortho_site_type"), "offset": c.get("offset_ortho_minus_human")}
                            for r, c in zip(parsed, cats)]}
    summary["per_site_per_species"] = per_site
    if args.posthoc:
        summary["posthoc_cooptimal_alignment"] = {
            "label": "POST HOC, not prespecified; secondary to the primary flank method",
            "scoring": {"match": MATCH, "mismatch": MISMATCH, "gap_open": GAP_OPEN, "gap_extend": GAP_EXT,
                        "band": "none (unbanded)", "ends": "free trailing gaps",
                        "rule": "core conserved if some co-optimal alignment places it contiguously on GGTGCT"},
            "species": run_posthoc(human_utr, sites, summary["species"], data)}
    if args.out:
        Path(args.out).write_text(json.dumps(summary, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps({k: {s: v["verdict"] for s, v in d.items()} for k, d in per_site.items()}, indent=1))


if __name__ == "__main__":
    main()
