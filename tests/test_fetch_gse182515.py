import gzip
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import fetch_gse182515


class Response:
    def __init__(self, content):
        self.content = content

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return None

    def read(self):
        return self.content


class FetchGSE182515Tests(unittest.TestCase):
    def setUp(self):
        self.samples = b"".join(
            f"^SAMPLE = {accession}\n".encode()
            for accession in sorted(fetch_gse182515.EXPECTED_SAMPLES)
        )
        self.counts = gzip.compress(b"gene_id,gene_name,patient_1,patient_2,patient_3\n"
                                    b"ENSG1,GENE,10,20,30\n")

    def test_fetch_records_hash_and_rejects_bad_archive(self):
        with tempfile.TemporaryDirectory() as directory:
            record = fetch_gse182515.fetch(
                "foxf2_counts", "https://example.test/counts", "counts.csv.gz", "gzip_csv",
                Path(directory), opener=lambda *args, **kwargs: Response(self.counts)
            )
            saved = (Path(directory) / record["file"]).read_bytes()
            self.assertEqual(hashlib.sha256(saved).hexdigest(), record["sha256"])
            with self.assertRaises(ValueError):
                fetch_gse182515.validate(b"not gzip", "gzip_csv")

    def test_main_archives_all_sources_and_manifest(self):
        series = b"^SERIES = GSE182515\n"
        responses = [series, self.samples, self.counts, self.counts]
        with tempfile.TemporaryDirectory() as directory, \
                patch("fetch_gse182515.urlopen", side_effect=[Response(value) for value in responses]), \
                patch("sys.argv", ["fetch_gse182515.py", "--output", directory,
                                    "--manifest", f"{directory}/manifest.json"]):
            fetch_gse182515.main()
            manifest = json.loads((Path(directory) / "manifest.json").read_text())
        self.assertEqual(manifest["accession"], "GSE182515")
        self.assertEqual({row["name"] for row in manifest["files"]},
                         {row[0] for row in fetch_gse182515.SOURCES})

    def test_bad_sample_map_does_not_replace_existing_manifest(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            original = '{"previous": true}\n'
            (output / "manifest.json").write_text(original)
            responses = [Response(b"^SERIES = GSE182515\n"),
                         Response(b"^SAMPLE = GSM0000000\n")]
            with patch("fetch_gse182515.urlopen", side_effect=responses), \
                    patch("sys.argv", ["fetch_gse182515.py", "--output", directory,
                                        "--manifest", f"{directory}/manifest.json"]):
                with self.assertRaises(ValueError):
                    fetch_gse182515.main()
            self.assertEqual((output / "manifest.json").read_text(), original)


if __name__ == "__main__":
    unittest.main()
