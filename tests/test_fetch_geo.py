import hashlib
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from fetch_geo import fetch


class Response:
    def __init__(self, content):
        self.content = content

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

    def read(self):
        return self.content


class FetchTests(unittest.TestCase):
    def test_saves_valid_record_and_checksum(self):
        content = b"^SERIES = GSE117680\n"
        with tempfile.TemporaryDirectory() as directory, patch("fetch_geo.urlopen", return_value=Response(content)):
            record = fetch("GSE117680", "self", Path(directory))
            self.assertEqual((Path(directory) / record["file"]).read_bytes(), content)
            self.assertEqual(record["sha256"], hashlib.sha256(content).hexdigest())

    def test_rejects_bad_response_without_overwriting(self):
        with tempfile.TemporaryDirectory() as directory, patch("fetch_geo.urlopen", return_value=Response(b"error")):
            path = Path(directory) / "GSE117680_self.soft"
            path.write_text("previous")
            with self.assertRaises(ValueError):
                fetch("GSE117680", "self", Path(directory))
            self.assertEqual(path.read_text(), "previous")

    def test_rejects_unknown_accession(self):
        with self.assertRaises(ValueError):
            fetch("GSE1", "self", Path("."))


if __name__ == "__main__":
    unittest.main()
