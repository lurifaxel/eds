import csv
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / 'research' / 'gse56741-results'

class GSE56741AnalysisTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not (RESULTS / 'manifest.json').exists():
            raise unittest.SkipTest('Run scripts/analyze_gse56741_ascorbate.py first')

    def rows(self, name):
        with open(RESULTS / name, newline='') as f:
            return list(csv.DictReader(f))

    def test_sample_crosswalk_and_flags(self):
        rows = self.rows('sample_map.csv')
        self.assertEqual(len(rows), 23)
        self.assertEqual(sum(r['disease']=='healthy' and r['treatment']=='ascorbate' for r in rows), 5)
        self.assertEqual(sum(r['disease']=='UCMD' and r['treatment']=='ascorbate' for r in rows), 6)
        self.assertEqual(sum(r['publication_flagged']=='True' for r in rows), 3)
        p4 = [r for r in rows if r['pair_id']=='P4']
        self.assertEqual(len(p4), 2)
        self.assertTrue(all(r['publication_flagged']=='True' for r in p4))
        self.assertEqual(sum(r['pair_id']=='C7' for r in rows), 1)

    def test_exact_probe_targets_and_descriptive_only(self):
        probes = self.rows('probe_map.csv')
        counts = {}
        for row in probes: counts[row['gene']] = counts.get(row['gene'], 0)+1
        self.assertEqual(counts, {'COL5A1':4,'COL5A2':6,'COL1A1':5,'COL1A2':6,'COL3A1':5,'COL6A1':6,'COL6A2':4,'COL6A3':3})
        summaries = self.rows('probe_summaries.csv')
        self.assertEqual(len(summaries), 78)
        self.assertTrue(all('p_value' not in row and 'q_value' not in row for row in summaries))
        self.assertTrue(all(int(r['n_pairs']) == (5 if r['disease']=='healthy' else 6) for r in summaries))
        self.assertTrue(all(int(r['unflagged_n_pairs']) == (5 if r['disease']=='healthy' else 5) for r in summaries))

if __name__ == '__main__': unittest.main()
