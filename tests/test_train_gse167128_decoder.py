import importlib.util
import unittest


@unittest.skipUnless(importlib.util.find_spec("torch"), "run with the pinned CellGemma research environment")
class DecoderModelTests(unittest.TestCase):
    def test_official_shape_and_nonnegative_bounded_output(self):
        import torch

        from scripts.train_gse167128_decoder import ExpressionDecoder

        torch.manual_seed(7)
        model = ExpressionDecoder().eval()
        features = torch.zeros((4, 12), dtype=torch.float32)
        baseline = torch.tensor([0.0, 0.1, 1.0, 10.0], dtype=torch.float32)
        output = model(features, baseline)
        self.assertEqual(tuple(output.shape), (4, 1))
        self.assertTrue(torch.isfinite(output).all())
        self.assertTrue(torch.all(baseline.reshape(-1, 1) + output >= 0))


if __name__ == "__main__":
    unittest.main()
