#!/usr/bin/env python3
"""Issue #193: presence of the five human COL5A1 3' UTR miR-29 sites in orthologous
RefSeq mRNA 3' UTRs (orthologue presence, not positional alignment).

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
    """Find the best gapless placement of the human site plus flanks in an orthologue UTR.
    Returns a dict with the outcome category (see report). Not an alignment."""
    s, e = site["utr_start_1based"] - 1, site["utr_end_1based"]
    lo, hi = max(0, s - flank), min(len(human_utr), e + flank)
    query = human_utr[lo:hi].upper()
    site_off = s - lo
    site_len = e - s
    best = (-1.0, None)
    for i in range(0, len(ortho_utr) - len(query) + 1):
        ident = identity(query, ortho_utr[i:i + len(query)])
        if ident > best[0]:
            best = (ident, i)
    res = {"best_window_identity": round(best[0], 3) if best[1] is not None else None,
           "ortho_utr_length": len(ortho_utr)}
    if best[1] is None:
        res["category"] = "orthologue_utr_shorter_than_query"
        return res
    i = best[1]
    res["ortho_window_start_1based"] = i + 1
    res["human_site_start_1based"] = s + 1
    res["offset_ortho_minus_human"] = (i + site_off) - s
    if best[0] < min_identity:
        res["category"] = "flank_not_recognised"
        return res
    core_region = ortho_utr[i + site_off:i + site_off + site_len]
    ortho_sites = scan_seed_sites(ortho_utr)
    at = [o for o in ortho_sites if o["utr_start_1based"] == i + site_off + 1]
    res["ortho_target_sequence"] = core_region
    if at and SEED_CORE in core_region.upper():
        res["category"] = "conserved_site"
        res["ortho_site_type"] = at[0]["site_type"]
    elif SEED_CORE in core_region.upper():
        res["category"] = "conserved_site"
        res["ortho_site_type"] = "core present, class not called at this offset"
    else:
        res["category"] = "flank_found_core_lost"
    return res


def one_sided_flank_hits(human_utr, site, ortho_utr, flank=FLANK, min_identity=MIN_IDENTITY):
    """Secondary: ortholog seed-core occurrences whose left or right 15-nt flank alone matches."""
    s, e = site["utr_start_1based"] - 1, site["utr_end_1based"]
    left = human_utr[max(0, s - flank):s].upper()
    right = human_utr[e:e + flank].upper()
    hits = []
    for m in re.finditer(f"(?={SEED_CORE})", ortho_utr.upper()):
        p = m.start()
        # site length equals the human site length; compare flanks at same geometry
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
    if all(c == "no_utr" for c in cats):
        return "no_usable_record"
    return "not_found"


# --- Post-hoc secondary analysis (NOT prespecified) -------------------------------------
# The prespecified gapless 30-nt flank method is insensitive to indels: it fails even for
# chimpanzee at sites the orthologue plainly carries one base away. This secondary uses a
# banded affine-gap alignment of the two 3' UTRs to map each human core position. It is
# labelled post hoc everywhere it is reported and does not replace the primary result.
MATCH, MISMATCH, GAP_OPEN, GAP_EXT, BAND = 2, -3, -8, -1, 250
NEG = -10 ** 9


def banded_alignment_map(a, b, band=BAND):
    """Semi-global (free trailing gaps) banded Gotoh alignment of a (human UTR) to b.
    Returns map[i] = j (0-based index into b) or None for each 0-based position i of a."""
    a, b = a.upper(), b.upper()
    n, m = len(a), len(b)
    rows = []  # per row: (lo, M, X, Y, tbM, tbX, tbY)
    best = (NEG, None, None, None)
    for i in range(n + 1):
        lo, hi = max(0, i - band), min(m, i + band)
        width = hi - lo + 1 if hi >= lo else 0
        M, X, Y = [NEG] * width, [NEG] * width, [NEG] * width
        tM, tX, tY = [0] * width, [0] * width, [0] * width
        prev = rows[i - 1] if i else None
        for j in range(lo, hi + 1):
            k = j - lo
            if i == 0 and j == 0:
                M[k] = 0
                continue
            if i > 0 and j > 0 and prev is not None:
                plo = prev[0]
                kk = j - 1 - plo
                if 0 <= kk < len(prev[1]):
                    cands = (prev[1][kk], prev[2][kk], prev[3][kk])
                    bi = max(range(3), key=lambda t: cands[t])
                    if cands[bi] > NEG // 2:
                        M[k] = cands[bi] + (MATCH if a[i - 1] == b[j - 1] else MISMATCH)
                        tM[k] = bi
            if i > 0 and prev is not None:  # a[i-1] against a gap
                kk = j - prev[0]
                if 0 <= kk < len(prev[1]):
                    c = (prev[1][kk] + GAP_OPEN, prev[2][kk] + GAP_EXT, prev[3][kk] + GAP_OPEN)
                    bi = max(range(3), key=lambda t: c[t])
                    if c[bi] > NEG // 2:
                        X[k] = c[bi]
                        tX[k] = bi
            if j > lo or (j > 0 and k > 0):
                if k > 0:  # b[j-1] against a gap, same row
                    c = (M[k - 1] + GAP_OPEN, X[k - 1] + GAP_OPEN, Y[k - 1] + GAP_EXT)
                    bi = max(range(3), key=lambda t: c[t])
                    if c[bi] > NEG // 2:
                        Y[k] = c[bi]
                        tY[k] = bi
        rows.append((lo, M, X, Y, tM, tX, tY))
        for j in range(lo, hi + 1):
            if i == n or j == m:
                k = j - lo
                for st, arr in enumerate((M, X, Y)):
                    if arr[k] > best[0]:
                        best = (arr[k], i, j, st)
    _, i, j, st = best
    mapping = [None] * n
    while i > 0 or j > 0:
        lo, M, X, Y, tM, tX, tY = rows[i]
        k = j - lo
        if st == 0:
            mapping[i - 1] = j - 1
            st, i, j = tM[k], i - 1, j - 1
        elif st == 1:
            st, i = tX[k], i - 1
        else:
            st, j = tY[k], j - 1
    return mapping


def core_offset(site_string):
    return site_string.upper().index(SEED_CORE)


def posthoc_site(human_utr, site, ortho_utr, mapping):
    """Map the 6-nt GGTGCT core of a human site through the alignment."""
    start0 = site["utr_start_1based"] - 1 + core_offset(human_utr[site["utr_start_1based"] - 1:site["utr_end_1based"]])
    js = [mapping[start0 + t] for t in range(6)]
    if any(j is None for j in js):
        first_gap = start0 + next(t for t, j in enumerate(js) if j is None)
        # nothing downstream of the first unmapped core base maps: the orthologue UTR ended first
        tail = all(m is None for m in mapping[first_gap:])
        return {"category": "orthologue_utr_ends_before_site" if tail else "core_in_alignment_gap", "ortho_core": None}
    if js != list(range(js[0], js[0] + 6)):
        return {"category": "core_split_by_gap", "ortho_core": None}
    core = ortho_utr[js[0]:js[0] + 6].upper()
    ortho_sites = scan_seed_sites(ortho_utr)
    at = [o for o in ortho_sites if o["utr_start_1based"] - 1 <= js[0] < o["utr_end_1based"]]
    out = {"ortho_core": core, "ortho_core_start_1based": js[0] + 1, "offset_ortho_minus_human": js[0] - start0}
    if core == SEED_CORE:
        out["category"] = "core_conserved"
        out["ortho_site_type"] = at[0]["site_type"] if at else "core only"
        out["class_retained"] = bool(at) and at[0]["site_type"] == site["site_type"]
    else:
        out["category"] = "core_changed"
    return out


def baseline_core_identity(human_utr, ortho_utr, mapping, k=6):
    """Fraction of human k-mer windows whose k aligned bases are contiguous and identical:
    the background level of UTR conservation against which a site's core is judged."""
    h, o = human_utr.upper(), ortho_utr.upper()
    n_ok = n_same = g_ok = g_same = 0
    target_gc = sum(c in "GC" for c in SEED_CORE)
    for i in range(len(h) - k + 1):
        js = mapping[i:i + k]
        if None in js or js != list(range(js[0], js[0] + k)):
            continue
        same = h[i:i + k] == o[js[0]:js[0] + k]
        n_ok += 1
        n_same += same
        if sum(c in "GC" for c in h[i:i + k]) == target_gc:  # same G/C content as the seed core
            g_ok += 1
            g_same += same
    return {"windows_compared": n_ok, "windows_identical": n_same,
            "fraction_identical": round(n_same / n_ok, 4) if n_ok else None,
            "gc_matched_windows_compared": g_ok, "gc_matched_windows_identical": g_same,
            "gc_matched_fraction_identical": round(g_same / g_ok, 4) if g_ok else None}


