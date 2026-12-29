"""Offline tests for the Hugging Face backup of the COL5A1 scan.

Nothing here contacts Hugging Face. The point of the tests is the selection, the
refusal and the visibility rule: that the script uploads exactly the scan's own public
outputs, fails rather than skips when asked to reach somewhere it should not, and never
publishes unless told to. Written with unittest so `python3 -m unittest discover -s tests`
runs them.
"""

import contextlib
import gzip
import hashlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import backup_scan_to_huggingface as hf  # noqa: E402


class ScanDirectoryCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.tmp = Path(self._tmp.name)
        self.scan = self.tmp / "volume"
        (self.scan / "inputs").mkdir(parents=True)
        for position in (134641724, 134643724):
            (self.scan / f"block_{position}.jsonl").write_text(
                json.dumps({"position": position, "ref": "A", "alt": "T",
                            "acceptor_gain": 0.1, "donor_gain": 0.2}) + "\n")
        (self.scan / "clinvar_col5a1.jsonl").write_text('{"position": 1}\n')
        (self.scan / "all_annotated_exons.json").write_text("[[1, 2]]")
        (self.scan / "clinvar_crossref.json").write_text('{"groups": {}}')
        (self.scan / "inputs" / "col5a1_gene_window_wide.fa").write_text(">w\nACGT\n")

    def names(self):
        return {p.name for p in hf.collect_files(self.scan)}



