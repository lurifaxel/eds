import csv
import gzip
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts.fetch_ensembl_grch37_mapping import fetch_mapping, select_unambiguous_symbols


class EnsemblMappingTests(unittest.TestCase):
    def test_selects_single_primary_gene_and_excludes_ambiguous_symbols(self):
        rows = [
            {"symbol": "A", "biotype": "protein_coding", "seq_region_name": "1", "ensembl_gene_id": "g1"},
            {"symbol": "A", "biotype": "protein_coding", "seq_region_name": "HG1_PATCH", "ensembl_gene_id": "g2"},
            {"symbol": "B", "biotype": "protein_coding", "seq_region_name": "2", "ensembl_gene_id": "g3"},
            {"symbol": "B", "biotype": "protein_coding", "seq_region_name": "3", "ensembl_gene_id": "g4"},
            {"symbol": "C", "biotype": "lncRNA", "seq_region_name": "4", "ensembl_gene_id": "g5"},
        ]
        selected, ambiguous = select_unambiguous_symbols(rows)
        self.assertEqual(selected["A"]["ensembl_gene_id"], "g1")
        self.assertEqual(set(selected), {"A"})
        self.assertEqual(ambiguous, {"B"})

    def test_fetch_records_pinned_source_and_collagen_gene_validation(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            counts = root / "counts.csv.gz"
            with gzip.open(counts, "wt", newline="") as handle:
                csv.writer(handle).writerows([
                    ["gene_id_ENSEMBL", "sample"],
                    ["ENSG00000130635", "1"],
                    ["ENSG00000204262", "2"],
                ])
            output, cache = root / "mapping.csv.gz", root / "mapping.jsonl"

            def lookup(ids):
                symbols = {"ENSG00000130635": "COL5A1", "ENSG00000204262": "COL5A2"}
                return {gene_id: {"display_name": symbols[gene_id], "biotype": "protein_coding",
                                  "assembly_name": "GRCh37", "object_type": "Gene"}
                        for gene_id in ids}

            def version(url):
                return {"releases": [116]} if "/info/data" in url else {"release": "15.12"}

            with patch("scripts.fetch_ensembl_grch37_mapping.post_lookup", side_effect=lookup), \
                 patch("scripts.fetch_ensembl_grch37_mapping.get_json", side_effect=version):
                fetch_mapping(counts, output, cache)
            rows = list(csv.DictReader(gzip.open(output, "rt")))
            self.assertEqual([row["symbol"] for row in rows], ["COL5A1", "COL5A2"])
            self.assertTrue(output.with_suffix(output.suffix + ".manifest.json").exists())


if __name__ == "__main__":
    unittest.main()