def binomial_tail(k, n, p):
    from math import comb
    return sum(comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))


def site_level_summary(per_site, p):
    """Core-conservation tallies for one record against the GC-matched background p.
    `evaluable` excludes sites the orthologue record cannot speak to (its UTR ends first).
    The conservative test also counts sites in an alignment gap or split by a gap as NOT
    conserved, which removes the bias from dropping the poorly conserved sites."""
    cats = [v["category"] for v in per_site.values()]
    truncated = cats.count("orthologue_utr_ends_before_site")
    evaluable = len(cats) - truncated
    conserved = cats.count("core_conserved")
    changed = cats.count("core_changed")
    unaligned = evaluable - conserved - changed
    out = {"sites": len(cats), "orthologue_utr_ends_before_site": truncated, "evaluable": evaluable,
           "core_conserved": conserved, "core_changed": changed, "core_unaligned_or_split": unaligned,
           "background_p_gc_matched": p}
    if evaluable and p is not None:
        out["p_conserved_given_aligned_only"] = round(binomial_tail(conserved, conserved + changed, p), 4) if conserved + changed else None
        out["p_conservative_unaligned_counted_as_not_conserved"] = round(binomial_tail(conserved, evaluable, p), 4)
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
                mp = banded_alignment_map(human_utr, utr)
                cache[key] = (mp, baseline_core_identity(human_utr, utr, mp))
            mp, base = cache[key]
            entry["records"].append({
                "accession": r["accession"], "utr3_length": len(utr), "utr3_sha256": key,
                "baseline_6mer_identity": base,
                "site_level_summary": site_level_summary(
                    {f"{h['site_type']}@{h['utr_start_1based']}": posthoc_site(human_utr, h, utr, mp) for h in sites},
                    base["gc_matched_fraction_identical"]),
                "per_site": {f"{h['site_type']}@{h['utr_start_1based']}": posthoc_site(human_utr, h, utr, mp) for h in sites}})
        out.append(entry)
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", required=True)
    parser.add_argument("--map", required=True)
    parser.add_argument("--fetch", action="store_true")
    parser.add_argument("--out")
    parser.add_argument("--null-n", type=int, default=100)
    parser.add_argument("--posthoc", action="store_true", help="add the labelled post-hoc banded-alignment secondary")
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
                "records": [{"accession": r["accession"], "category": c["category"], "identity": c["best_window_identity"],
                             "ortho_site_type": c.get("ortho_site_type"), "offset": c.get("offset_ortho_minus_human")}
                            for r, c in zip(parsed, cats)]}
    summary["per_site_per_species"] = per_site
    if args.posthoc:
        summary["posthoc_banded_alignment"] = {
            "label": "POST HOC, not prespecified; secondary to the primary flank method",
            "scoring": {"match": MATCH, "mismatch": MISMATCH, "gap_open": GAP_OPEN, "gap_extend": GAP_EXT, "band": BAND,
                        "ends": "free trailing gaps"},
            "species": run_posthoc(human_utr, sites, summary["species"], data)}
    if args.out:
        Path(args.out).write_text(json.dumps(summary, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps({k: {s: v["verdict"] for s, v in d.items()} for k, d in per_site.items()}, indent=1))


if __name__ == "__main__":
    main()
