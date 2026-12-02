import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from lincs_fibroblast_metadata import summarize


class LincsMetadataTests(unittest.TestCase):
    def test_counts_only_requested_cells_and_compound_perturbations(self):
        lines = [
            'cell_iname\tpert_type\tpert_id\tpert_itime\tis_hiq\tqc_pass\tnsample\tis_exemplar_sig\n',
            'WI38\ttrt_cp\tBRD1\t24 h\t1\t1\t3\t0\n',
            'WI38\ttrt_cp\tBRD1\t24 h\t0\t1\t2\t0\n',
            'WI38\tctl_vehicle\tDMSO\t24 h\t0\t1\t3\t0\n',
            'HA1E\ttrt_cp\tBRD2\t24 h\t1\t1\t3\t0\n',
        ]
        total, cells = summarize(lines)
        self.assertEqual(total, 4)
        self.assertEqual(cells['WI38']['types']['trt_cp'], 2)
        self.assertEqual(cells['WI38']['types']['ctl_vehicle'], 1)
        self.assertEqual(cells['WI38']['unique_pert_ids'], 1)
        self.assertEqual(cells['WI38']['is_hiq']['1'], 1)
        self.assertEqual(cells['1HAE']['unique_pert_ids'], 0)


if __name__ == '__main__':
    unittest.main()
