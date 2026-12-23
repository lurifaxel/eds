"""miR-29 seed-site analysis for the miRCLIP workbook. Standard library only.

Usage: python3 -I scripts/analyze_issue70_mirclip_seed_signal.py workbook.xlsx utr3.fa
utr3.fa: local FASTA of canonical-transcript 3'UTRs, header ">gene|transcript|symbol".

miR-29a/b/c share seed AGCACCA (nt 2-8). Target-site definitions (TargetScan convention, mRNA 5'->3'):
  8mer    TGGTGCTA
  7mer-m8 TGGTGCT  (not followed by A)
  7mer-A1 GGTGCTA  (not preceded by T)
  6mer    GGTGCT   (neither of the above)
"""
import sys, math, random, statistics, importlib.util, os

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('ra', os.path.join(HERE, 'analyze_issue70_mirclip_workbook.py'))
ra = importlib.util.module_from_spec(spec); spec.loader.exec_module(ra)

SEED7 = 'TGGTGCT'
GENES = ['COL5A1', 'COL5A2', 'COL1A1', 'COL1A2', 'COL3A1']


def read_fasta(path):
    seqs, cur, buf = {}, None, []
    with open(path) as stream:
        for line in stream:
            line = line.strip()
            if line.startswith('>'):
                if cur: seqs.setdefault(cur[0], []).append((cur[1], cur[2], ''.join(buf)))
                cur = line[1:].split('|') + ['', '']
                buf = []
            elif line:
                buf.append(line)
    if cur: seqs.setdefault(cur[0], []).append((cur[1], cur[2], ''.join(buf)))
    out = {}
    for g, lst in seqs.items():
        good = [x for x in lst if x[2] and 'unavailable' not in x[2].lower()]
        if good:
            out[g] = max(good, key=lambda x: len(x[2]))  # canonical; longest if several
    return out


def count(s, m):
    n, i = 0, s.find(m)
    while i != -1:
        n += 1; i = s.find(m, i + 1)
    return n


def site_types(s, core7=SEED7):
    """Count 8mer, 7mer-m8, 7mer-A1, 6mer for a 7-nt m8 core (e.g. TGGTGCT)."""
    core6 = core7[1:]
    n8 = count(s, core7 + 'A')
    n7m8 = count(s, core7) - n8
    a1 = count(s, core6 + 'A')
    n7a1 = a1 - n8  # GGTGCTA preceded by T is the 8mer
    n6 = count(s, core6) - n8 - n7m8 - n7a1
    return n8, n7m8, n7a1, n6


def mwu(x, y):
    """Mann-Whitney U, normal approximation with tie correction. Returns (AUC = P(x>y) + P(x=y)/2, z, two-sided p)."""
    if not x or not y:
        return math.nan, math.nan, math.nan
    allv = sorted([(v, 0) for v in x] + [(v, 1) for v in y])
    ranks, i, ties = {}, 0, 0.0
    r = [0.0] * len(allv)
    while i < len(allv):
        j = i
        while j + 1 < len(allv) and allv[j + 1][0] == allv[i][0]: j += 1
        avg = (i + j) / 2 + 1
        for k in range(i, j + 1): r[k] = avg
        t = j - i + 1; ties += t ** 3 - t
        i = j + 1
    n1, n2 = len(x), len(y)
    R1 = sum(r[k] for k in range(len(allv)) if allv[k][1] == 0)
    U = R1 - n1 * (n1 + 1) / 2
    N = n1 + n2
    sd = math.sqrt(n1 * n2 / 12 * ((N + 1) - ties / (N * (N - 1))))
    if not sd:
        return 0.5, 0.0, 1.0
    z = (U - n1 * n2 / 2) / sd
    p = math.erfc(abs(z) / math.sqrt(2))
    return U / (n1 * n2), z, p


def spearman(x, y):
    if len(x) < 2 or len(set(x)) == 1 or len(set(y)) == 1:
        return math.nan
    return statistics.correlation(x, y, method="ranked")


