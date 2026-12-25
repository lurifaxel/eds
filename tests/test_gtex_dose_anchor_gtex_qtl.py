"""Offline tests for the GTEx cis-QTL harvest and credible-set summary (the unfiled GTEx dose-anchor plan).

Every test builds its own tar in memory from synthetic rows. Nothing here reaches the
network or reads a GTEx release file, so the suite runs with no data present.
"""

from __future__ import annotations

import gzip
import io
import json
import os
import sys
import tarfile
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import fetch_gtex_qtl_for_gene as harvester  # noqa: E402
import summarise_gtex_credible_sets as summariser  # noqa: E402

GENE = "ENSG00000130635"
OTHER = "ENSG00000204262"

SGENES_HEADER = "gene_id\tvariant_id\tslope\tqval"
SGENES_ROWS = [
    f"{GENE}.16\tchr9_134832803_A_G_b38\t-0.92569\t1.97767e-21",
    f"{OTHER}.9\tchr2_189299811_A_C_b38\t0.228138\t4.35311e-20",
]


def build_tar(members: dict[str, bytes], gzipped: bool) -> io.BytesIO:
    """Return a tar stream holding ``members``, optionally gzip-compressed as GTEx ships it."""
    raw = io.BytesIO()
    with tarfile.open(fileobj=raw, mode="w") as archive:
        for name, blob in members.items():
            info = tarfile.TarInfo(name)
            info.size = len(blob)
            archive.addfile(info, io.BytesIO(blob))
    payload = raw.getvalue()
    if gzipped:
        payload = gzip.compress(payload)
    return io.BytesIO(payload)


def sgenes_blob(rows: list[str] | None = None) -> bytes:
    body = "\n".join([SGENES_HEADER] + (SGENES_ROWS if rows is None else rows)) + "\n"
    return gzip.compress(body.encode())


class TissueNameTests(unittest.TestCase):
    def test_tissue_is_the_first_field_of_the_file_name(self):
        self.assertEqual(
            harvester.tissue_of("GTEx_Analysis_v10_sQTL/Nerve_Tibial.v10.sGenes.txt.gz"),
            "Nerve_Tibial",
        )

    def test_tissue_name_survives_a_flat_archive_with_no_directory(self):
        self.assertEqual(
            harvester.tissue_of("Skin_Sun_Exposed_Lower_leg.v10.eGenes.txt.gz"),
            "Skin_Sun_Exposed_Lower_leg",
        )


class TextMemberTests(unittest.TestCase):
    def test_only_rows_for_the_requested_gene_are_kept(self):
        names, rows = harvester.rows_from_text(sgenes_blob(), GENE, gzipped=True)
        self.assertEqual(names, SGENES_HEADER.split("\t"))
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][0], f"{GENE}.16")

    def test_a_gene_absent_from_the_member_yields_no_rows(self):
        _, rows = harvester.rows_from_text(sgenes_blob(), "ENSG00000000000", gzipped=True)
        self.assertEqual(rows, [])

    def test_plain_text_members_are_read_without_decompression(self):
        body = ("\n".join([SGENES_HEADER] + SGENES_ROWS) + "\n").encode()
        _, rows = harvester.rows_from_text(body, GENE, gzipped=False)
        self.assertEqual(len(rows), 1)

    def test_an_empty_member_is_not_an_error(self):
        names, rows = harvester.rows_from_text(gzip.compress(b""), GENE, gzipped=True)
        self.assertEqual((names, rows), ([], []))


