"""Fetch masked canonical cDNA from live Ensembl REST and extract trailing lowercase bases.

Usage: python3 -I scripts/fetch_issue70_utr3.py public_ids.txt output.fa
Supply one public human Ensembl gene ID per line. IDs are sent to Ensembl.
Never supply a private workbook or a list derived from it.
The live service can change. Archive release metadata and checksums locally.
"""
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

API = 'https://rest.ensembl.org'


def post(path, body):
    for attempt in range(6):
        try:
            req = urllib.request.Request(API + path, data=json.dumps(body).encode(),
                                         headers={'Content-Type': 'application/json', 'Accept': 'application/json'})
            return json.loads(urllib.request.urlopen(req, timeout=180).read())
        except Exception as e:
            print('retry', path, e, flush=True)
            time.sleep(3 * (attempt + 1))
    raise RuntimeError('failed ' + path)


def main(source, output):
    ids = sorted(set(Path(source).read_text(encoding="ascii").split()))
    if not ids or not all(re.fullmatch(r"ENSG[0-9]{11}", gene) for gene in ids):
        raise ValueError("Expected public, unversioned human Ensembl gene IDs")
    print(len(ids), 'gene ids', flush=True)

    canon = {}
    for i in range(0, len(ids), 1000):
        d = post('/lookup/id', {'ids': ids[i:i + 1000]})
        for g, v in d.items():
            if v and v.get('canonical_transcript') and v.get('biotype'):
                canon[g] = (v['canonical_transcript'].split('.')[0], v.get('display_name', ''), v['biotype'])
        print('lookup', i + 1000, len(canon), flush=True)

    tx2g = {t: g for g, (t, _, _) in canon.items()}
    txs = sorted(tx2g)
    with open(output, 'x') as fh:
        for i in range(0, len(txs), 50):
            d = post('/sequence/id', {'ids': txs[i:i + 50], 'type': 'cdna', 'mask_feature': 1})
            for e in d:
                t = e['id'].split('.')[0]; g = tx2g.get(t)
                if not g: continue
                s = e['seq']
                has_cds = any(c.isupper() for c in s)
                m = re.search('[acgtn]+$', s) if has_cds else None
                utr = m.group().upper() if m else ''
                fh.write(f'>{g}|{t}|{canon[g][1]}|{canon[g][2]}\n{utr}\n')
            if i % 1000 == 0:
                print('seq', i, flush=True)
            time.sleep(0.1)
    print('done', flush=True)


if __name__ == "__main__":
    main(*sys.argv[1:])
