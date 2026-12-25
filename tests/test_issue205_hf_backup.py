"""Offline tests for the Hugging Face backup of the COL5A1 scan.

Nothing here contacts Hugging Face. The point of the tests is the selection and
the refusal: that the script uploads exactly the scan's own public outputs, and
that it fails rather than skips when asked to reach somewhere it should not.
"""

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import backup_scan_to_huggingface as hf  # noqa: E402


@pytest.fixture
def scan(tmp_path):
    """A miniature scan directory with the same shape as the real one."""
    root = tmp_path / "volume"
    (root / "inputs").mkdir(parents=True)
    for position in (134641724, 134643724):
        (root / f"block_{position}.jsonl").write_text(
            json.dumps({"position": position, "ref": "A", "alt": "T",
                        "acceptor_gain": 0.1, "donor_gain": 0.2}) + "\n")
    (root / "clinvar_col5a1.jsonl").write_text('{"position": 1}\n')
    (root / "all_annotated_exons.json").write_text("[[1, 2]]")
    (root / "clinvar_crossref.json").write_text('{"groups": {}}')
    (root / "inputs" / "col5a1_gene_window_wide.fa").write_text(">w\nACGT\n")
    return root


def test_collects_every_block(scan):
    names = {p.name for p in hf.collect_files(scan)}
    assert "block_134641724.jsonl" in names
    assert "block_134643724.jsonl" in names


def test_collects_the_named_inputs(scan):
    names = {p.name for p in hf.collect_files(scan)}
    assert {"clinvar_col5a1.jsonl", "all_annotated_exons.json",
            "clinvar_crossref.json"} <= names


def test_collects_the_reference_sequence_from_the_inputs_subdirectory(scan):
    names = {p.name for p in hf.collect_files(scan)}
    assert "col5a1_gene_window_wide.fa" in names


def test_ignores_unrelated_files(scan):
    (scan / "notes.txt").write_text("scratch")
    (scan / "block_plan.csv").write_text("not a block")
    names = {p.name for p in hf.collect_files(scan)}
    assert "notes.txt" not in names
    assert "block_plan.csv" not in names


def test_order_is_stable(scan):
    assert hf.collect_files(scan) == hf.collect_files(scan)


def test_no_duplicates_when_a_fasta_sits_in_both_places(scan):
    (scan / "col5a1_gene_window_wide.fa").write_text(">w\nACGT\n")
    files = hf.collect_files(scan)
    assert len(files) == len(set(p.resolve() for p in files))


def test_refuses_a_private_directory(scan, tmp_path):
    private = scan / "private"
    private.mkdir()
    target = private / "workbook.xlsx"
    target.write_text("restricted")
    with pytest.raises(hf.Refused):
        hf.refuse_restricted([target], scan)


def test_refuses_a_path_outside_the_scan_directory(scan, tmp_path):
    outside = tmp_path / "elsewhere.jsonl"
    outside.write_text("{}")
    with pytest.raises(hf.Refused):
        hf.refuse_restricted([outside], scan)


def test_refusal_is_not_a_skip(scan, tmp_path):
    """A refused file must stop the run, not quietly drop out of the list.

    A backup that silently omits a file looks exactly like one that never saw it.
    """
    outside = tmp_path / "elsewhere.jsonl"
    outside.write_text("{}")
    good = scan / "block_134641724.jsonl"
    with pytest.raises(hf.Refused):
        hf.refuse_restricted([good, outside], scan)


def test_manifest_is_sha256sum_format(scan):
    lines = hf.manifest_lines(hf.collect_files(scan), scan)
    for line in lines:
        digest, _, relative = line.partition("  ")
        assert len(digest) == 64
        assert all(c in "0123456789abcdef" for c in digest)
        assert relative
        assert not relative.startswith("/")


def test_manifest_checksums_are_real(scan):
    import hashlib
    path = scan / "clinvar_crossref.json"
    expected = hashlib.sha256(path.read_bytes()).hexdigest()
    lines = hf.manifest_lines([path], scan)
    assert lines == [f"{expected}  clinvar_crossref.json"]


def test_manifest_keeps_the_subdirectory_in_the_path(scan):
    lines = hf.manifest_lines(hf.collect_files(scan), scan)
    assert any(line.endswith("inputs/col5a1_gene_window_wide.fa") for line in lines)


def test_staging_mirrors_the_layout(scan, tmp_path):
    staged = hf.stage(hf.collect_files(scan), scan, tmp_path / "stage")
    assert (staged / "block_134641724.jsonl").is_file()
    assert (staged / "inputs" / "col5a1_gene_window_wide.fa").is_file()


def test_staging_starts_clean(scan, tmp_path):
    stale = tmp_path / "stage"
    stale.mkdir()
    (stale / "block_999.jsonl").write_text("from an older run")
    staged = hf.stage(hf.collect_files(scan), scan, stale)
    assert not (staged / "block_999.jsonl").exists()


def test_card_states_that_these_are_predictions(scan):
    card = hf.dataset_card("owner/name", hf.collect_files(scan), 1)
    assert "predictions, not measurements" in card


def test_card_carries_the_known_answer_check(scan):
    card = hf.dataset_card("owner/name", hf.collect_files(scan), 1)
    assert "0.868" in card and "134,754,178" in card


def test_card_disclaims_clinical_use(scan):
    card = hf.dataset_card("owner/name", hf.collect_files(scan), 1)
    assert "care of any person" in card


def test_card_counts_only_blocks_as_blocks(scan):
    """The block count in the card must count blocks, not every uploaded file."""
    files = hf.collect_files(scan)
    assert len(files) > 2
    assert "in 2 blocks" in hf.dataset_card("owner/name", files, 1)


def test_total_bytes_sums_the_files(scan):
    files = hf.collect_files(scan)
    assert hf.total_bytes(files) == sum(p.stat().st_size for p in files)


def test_dry_run_uploads_nothing(scan, tmp_path, monkeypatch, capsys):
    """The dry run must not import or touch the Hugging Face client at all."""
    monkeypatch.setattr(sys, "argv", [
        "backup", "--repo", "owner/name", "--scan-dir", str(scan),
        "--staging", str(tmp_path / "stage"), "--dry-run"])
    monkeypatch.setitem(sys.modules, "huggingface_hub", None)
    assert hf.main() == 0
    assert "nothing uploaded" in capsys.readouterr().out


def test_dry_run_still_writes_the_manifest_and_card(scan, tmp_path, monkeypatch):
    staging = tmp_path / "stage"
    monkeypatch.setattr(sys, "argv", [
        "backup", "--repo", "owner/name", "--scan-dir", str(scan),
        "--staging", str(staging), "--dry-run"])
    hf.main()
    assert (staging / "MANIFEST.sha256").read_text().strip()
    assert (staging / "README.md").read_text().startswith("---")


def test_missing_scan_directory_is_an_error(tmp_path, monkeypatch):
    monkeypatch.setattr(sys, "argv", [
        "backup", "--repo", "owner/name",
        "--scan-dir", str(tmp_path / "absent"), "--dry-run"])
    assert hf.main() == 2


def test_empty_scan_directory_is_an_error(tmp_path, monkeypatch):
    empty = tmp_path / "empty"
    empty.mkdir()
    monkeypatch.setattr(sys, "argv", [
        "backup", "--repo", "owner/name", "--scan-dir", str(empty), "--dry-run"])
    assert hf.main() == 2
