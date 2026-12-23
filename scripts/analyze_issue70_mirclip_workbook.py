"""Local miR-CLIP workbook analysis. Keep stdout in owner-only local storage.

Usage: python3 -I scripts/analyze_issue70_mirclip_workbook.py workbook.xlsx
Intervals model counting uncertainty only. They cannot establish biological reproducibility.
"""
import sys, zipfile, re, math, statistics
import xml.etree.ElementTree as ET

NS = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
RNS = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'
GENES = ['COL5A1', 'COL5A2', 'COL1A1', 'COL1A2', 'COL3A1']


def col_idx(c):
    n = 0
    for ch in c:
        n = n * 26 + ord(ch) - 64
    return n - 1


def read_sheet(path, want):
    with zipfile.ZipFile(path) as z:
        return _read_sheet(z, want)


def _read_sheet(z, want):
    ss = []
    for _, el in ET.iterparse(z.open('xl/sharedStrings.xml')):
        if el.tag == NS + 'si':
            ss.append(''.join(t.text or '' for t in el.iter(NS + 't')))
            el.clear()
    wb = ET.parse(z.open('xl/workbook.xml')).getroot()
    rels = {r.get('Id'): r.get('Target') for r in ET.parse(z.open('xl/_rels/workbook.xml.rels')).getroot()}
    target = None
    for s in wb.iter(NS + 'sheet'):
        if s.get('name') == want:
            target = rels[s.get(RNS + 'id')].lstrip('/')
            target = target if target.startswith('xl/') else 'xl/' + target
    if target is None:
        raise ValueError(f"Missing sheet {want}")
    rows = []
    for _, el in ET.iterparse(z.open(target)):
        if el.tag == NS + 'row':
            r = {}
            for c in el.iter(NS + 'c'):
                col = re.match(r'[A-Z]+', c.get('r')).group()
                v = c.find(NS + 'v')
                if c.get('t') == 's' and v is not None:
                    val = ss[int(v.text)]
                else:
                    val = v.text if v is not None else None
                r[col] = val
            rows.append((int(el.get('r')), r))
            el.clear()
    return rows


def f(r, c):
    v = r.get(c)
    return float(v) if v not in (None, '') else None


def percentile(sorted_vals, p):
    # linear interpolation (same as numpy default / Excel PERCENTILE.INC)
    k = (len(sorted_vals) - 1) * p
    lo, hi = math.floor(k), math.ceil(k)
    return sorted_vals[lo] + (sorted_vals[hi] - sorted_vals[lo]) * (k - lo)


def pct_rank(vals, x):
    # % of genes with a value strictly below x
    return 100.0 * sum(1 for v in vals if v < x) / len(vals)


def rank_desc(vals, x):
    # 1 = highest
    return 1 + sum(1 for v in vals if v > x)


# --- exact binomial (Clopper-Pearson) for ratio of two Poisson counts ---
def binom_cdf(k, n, p):
    if p <= 0: return 1.0
    if p >= 1: return 0.0 if k < n else 1.0
    s = 0.0
    lp, lq = math.log(p), math.log1p(-p)
    for i in range(0, k + 1):
        s += math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) + i * lp + (n - i) * lq)
    return min(s, 1.0)


def solve(fn, target):
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if fn(mid) > target: lo = mid
        else: hi = mid
    return (lo + hi) / 2


def poisson_ratio_ci(a, b, alpha=0.05):
    """95% CI for lambda_a/lambda_b given counts a, b (conditional binomial, Clopper-Pearson)."""
    n = a + b
    # lower: smallest p with P(X>=a) = alpha/2 ; upper: largest p with P(X<=a) = alpha/2
    if a == 0:
        p_lo = 0.0
    else:
        lo, hi = 0.0, 1.0
        for _ in range(200):
            mid = (lo + hi) / 2
            if 1 - binom_cdf(a - 1, n, mid) < alpha / 2: lo = mid
            else: hi = mid
        p_lo = (lo + hi) / 2
    if a == n:
        p_hi = 1.0
    else:
        p_hi = solve(lambda p: binom_cdf(a, n, p), alpha / 2)
    to_ratio = lambda p: p / (1 - p) if p < 1 else float('inf')
    return to_ratio(p_lo), to_ratio(p_hi)


def log2_ratio(value):
    return math.log2(value) if value else -math.inf


