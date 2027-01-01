"""Run from root with Python 3 and xlrd==2.0.1. Aggregate release only."""
from collections import Counter
import hashlib
from pathlib import Path
import random
import xlrd

if not __debug__:
    raise RuntimeError("Run without optimization so input checks remain active")

raw = Path("data/issue-233-audit/a").read_bytes()
assert hashlib.sha256(raw).hexdigest() == "b0583350b9ae73e06f641bf7e1ae857cfec4457f25672302654acaaa42defb3d"
sheet = xlrd.open_workbook(file_contents=raw).sheet_by_name("2017 Criteria")
assert sheet.row_values(3)[16:19:2] == ["Easy bruising", "Skin fragility (or traumatic splitting)"]
rows = [sheet.row_values(i) for i in range(4, 79)]
families = list(dict.fromkeys(r[1] for r in rows))
assert len(families) == 44 and len({r[0] for r in rows}) == 75
assert all(r[j] in ("+", "-") for r in rows for j in (16,18))
assert [sum(r[j]=="+" for r in rows) for j in (16,18)] == [65,67]
pairs = ["++", "+-", "-+", "--"]
counts = Counter(r[16]+r[18] for r in rows)
rng = random.Random(233)
blocks = {f:[r[16]+r[18] for r in rows if r[1]==f] for f in families}
draws = []
for _ in range(10000):
    sample = [p for f in rng.choices(families,k=44) for p in blocks[f]]
    draws.append([sample.count(p)/len(sample) for p in pairs])
if min(counts[p] for p in pairs) >= 5:
    for p, values in zip(pairs, zip(*draws)):
        print(p, counts[p], [round(sorted(values)[j],2) for j in (249,9749)])
else:
    print("suppressed", sum(counts[p] for p in ("+-","-+")) >= 5 and counts["+-"] > 0)
subsets = ([r for r in rows if r[8]=="P"], [r for r in rows if float(r[7])<18], [r for r in rows if float(r[7])>=18])
print("all sensitivity strata reach five discordances", all(sum(r[16]!=r[18] for r in subset)>=5 for subset in subsets))
