import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from inspect_gse305928 import describe


class GeneCountTests(unittest.TestCase):
    def test_normalizes_and_pairs_by_sample_id(self):
        lines = [
            '96492\t96493\t96496\t96497\t96500\t96501\n',
            'COL5A1\t10\t10\t10\t10\t10\t10\n',
            'COL5A2\t10\t10\t10\t10\t10\t10\n',
            'OTHER\t80\t180\t80\t180\t80\t180\n',
        ]
        result = describe(lines)
        self.assertAlmostEqual(result['COL5A1']['307'], 0.5)
        self.assertAlmostEqual(result['COL5A2']['3159'], 0.5)

    def test_rejects_malformed_rows(self):
        with self.assertRaises(ValueError):
            describe(['96492\n', 'COL5A1\t1\t2\n'])


if __name__ == '__main__':
    unittest.main()
