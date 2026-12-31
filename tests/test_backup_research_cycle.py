import os
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import Mock
import zipfile
import io

from scripts import backup_research_cycle as backup


class BackupTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(tmp.name)
        self.store = Path("cache")
        self.store.mkdir()
        self.file = Path("research/report.md")
        self.file.parent.mkdir()
        self.file.write_text("Aggregate")
        self.files = backup.approve(self.store, [str(self.file)])
        self.api = Mock()
        self.info = SimpleNamespace(sha="first", private=True, id=backup.REPO, siblings=[])
        self.api.dataset_info.return_value = self.info

    def test_pins(self):
        self.file.write_text("unreviewed")
        with zipfile.ZipFile(io.BytesIO(backup.snapshot(self.store, self.files))) as archive:
            self.assertEqual(archive.read(str(self.file)), b"Aggregate")
        (self.store / self.files[str(self.file)]).write_text("changed")
        with self.assertRaises(ValueError):
            backup.snapshot(self.store, self.files)

    def test_scope(self):
        Path("research/link.md").symlink_to("report.md")
        for path in ["data/private/audit.json", "../research/report.md", "research/link.md",
                     "data/issue-12-test/raw.csv", ".env"]:
            with self.assertRaises(ValueError):
                backup.approve(self.store, [path])
        self.file.write_text("a" + "@example.org")
        with self.assertRaises(ValueError):
            backup.approve(self.store, [str(self.file)])

    def test_public(self):
        self.info.private = False
        with self.assertRaises(RuntimeError):
            backup.sync(self.api, self.store, self.files, SimpleNamespace)
        self.api.create_commit.assert_not_called()

    def test_restore_and_repeat(self):
        remote = {}

        def commit(**kwargs):
            self.assertEqual(kwargs["parent_commit"], "first")
            for op in kwargs["operations"]:
                remote[op.path_in_repo] = op.path_or_fileobj
            self.info.siblings = [SimpleNamespace(rfilename=p) for p in remote]
            self.info.sha = "second"
            return SimpleNamespace(oid="second")

        def download(repo, filename, cache_dir, revision, **kwargs):
            self.assertEqual(revision, "second")
            path = Path(cache_dir) / "download"
            path.write_bytes(remote[filename])
            return path

        self.api.create_commit.side_effect = commit
        self.api.hf_hub_download.side_effect = download
        for _ in range(2):
            backup.sync(self.api, self.store, self.files, SimpleNamespace)
        self.api.create_commit.assert_called_once()
        remote[next(p for p in remote if p.endswith(".zip"))] = b"corrupt"
        with self.assertRaises(RuntimeError):
            backup.sync(self.api, self.store, self.files, SimpleNamespace)