def main(path):
    rows = read_sheet(path, 'miRCLIP')
    hdr, data = rows[0][1], rows[1:]
    print('Header blocks:', {c: hdr.get(c) for c in ('W', 'AD', 'AK')})
    labels = [v for v in hdr.values() if v and '_vs_' in v.replace('_cs_', '_vs_')]
    print('Comparison labels in header:', labels)

    AM, SPEC, RAT = [], [], []
    rec = {}
    for n, r in data:
        am, af, y = f(r, 'AM'), f(r, 'AF'), f(r, 'Y')
        T, U = f(r, 'T') or 0.0, f(r, 'U') or 0.0
        AM.append(am)
        spec = af - y
        SPEC.append(spec)
        rat = log2_ratio((U + 1) / (T + 1))  # pseudocount 1 on normalised values, genome-wide ranking only
        RAT.append(rat)
        if r.get('C') in GENES:
            rec[r['C']] = dict(row=n, r=r, am=am, af=af, y=y, spec=spec, T=T, U=U, rat_pc=rat,
                               rat=(U / T if T else (math.inf if U else math.nan)))

    # size factors (raw / normalised), from any gene with counts
    sf = {}
    for c_raw, c_norm in (('K', 'Q'), ('L', 'R'), ('M', 'S'), ('N', 'T'), ('O', 'U')):
        vals = [f(r, c_raw) / f(r, c_norm) for _, r in data if f(r, c_norm)]
        sf[c_raw] = statistics.median(vals)
    print('Size factors (raw/norm) K..O:', {k: round(v, 6) for k, v in sf.items()})

    for name, vals in (('AM', AM), ('specific = AF - Y', SPEC), ('log2((U+1)/(T+1))', RAT)):
        s = sorted(vals)
        print(f'\nDistribution of {name} (n={len(s)}):')
        for p in (0.25, 0.5, 0.75, 0.9, 0.95, 0.99):
            print(f'  p{int(p*100)}: {percentile(s, p):.4f}')
        print(f'  min {s[0]:.4f} max {s[-1]:.4f} mean {statistics.fmean(s):.4f}')

    print('\nPer gene:')
    for g in GENES:
        d = rec[g]; r = d['r']
        raw = {c: int(float(r[c])) for c in 'KLMNO'}
        # Poisson CI on miRCLIP/409_Input (O vs L), scaled by size factors -> normalised ratio
        lo, hi = poisson_ratio_ci(raw['O'], raw['L'])
        scale = sf['L'] / sf['O']
        lo_n, hi_n = lo * scale, hi * scale
        # Poisson CI on miRCLIP/409_IP1 (O vs N)
        lo2, hi2 = poisson_ratio_ci(raw['O'], raw['N'])
        scale2 = sf['N'] / sf['O']
        # Poisson CI on 409_IP1/409_Input (N vs L) and Mock_IP1/Mock_Input (M vs K)
        lo3, hi3 = poisson_ratio_ci(raw['N'], raw['L']); s3 = sf['L'] / sf['N']
        lo4, hi4 = poisson_ratio_ci(raw['M'], raw['K']); s4 = sf['K'] / sf['M']
        print(f"{g} row {d['row']} raw K/L/M/N/O {raw}")
        print(f"   AM {d['am']:.4f} (x{2**d['am']:.2f}) pct {pct_rank(AM, d['am']):.1f} rank {rank_desc(AM, d['am'])}")
        print(f"   AF {d['af']:.4f}  Y {d['y']:.4f}  specific {d['spec']:.4f} (x{2**d['spec']:.2f}) "
              f"pct {pct_rank(SPEC, d['spec']):.1f} rank {rank_desc(SPEC, d['spec'])}")
        print(f"   U/T {d['rat']:.4f} log2 {log2_ratio(d['rat']):.4f}  log2((U+1)/(T+1)) {d['rat_pc']:.4f} "
              f"pct {pct_rank(RAT, d['rat_pc']):.1f} rank {rank_desc(RAT, d['rat_pc'])}")
        print(f"   95% Poisson CI miRCLIP/409_Input (normalised): {lo_n:.2f} - {hi_n:.2f}  "
              f"log2 {log2_ratio(lo_n):.2f} - {log2_ratio(hi_n):.2f}")
        print(f"   95% Poisson CI miRCLIP/409_IP1  (normalised): {lo2*scale2:.2f} - {hi2*scale2:.2f}  "
              f"log2 {log2_ratio(lo2*scale2):.2f} - {log2_ratio(hi2*scale2):.2f}")
        print(f"   95% Poisson CI 409_IP1/409_Input: log2 {log2_ratio(lo3*s3):.2f} - {log2_ratio(hi3*s3):.2f}; "
              f"Mock_IP1/Mock_Input: log2 {log2_ratio(lo4*s4):.2f} - {log2_ratio(hi4*s4):.2f}")


if __name__ == '__main__':
    main(sys.argv[1])