def main(xlsx, fa):
    utr = read_fasta(fa)
    rows = ra.read_sheet(xlsx, 'miRCLIP')[1:]
    print(f'3\'UTRs fetched for {len(utr)} genes; workbook rows {len(rows)}')

    # --- 1. calibration against Over50normInput motif columns ---
    o50 = ra.read_sheet(xlsx, 'Over50normInput')
    print('\nCalibration vs Over50normInput (workbook G/H/I/J = aTGGTGCTa/TGGTGCTa/aTGGTGCT/TGGTGCT):')
    print('gene | workbook | canonical 3\'UTR counts of the same strings | 3\'UTR length')
    for n, r in o50[1:]:
        if not r.get('C'): continue
        g = r['B']; wb = [r.get(c) for c in 'GHIJ']
        u = utr.get(g)
        if u:
            s = u[2].upper()
            mine = [count(s, m.upper()) for m in ('aTGGTGCTa', 'TGGTGCTa', 'aTGGTGCT', 'TGGTGCT')]
            print(f'{r["C"]} | {wb} | {mine} | {len(s)}')
        else:
            print(f'{r["C"]} | {wb} | no UTR')

    # --- 2. collagens ---
    print('\nCollagens (canonical 3\'UTR): 8mer, 7mer-m8, 7mer-A1, 6mer, length, transcript')
    for g in GENES + ['COL5A3', 'COL4A1', 'COL4A2', 'COL15A1', 'ELN', 'FBN1']:
        hit = [r for _, r in rows if r.get('C') == g]
        gid = hit[0]['B'] if hit else None
        if gid is None:
            # look up by symbol in fasta
            for k, v in utr.items():
                if v[1] == g: gid = k
        u = utr.get(gid)
        if u:
            print(g, site_types(u[2].upper()), len(u[2]), u[0], 'in workbook' if hit else 'not in workbook')

    # --- 3. genome-wide: does enrichment track seed sites? ---
    recs = []
    for _, r in rows:
        u = utr.get(r.get('B'))
        if not u: continue
        s = u[2].upper()
        T, U = ra.f(r, 'T') or 0.0, ra.f(r, 'U') or 0.0
        recs.append(dict(g=r.get('C'), s=s, L=len(s), am=ra.f(r, 'AM'), spec=ra.f(r, 'AF') - ra.f(r, 'Y'),
                         rat=math.log2((U + 1) / (T + 1)), base=ra.f(r, 'AL')))
    print(f'\nGenome-wide: {len(recs)} workbook genes with a canonical 3\'UTR')

    def has_site(s, core):
        n8, n7, a1, _ = site_types(s, core)
        return (n8 + n7 + a1) > 0

    for label, sub in (('all genes', recs), ('baseMean >= 50', [x for x in recs if x['base'] >= 50])):
        site = [x for x in sub if has_site(x['s'], SEED7)]
        none = [x for x in sub if not has_site(x['s'], SEED7)]
        print(f'\n[{label}] with >=1 7mer/8mer site: {len(site)}; without: {len(none)}')
        if not site or not none:
            print("No comparison possible")
            continue
        for key, name in (('am', 'AM (CLIP vs input)'), ('spec', 'AF-Y (bead-corrected)'), ('rat', 'CLIP vs 409 IP')):
            a, b = [x[key] for x in site], [x[key] for x in none]
            auc, z, p = mwu(a, b)
            print(f'  {name}: median site {statistics.median(a):.3f} vs none {statistics.median(b):.3f}; '
                  f'AUC {auc:.3f}, z {z:.2f}, p {p:.2e}')

    # --- 4. control: same test with shuffled 7mer cores, and UTR-length confound ---
    print('\nControl: AUC (site vs no site, CLIP vs 409 IP, baseMean>=50) for the real core vs 30 shuffled cores')
    sub = [x for x in recs if x['base'] >= 50]
    if not sub:
        return

    def auc_for(core, key='rat'):
        a = [x[key] for x in sub if has_site(x['s'], core)]
        b = [x[key] for x in sub if not has_site(x['s'], core)]
        return mwu(a, b)[0], len(a)
    real = {k: auc_for(SEED7, k)[0] for k in ('am', 'spec', 'rat')}
    rnd = random.Random(29)
    ctrl = []
    seen = {SEED7}
    while len(ctrl) < 30:
        c = ''.join(rnd.sample(SEED7, 7))
        if c in seen: continue
        seen.add(c)
        ctrl.append((c, {k: auc_for(c, k)[0] for k in ('am', 'spec', 'rat')}))
    for k in ('am', 'spec', 'rat'):
        vals = sorted(v[k] for _, v in ctrl if math.isfinite(v[k]))
        if not vals or not math.isfinite(real[k]):
            print(f"  {k}: insufficient groups for shuffle comparison")
            continue
        above = sum(1 for v in vals if v >= real[k])
        print(f'  {k}: real {real[k]:.3f}; shuffled median {statistics.median(vals):.3f}, '
              f'range {vals[0]:.3f}-{vals[-1]:.3f}; {above}/{len(vals)} shuffled >= real')

    # UTR length vs enrichment (Spearman via ranks)
    for k in ('am', 'spec', 'rat'):
        print(f'  Spearman(3\'UTR length, {k}) baseMean>=50: {spearman([x["L"] for x in sub], [x[k] for x in sub]):.3f}')

    # length-matched: compare within UTR-length quintiles
    print('\nLength-stratified (baseMean>=50), CLIP vs 409 IP: AUC site vs none within 3\'UTR-length quintiles')
    sub_sorted = sorted(sub, key=lambda x: x['L'])
    q = len(sub_sorted) // 5
    for i in range(5):
        chunk = sub_sorted[i * q:(i + 1) * q if i < 4 else len(sub_sorted)]
        a = [x['rat'] for x in chunk if has_site(x['s'], SEED7)]
        b = [x['rat'] for x in chunk if not has_site(x['s'], SEED7)]
        if len(a) > 5 and len(b) > 5:
            auc, z, p = mwu(a, b)
            print(f'  Q{i+1} len {chunk[0]["L"]}-{chunk[-1]["L"]}: n site {len(a)}, none {len(b)}, AUC {auc:.3f}, p {p:.2e}')

    # top CLIP-vs-IP genes: fraction with sites
    print('\nFraction with >=1 7mer/8mer site among top-N by CLIP vs 409 IP (baseMean>=50):')
    srt = sorted(sub, key=lambda x: -x['rat'])
    base_frac = sum(has_site(x['s'], SEED7) for x in sub) / len(sub)
    for N in (25, 50, 100, len(srt) // 2):
        if not 0 < N <= len(srt):
            continue
        fr = sum(has_site(x['s'], SEED7) for x in srt[:N]) / N
        print(f'  top {N} of {len(srt)}: {fr:.3f} (background {base_frac:.3f})')

    # where do the collagens sit among expressed genes on CLIP vs 409 IP?
    print('\nCollagen rank on CLIP vs 409 IP among baseMean>=50 genes (1 = most enriched):')
    for i, x in enumerate(srt):
        if x['g'] in GENES:
            print(f"  {x['g']}: {i + 1} of {len(srt)}, log2 {x['rat']:.3f}, 7/8mer sites {sum(site_types(x['s'])[:3])}")


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