class ParquetMemberTests(unittest.TestCase):
    def setUp(self):
        try:
            import pyarrow  # noqa: F401
        except ImportError:  # pragma: no cover - environment without pyarrow
            self.skipTest("pyarrow is not installed")

    def _blob(self) -> bytes:
        import pyarrow as pa
        import pyarrow.parquet as pq

        table = pa.table(
            {
                "phenotype_id": [
                    f"chr9:134832891:134834971:clu_1_+:{GENE}.16",
                    f"chr2:1:2:clu_2_+:{OTHER}.9",
                ],
                "variant_id": ["chr9_134832803_A_G_b38", "chr2_1_A_C_b38"],
                "pip": [0.98, 0.42],
            }
        )
        sink = io.BytesIO()
        pq.write_table(table, sink)
        return sink.getvalue()

    def test_parquet_rows_are_filtered_on_the_phenotype_id(self):
        names, rows = harvester.rows_from_parquet(self._blob(), GENE)
        self.assertEqual(names, ["phenotype_id", "variant_id", "pip"])
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][1], "chr9_134832803_A_G_b38")

    def test_a_float_column_keeps_its_value_when_flattened_to_text(self):
        # The table is written as TSV, so numbers must survive the round trip rather than
        # being truncated or reformatted; 0.98 must still read back as 0.98.
        _, rows = harvester.rows_from_parquet(self._blob(), GENE)
        self.assertEqual(float(rows[0][2]), 0.98)

    def test_a_gene_id_appearing_in_another_column_is_still_matched_on_the_id_column_only(self):
        import pyarrow as pa
        import pyarrow.parquet as pq

        table = pa.table(
            {
                "phenotype_id": [f"clu_1_+:{OTHER}.9"],
                "variant_id": [f"chr9_1_A_G_b38_{GENE}"],
                "pip": [0.5],
            }
        )
        sink = io.BytesIO()
        pq.write_table(table, sink)
        _, rows = harvester.rows_from_parquet(sink.getvalue(), GENE)
        self.assertEqual(rows, [])


class HarvestTests(unittest.TestCase):
    def _members(self) -> dict[str, bytes]:
        return {
            "x/Nerve_Tibial.v10.sGenes.txt.gz": sgenes_blob(),
            "x/Skin_Sun_Exposed_Lower_leg.v10.sGenes.txt.gz": sgenes_blob(
                [f"{GENE}.16\tchr9_134756337_T_C_b38\t0.292338\t0.042204"]
            ),
            "x/Liver.v10.sGenes.txt.gz": sgenes_blob([f"{OTHER}.9\tchr2_1_A_C_b38\t0.1\t0.9"]),
        }

    def test_plain_tar_is_streamed_and_tagged_with_the_tissue(self):
        stream = build_tar(self._members(), gzipped=False)
        header, rows = harvester.harvest(stream, GENE, "sGenes", log=io.StringIO())
        self.assertEqual(header[0], "tissue")
        self.assertEqual(
            sorted(row[0] for row in rows),
            ["Nerve_Tibial", "Skin_Sun_Exposed_Lower_leg"],
        )

    def test_a_gzip_compressed_archive_named_tar_is_detected_and_read(self):
        # GTEx ships single-tissue-cis-qtl archives as gzip streams named ".tar"; opening
        # them in plain mode fails with "invalid header", which is what this guards.
        stream = build_tar(self._members(), gzipped=True)
        _, rows = harvester.harvest(stream, GENE, "sGenes", log=io.StringIO())
        self.assertEqual(len(rows), 2)

    def test_the_member_filter_excludes_other_kinds_of_member(self):
        members = self._members()
        members["x/Nerve_Tibial.v10.eGenes.txt.gz"] = sgenes_blob()
        stream = build_tar(members, gzipped=False)
        _, rows = harvester.harvest(stream, GENE, "eGenes", log=io.StringIO())
        self.assertEqual(len(rows), 1)

    def test_members_with_different_columns_are_refused_rather_than_concatenated(self):
        members = self._members()
        members["x/Lung.v10.sGenes.txt.gz"] = gzip.compress(
            f"gene_id\tslope\n{GENE}.16\t0.1\n".encode()
        )
        stream = build_tar(members, gzipped=False)
        with self.assertRaises(ValueError):
            harvester.harvest(stream, GENE, "sGenes", log=io.StringIO())

    def test_unrecognised_extensions_are_skipped_with_a_note(self):
        members = {"x/Nerve_Tibial.v10.sGenes.bin": b"\x00\x01"}
        log = io.StringIO()
        header, rows = harvester.harvest(build_tar(members, False), GENE, "sGenes", log=log)
        self.assertEqual(rows, [])
        self.assertIn("unrecognised extension", log.getvalue())

    def test_end_to_end_main_writes_the_table(self):
        stream = build_tar(self._members(), gzipped=True)

        class _Response(io.BytesIO):
            def __enter__(self):
                return self

            def __exit__(self, *exc):
                return False

        payload = _Response(stream.getvalue())
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "table.tsv")
            original = harvester.urllib.request.urlopen
            harvester.urllib.request.urlopen = lambda request: payload
            try:
                self.assertEqual(
                    harvester.main(
                        ["--url", "https://example.invalid/x.tar", "--gene", GENE,
                         "--member-filter", "sGenes", "--out", out]
                    ),
                    0,
                )
            finally:
                harvester.urllib.request.urlopen = original
            lines = open(out).read().splitlines()
        self.assertEqual(lines[0].split("\t")[0], "tissue")
        self.assertEqual(len(lines), 3)


