import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from geo_cel_scan_dates import KEY, scan_date


class ScanDateTests(unittest.TestCase):
    def test_reads_length_prefixed_scan_date(self):
        value = '2016-06-08T09:48:22Z'.encode('utf-16-be')
        self.assertEqual(scan_date(b'prefix' + KEY + len(value).to_bytes(4, 'big') + value),
                         '2016-06-08T09:48:22Z')

    def test_rejects_missing_or_truncated_date(self):
        for header in (b'', KEY + (40).to_bytes(4, 'big') + b'\x00'):
            with self.subTest(header=header), self.assertRaises((ValueError, UnicodeDecodeError)):
                scan_date(header)

class ScanEvidenceTests(unittest.TestCase):
    def test_inventory_and_header_dates_preserve_group_confounding(self):
        import csv

        root = Path(__file__).resolve().parents[1] / 'research'
        with (root / 'gse117680-cel-scan-dates.csv').open(newline='') as file:
            headers = {row['sample']: row['scan_date'] for row in csv.DictReader(file)}
        with (root / 'geo-sample-inventory.csv').open(newline='') as file:
            rows = [row for row in csv.DictReader(file) if row['dataset'] == 'GSE117680']
        self.assertEqual(len(headers), 13)
        self.assertEqual(len(rows), 13)
        self.assertEqual({row['accession'] for row in rows}, set(headers))
        for row in rows:
            self.assertEqual(row['cel_scan_date_utc'], headers[row['accession']])
        cases = {row['cel_scan_date_utc'][:10] for row in rows if row['group_or_genotype'] == 'cEDS patients'}
        controls = {row['cel_scan_date_utc'][:10] for row in rows if row['group_or_genotype'] == 'healthy'}
        self.assertEqual(cases, {'2016-06-08'})
        self.assertEqual(controls, {'2012-10-05', '2014-09-02'})
        self.assertTrue(cases.isdisjoint(controls))


if __name__ == '__main__':
    unittest.main()