class PrivatePathTests(unittest.TestCase):
    def test_macos_system_prefix_does_not_hide_private_subdirectories(self):
        with mock.patch.object(hf.sys, "platform", "darwin"):
            self.assertFalse(hf.has_private_component(Path("/private/var/tmp/fixture")))
            self.assertFalse(hf.has_private_component(Path("/private/tmp/fixture")))
            self.assertTrue(hf.has_private_component(Path("/private/var/tmp/private/fixture")))
            self.assertTrue(hf.has_private_component(Path("/Users/example/private/fixture")))
            self.assertTrue(hf.has_private_component(Path("/private/var/root/fixture")))
            self.assertTrue(hf.has_private_component(Path("/private/var/db/fixture")))
            self.assertFalse(hf.has_private_component(Path("/private/var/folders/ab/T/fixture")))

    def test_other_platforms_do_not_ignore_private(self):
        with mock.patch.object(hf.sys, "platform", "linux"):
            self.assertTrue(hf.has_private_component(Path("/private/var/tmp/fixture")))


    def test_resolved_temporary_tree_preserves_private_and_symlink_checks(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            scan = root / "scan"
            scan.mkdir()
            allowed = scan / "block_1.jsonl"
            allowed.write_text("{}")
            hf.refuse_restricted([allowed], scan)
            private = scan / "private"
            private.mkdir()
            protected = private / "data.jsonl"
            protected.write_text("{}")
            with self.assertRaises(hf.Refused):
                hf.refuse_restricted([protected], scan)
            outside = root / "outside.jsonl"
            outside.write_text("{}")
            link = scan / "block_2.jsonl"
            link.symlink_to(outside)
            with self.assertRaises(hf.Refused):
                hf.refuse_restricted([link], scan)

class SelectionTests(ScanDirectoryCase):
    def test_collects_every_block(self):
        names = self.names()
        self.assertIn("block_134641724.jsonl", names)
        self.assertIn("block_134643724.jsonl", names)

    def test_collects_the_named_inputs(self):
        self.assertTrue({"clinvar_col5a1.jsonl", "all_annotated_exons.json",
                         "clinvar_crossref.json"} <= self.names())

    def test_collects_the_reference_sequence_from_the_inputs_subdirectory(self):
        self.assertIn("col5a1_gene_window_wide.fa", self.names())

    def test_ignores_unrelated_files(self):
        (self.scan / "notes.txt").write_text("scratch")
        (self.scan / "block_plan.csv").write_text("not a block")
        names = self.names()
        self.assertNotIn("notes.txt", names)
        self.assertNotIn("block_plan.csv", names)

    def test_order_is_stable(self):
        self.assertEqual(hf.collect_files(self.scan), hf.collect_files(self.scan))

    def test_no_duplicates_when_a_fasta_sits_in_both_places(self):
        (self.scan / "col5a1_gene_window_wide.fa").write_text(">w\nACGT\n")
        files = hf.collect_files(self.scan)
        self.assertEqual(len(files), len({p.resolve() for p in files}))


class RefusalTests(ScanDirectoryCase):
    def test_refuses_a_private_directory(self):
        private = self.scan / "private"
        private.mkdir()
        target = private / "workbook.xlsx"
        target.write_text("restricted")
        with self.assertRaises(hf.Refused):
            hf.refuse_restricted([target], self.scan)

    def test_refuses_a_path_outside_the_scan_directory(self):
        outside = self.tmp / "elsewhere.jsonl"
        outside.write_text("{}")
        with self.assertRaises(hf.Refused):
            hf.refuse_restricted([outside], self.scan)

    def test_refusal_is_not_a_skip(self):
        """A refused file must stop the run, not quietly drop out of the list."""
        outside = self.tmp / "elsewhere.jsonl"
        outside.write_text("{}")
        good = self.scan / "block_134641724.jsonl"
        with self.assertRaises(hf.Refused):
            hf.refuse_restricted([good, outside], self.scan)


class ManifestTests(ScanDirectoryCase):
    def test_manifest_is_sha256sum_format(self):
        for line in hf.manifest_lines(hf.collect_files(self.scan), self.scan):
            digest, _, relative = line.partition("  ")
            self.assertEqual(len(digest), 64)
            self.assertTrue(all(c in "0123456789abcdef" for c in digest))
            self.assertTrue(relative)
            self.assertFalse(relative.startswith("/"))

    def test_manifest_checksums_are_real(self):
        path = self.scan / "clinvar_crossref.json"
        expected = hashlib.sha256(path.read_bytes()).hexdigest()
        self.assertEqual(hf.manifest_lines([path], self.scan),
                         [f"{expected}  clinvar_crossref.json"])

    def test_manifest_keeps_the_subdirectory_in_the_path(self):
        lines = hf.manifest_lines(hf.collect_files(self.scan), self.scan)
        self.assertTrue(any(l.endswith("inputs/col5a1_gene_window_wide.fa") for l in lines))


class StagingAndCardTests(ScanDirectoryCase):
    def test_staging_mirrors_the_layout(self):
        staged = hf.stage(hf.collect_files(self.scan), self.scan, self.tmp / "stage")
        self.assertTrue((staged / "block_134641724.jsonl").is_file())
        self.assertTrue((staged / "inputs" / "col5a1_gene_window_wide.fa").is_file())

    def test_staging_starts_clean(self):
        stale = self.tmp / "stage"
        stale.mkdir()
        (stale / hf.STAGING_MARKER).write_text("made by an earlier run")
        (stale / "block_999.jsonl").write_text("from an older run")
        staged = hf.stage(hf.collect_files(self.scan), self.scan, stale)
        self.assertFalse((staged / "block_999.jsonl").exists())

    def card(self):
        return hf.dataset_card("owner/name", hf.collect_files(self.scan), 1)

    def test_card_states_that_these_are_predictions(self):
        self.assertIn("predictions, not measurements", self.card())

    def test_card_carries_the_known_answer_check(self):
        self.assertIn("0.868", self.card())
        self.assertIn("134,754,178", self.card())

    def test_card_disclaims_clinical_use(self):
        self.assertIn("care of any person", self.card())

    def test_card_counts_only_blocks_as_blocks(self):
        files = hf.collect_files(self.scan)
        self.assertGreater(len(files), 2)
        self.assertIn("in 2 blocks", hf.dataset_card("owner/name", files, 1))

    def test_total_bytes_sums_the_files(self):
        files = hf.collect_files(self.scan)
        self.assertEqual(hf.total_bytes(files), sum(p.stat().st_size for p in files))


class VisibilityTests(unittest.TestCase):
    def test_a_new_repo_is_private_by_default(self):
        self.assertEqual(hf.visibility_decision(False, None, False)[0], "create_private")

    def test_a_new_repo_is_public_only_when_asked(self):
        self.assertEqual(hf.visibility_decision(False, None, True)[0], "create_public")

    def test_an_existing_private_repo_is_fine(self):
        self.assertEqual(hf.visibility_decision(True, True, False)[0], "ok")

    def test_an_existing_public_repo_is_refused_without_the_flag(self):
        self.assertEqual(hf.visibility_decision(True, False, False)[0], "refuse")

    def test_an_existing_public_repo_is_allowed_with_the_flag(self):
        self.assertEqual(hf.visibility_decision(True, False, True)[0], "ok")

    def test_the_flag_never_pretends_to_change_a_private_repo(self):
        action, reason = hf.visibility_decision(True, True, True)
        self.assertEqual(action, "ok")
        self.assertIn("does not change visibility", reason)

    def test_the_public_flag_exists_and_the_old_private_flag_is_gone(self):
        source = Path(hf.__file__).read_text()
        self.assertIn('"--public"', source)
        self.assertNotIn('"--private"', source)


class StagingSafetyTests(ScanDirectoryCase):
    """The staging directory is emptied on every run, dry runs included."""

    def validate(self, staging, repo_root=None):
        return hf.validate_staging(Path(staging), self.scan, repo_root or self.tmp / "repo")

    def test_a_new_directory_is_accepted(self):
        self.validate(self.tmp / "stage")

    def test_the_scan_directory_itself_is_refused(self):
        with self.assertRaises(hf.Refused):
            self.validate(self.scan)

    def test_a_parent_of_the_scan_directory_is_refused(self):
        with self.assertRaises(hf.Refused):
            self.validate(self.tmp)

    def test_a_directory_inside_the_scan_directory_is_refused(self):
        with self.assertRaises(hf.Refused):
            self.validate(self.scan / "inputs")

    def test_the_repository_root_and_its_parents_are_refused(self):
        repo = self.tmp / "repo"
        repo.mkdir()
        with self.assertRaises(hf.Refused):
            self.validate(repo, repo_root=repo)
        with self.assertRaises(hf.Refused):
            self.validate(self.tmp, repo_root=repo)

    def test_the_home_directory_and_filesystem_root_are_refused(self):
        with self.assertRaises(hf.Refused):
            self.validate(Path.home())
        with self.assertRaises(hf.Refused):
            self.validate(Path("/"))

    def test_a_nonempty_directory_without_the_marker_is_refused(self):
        other = self.tmp / "someones-files"
        other.mkdir()
        (other / "precious.txt").write_text("do not delete")
        with self.assertRaises(hf.Refused):
            self.validate(other)
        self.assertTrue((other / "precious.txt").exists())

    def test_an_empty_existing_directory_is_accepted(self):
        empty = self.tmp / "empty-stage"
        empty.mkdir()
        self.validate(empty)

    def test_a_directory_this_script_made_may_be_reused(self):
        first = hf.stage(hf.collect_files(self.scan), self.scan, self.tmp / "stage")
        self.assertTrue((first / hf.STAGING_MARKER).is_file())
        self.validate(first)

    def test_stage_refuses_before_deleting_anything(self):
        other = self.tmp / "someones-files"
        other.mkdir()
        (other / "precious.txt").write_text("do not delete")
        with self.assertRaises(hf.Refused):
            hf.stage(hf.collect_files(self.scan), self.scan, other)
        self.assertTrue((other / "precious.txt").exists())

    def test_a_dry_run_refuses_an_unsafe_staging_directory(self):
        argv = ["backup", "--repo", "o/n", "--scan-dir", str(self.scan),
                "--staging", str(self.scan), "--dry-run"]
        with mock.patch.object(sys, "argv", argv), \
                contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(hf.main(), 3)
        self.assertTrue((self.scan / "block_134641724.jsonl").exists())


class InRepoStagingTests(ScanDirectoryCase):
    """In a repository, staging may only go where git positively ignores it."""

    def setUp(self):
        super().setUp()
        self.repo = self.tmp / "repo"
        (self.repo / "research").mkdir(parents=True)
        (self.repo / ".gitignore").write_text("data/\n")
        subprocess.run(["git", "init", "-q", str(self.repo)], check=True)

    def validate(self, staging):
        return hf.validate_staging(Path(staging), self.scan, self.repo)

    def test_a_new_path_under_the_ignored_data_tree_is_accepted(self):
        self.validate(self.repo / "data" / "issue-205" / "hf-staging")

    def test_a_new_child_of_a_tracked_directory_is_refused(self):
        with self.assertRaises(hf.Refused):
            self.validate(self.repo / "research" / "hf-staging")
        self.assertFalse((self.repo / "research" / "hf-staging").exists())

    def test_a_new_path_at_the_repository_top_level_is_refused(self):
        with self.assertRaises(hf.Refused):
            self.validate(self.repo / "stage-here")

    def test_a_path_outside_the_repository_is_accepted(self):
        self.validate(self.tmp / "elsewhere" / "stage")

    def test_doubt_counts_as_not_ignored(self):
        """If git cannot be run or the answer is unclear, staging inside the repo is refused."""
        with mock.patch.object(hf.subprocess, "run", side_effect=OSError("no git")):
            with self.assertRaises(hf.Refused):
                self.validate(self.repo / "data" / "x")


class CardVisibilityTests(ScanDirectoryCase):
    def card(self, public):
        return hf.dataset_card("owner/name", hf.collect_files(self.scan), 1, public)

    def test_a_private_upload_says_so(self):
        card = self.card(False)
        self.assertIn("created private", card)
        self.assertNotIn("uploaded with --public", card)

    def test_a_public_upload_does_not_claim_to_be_private(self):
        card = self.card(True)
        self.assertIn("uploaded with --public", card)
        self.assertNotIn("created private", card)
        self.assertNotIn("is private", card)

    def test_the_default_is_the_private_wording(self):
        self.assertEqual(hf.dataset_card("o/n", hf.collect_files(self.scan), 1), self.card(False))


class MainTests(ScanDirectoryCase):
    def run_main(self, *extra):
        argv = ["backup", "--repo", "owner/name", "--scan-dir", str(self.scan),
                "--staging", str(self.tmp / "stage"), *extra]
        out = io.StringIO()
        with mock.patch.object(sys, "argv", argv), contextlib.redirect_stdout(out):
            code = hf.main()
        return code, out.getvalue()

    def test_dry_run_uploads_nothing_and_never_imports_the_client(self):
        with mock.patch.dict(sys.modules, {"huggingface_hub": None}):
            code, out = self.run_main("--dry-run")
        self.assertEqual(code, 0)
        self.assertIn("nothing uploaded", out)

    def test_dry_run_still_writes_the_manifest_and_card(self):
        self.run_main("--dry-run")
        staging = self.tmp / "stage"
        self.assertTrue((staging / "MANIFEST.sha256").read_text().strip())
        self.assertTrue((staging / "README.md").read_text().startswith("---"))

    def test_missing_scan_directory_is_an_error(self):
        argv = ["backup", "--repo", "o/n", "--scan-dir", str(self.tmp / "absent"), "--dry-run"]
        with mock.patch.object(sys, "argv", argv), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(hf.main(), 2)

    def test_empty_scan_directory_is_an_error(self):
        empty = self.tmp / "empty"
        empty.mkdir()
        argv = ["backup", "--repo", "o/n", "--scan-dir", str(empty), "--dry-run"]
        with mock.patch.object(sys, "argv", argv), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(hf.main(), 2)

    def test_uploading_into_an_existing_public_repo_is_refused(self):
        """The real path, with the client faked: a public repo and no --public flag."""
        api = mock.Mock()
        api.repo_info.return_value = mock.Mock(private=False)
        fake_module = mock.Mock(HfApi=mock.Mock(return_value=api))
        with mock.patch.dict(sys.modules, {"huggingface_hub": fake_module}), \
                contextlib.redirect_stderr(io.StringIO()):
            code, _ = self.run_main()
        self.assertEqual(code, 3)
        api.upload_folder.assert_not_called()
        api.create_repo.assert_not_called()

    def test_a_new_repo_is_created_private_by_default(self):
        class RepositoryNotFoundError(Exception):
            pass
        api = mock.Mock()
        api.repo_info.side_effect = RepositoryNotFoundError()
        api.list_repo_files.return_value = []
        fake_module = mock.Mock(HfApi=mock.Mock(return_value=api))
        with mock.patch.dict(sys.modules, {"huggingface_hub": fake_module}):
            self.run_main()
        api.create_repo.assert_called_once()
        self.assertTrue(api.create_repo.call_args.kwargs["private"])


if __name__ == "__main__":
    unittest.main()
