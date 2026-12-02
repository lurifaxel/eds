import io
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from inspect_gse45564 import describe


class GeneSignalTests(unittest.TestCase):
    def setUp(self):
        self.matrix = ('!series_matrix_table_begin\n'
                       'ID_REF\tGSM1109796\tGSM1109793\tGSM1109794\tGSM1109795\tGSM1109797\tGSM1109798\n'
                       '8159142\t2\t1\t1\t1\t2\t2\n'
                       '8057620\t3\t1\t1\t1\t3\t3\n'
                       '123\t2\t1\t1\t1\t2\t2\n'
                       '124\t4\t1\t1\t1\t4\t4\n')
        self.annotation = ('!platform_table_begin\nID\tGene symbol\n'
                           '8159142\tCOL5A1\n8057620\tCOL5A2\n'
                           '123\tCOL1A2///COL1A2\n124\tPNLIP///COL1A2\n!platform_table_end\n')

    def test_orders_samples_and_computes_log_ratio(self):
        result = describe(io.StringIO(self.matrix), io.StringIO(self.annotation))
        self.assertEqual(result['COL5A1']['control_log2'], [1, 1, 1])
        self.assertEqual(result['COL5A2']['ratio_of_geometric_means'], 4)
        self.assertEqual(result['COL5A2']['leave_one_per_group_range_log2'], [2, 2])
        self.assertEqual(result['COL1A2:123']['ratio_of_geometric_means'], 2)
        self.assertNotIn('COL1A2:124', result)

    def test_rejects_bad_annotation_or_missing_sample(self):
        with self.assertRaises(ValueError):
            describe(io.StringIO(self.matrix), io.StringIO(self.annotation.replace('COL5A1', 'OTHER')))
        with self.assertRaises(ValueError):
            describe(io.StringIO(self.matrix.replace('GSM1109798', 'GSM9999999')),
                     io.StringIO(self.annotation))


if __name__ == '__main__':
    unittest.main()
