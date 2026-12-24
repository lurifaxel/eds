import collections
import hashlib
import itertools
import json
from pathlib import Path
import xlrd

def discordant(a, b):
    age1, ext1, frag1 = a
    age2, ext2, frag2 = b
    return (ext1 in ('+', '-') and ext1 == ext2 and frag1 in ('+', '-')
            and frag2 in ('+', '-') and frag1 != frag2)
def comparable(a, b):
    return (a[0] is not None and b[0] is not None and (a[0] >= 18) == (b[0] >= 18)
            and abs(a[0] - b[0]) <= 10)
def main():
    root = Path("data/issue-195-family-discordance")
    p = root / 'MOESM1_ESM.xls'
    assert hashlib.sha256(p.read_bytes()).hexdigest() == 'b0583350b9ae73e06f641bf7e1ae857cfec4457f25672302654acaaa42defb3d'
    s = xlrd.open_workbook(str(p)).sheet_by_name('2017 Criteria')
    assert str(s.cell_value(3, 18)).strip() == 'Skin fragility (or traumatic splitting)'
    families = collections.defaultdict(list)
    missing = collections.Counter()
    for row in range(4, s.nrows):
        if not isinstance(s.cell_value(row, 0), float):
            continue
        fam, age, ext, fragile = (s.cell_value(row, c) for c in (1, 7, 10, 18))
        try:
            age = float(str(age).strip())
        except ValueError:
            age = None
        if ext not in ('+', '-'):
            missing['extensibility'] += 1
        if fragile not in ('+', '-'):
            missing['fragility'] += 1
        if age is None:
            missing['age'] += 1
        families[fam].append((age, ext, fragile))
    raw = sum(any(discordant(a, b) for a, b in itertools.combinations(v, 2)) for v in families.values())
    age_screened = sum(any(discordant(a, b) and comparable(a, b) for a, b in itertools.combinations(v, 2)) for v in families.values())
    assert age_screened <= raw
    (root / 'private-summary.json').write_text(json.dumps({'raw_families': raw, 'age_screened_families': age_screened, 'missing': dict(missing)}))


if __name__ == "__main__":
    main()
