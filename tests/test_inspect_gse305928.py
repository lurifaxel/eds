import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from inspect_gse305928 import describe, describe_conditions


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

    def test_reports_recovery_labels_as_descriptive_ratios(self):
        samples = ['96492', '96493', '96494', '96495',
                   '96496', '96497', '96498', '96499',
                   '96500', '96501', '96502', '96503']
        lines = ['\t'.join(samples) + '\n']
        lines.append('COL5A1\t10\t20\t15\t30\t10\t20\t15\t30\t10\t20\t15\t30\n')
        lines.append('COL5A2\t10\t20\t15\t30\t10\t20\t15\t30\t10\t20\t15\t30\n')
        lines.append('OTHER\t90\t80\t85\t70\t90\t80\t85\t70\t90\t80\t85\t70\n')
        result = describe_conditions(lines)
        row = result['COL5A1']['307']
        self.assertAlmostEqual(row['ratio_to_DMSO']['LatA_24h'], 11 / 6)
        self.assertAlmostEqual(row['ratio_to_DMSO']['GEO_rec2h_label'], 33 / 23)
        self.assertAlmostEqual(row['ratio_to_DMSO']['GEO_rec8h_label'], 33 / 13)
        self.assertAlmostEqual(result['COL5A2']['3159']['cpm']['DMSO'], 10 / 110 * 1_000_000)


if __name__ == '__main__':
    unittest.main()
