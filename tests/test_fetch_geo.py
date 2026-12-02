import hashlib
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from fetch_geo import fetch, main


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

    def test_failed_refresh_preserves_manifest_and_referenced_file(self):
        import json

        with tempfile.TemporaryDirectory() as directory:
            destination = Path(directory)
            original = b"^SERIES = GSE117680\noriginal"
            with patch("fetch_geo.urlopen", return_value=Response(original)):
                record = fetch("GSE117680", "self", destination)
            manifest = destination / "manifest.json"
            manifest.write_text(json.dumps([record]))
            refreshed = Response(b"^SERIES = GSE117680\nchanged")
            with patch("sys.argv", ["fetch_geo.py", "--output", directory]), \
                    patch("fetch_geo.urlopen", side_effect=[refreshed, TimeoutError()]):
                with self.assertRaises(TimeoutError):
                    main()
            saved = json.loads(manifest.read_text())[0]
            self.assertEqual(hashlib.sha256((destination / saved["file"]).read_bytes()).hexdigest(), saved["sha256"])

    def test_rejects_unknown_accession(self):
        with self.assertRaises(ValueError):
            fetch("GSE1", "self", Path("."))


if __name__ == "__main__":
    unittest.main()