SUSIE_ROWS = [
    # tissue, phenotype_id, variant_id, pip, cs_size, af
    ("Nerve_Tibial", "intronB", "chr9_134832803_A_G_b38", "1.0", "1", "0.085"),
    ("Artery_Tibial", "intronB", "chr9_134832803_A_G_b38", "1.0", "1", "0.090"),
    ("Artery_Tibial", "intronB", "chr9_134830324_G_A_b38", "0.10", "1", "0.120"),
    ("Liver", "intronC", "chr9_135111148_T_C_b38", "0.30", "7", "0.400"),
]


def susie_table(path: str) -> str:
    with open(path, "w") as handle:
        handle.write("tissue\tphenotype_id\tvariant_id\tpip\tcs_size\taf\n")
        for row in SUSIE_ROWS:
            handle.write("\t".join(row) + "\n")
    return path


class SummaryTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = susie_table(os.path.join(self.tmp.name, "susie.tsv"))
        self.rows = summariser.load(self.path)

    def test_the_lead_per_tissue_is_the_highest_pip_row(self):
        leads = summariser.leads_per_tissue(self.rows)
        self.assertEqual(leads["Artery_Tibial"]["variant_id"], "chr9_134832803_A_G_b38")
        self.assertEqual(float(leads["Artery_Tibial"]["pip"]), 1.0)

    def test_breadth_counts_distinct_tissues_above_the_threshold_only(self):
        breadth = summariser.tissues_per_variant(self.rows, 0.5)
        self.assertEqual(
            breadth["chr9_134832803_A_G_b38"], ["Artery_Tibial", "Nerve_Tibial"]
        )
        self.assertNotIn("chr9_134830324_G_A_b38", breadth)
        self.assertNotIn("chr9_135111148_T_C_b38", breadth)

    def test_lowering_the_threshold_admits_the_weaker_variants(self):
        breadth = summariser.tissues_per_variant(self.rows, 0.05)
        self.assertIn("chr9_134830324_G_A_b38", breadth)
        self.assertIn("chr9_135111148_T_C_b38", breadth)

    def test_a_tissue_appearing_twice_for_one_variant_is_counted_once(self):
        rows = self.rows + [dict(self.rows[0], phenotype_id="intronA")]
        breadth = summariser.tissues_per_variant(rows, 0.5)
        self.assertEqual(len(breadth["chr9_134832803_A_G_b38"]), 2)

    def test_summary_ranks_variants_by_how_many_tissues_they_lead(self):
        result = summariser.summarise(self.rows, 0.5)
        self.assertEqual(result["rows"], len(SUSIE_ROWS))
        self.assertEqual(result["tissues_with_any_credible_set"], 3)
        first = result["variants_by_tissue_breadth"][0]
        self.assertEqual(first["variant_id"], "chr9_134832803_A_G_b38")
        self.assertEqual(first["n_tissues"], 2)

    def test_main_writes_the_same_summary_it_prints(self):
        out = os.path.join(self.tmp.name, "summary.json")
        self.assertEqual(
            summariser.main(["--table", self.path, "--pip-threshold", "0.5", "--json-out", out]),
            0,
        )
        with open(out) as handle:
            written = json.load(handle)
        self.assertEqual(written, summariser.summarise(self.rows, 0.5))
        self.assertEqual(
            written["variants_by_tissue_breadth"][0]["variant_id"],
            "chr9_134832803_A_G_b38",
        )
        self.assertEqual(written["tissues_with_any_credible_set"], 3)

    def test_the_text_filter_matches_anywhere_in_the_line_and_this_is_documented(self):
        # rows_from_text uses a bare substring test, so a gene id appearing in any column of
        # another gene's row is kept. Harmless for Ensembl ids, which are unique strings, but
        # the behaviour is pinned here so a future change to the filter is a deliberate one.
        blob = gzip.compress(f"gene_id\tnote\n{OTHER}.9\tcompare with {GENE}\n".encode())
        _, rows = harvester.rows_from_text(blob, GENE, gzipped=True)
        self.assertEqual(len(rows), 1)


if __name__ == "__main__":
    unittest.main()
