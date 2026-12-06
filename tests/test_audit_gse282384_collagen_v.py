import gzip
import io
import tarfile
import unittest
import zipfile

from scripts.audit_gse282384_collagen_v import parse_archive, parse_proteomics, parse_run_table, summarize


class GSE282384AuditTests(unittest.TestCase):
    def make_archive(self):
        buffer = io.BytesIO()
        with tarfile.open(fileobj=buffer, mode="w") as archive:
            for substrate, dose, rep in (("P", 100, i) for i in range(1, 4)):
                self.add_sample(archive, f"GSM864230{6+rep}_P_100_{rep}_S75.genes.results.gz", substrate, dose, rep)
            for substrate, dose, rep in (("2KP", 100, i) for i in range(1, 4)):
                self.add_sample(archive, f"GSM864231{rep+0}_2KP_100_{rep}_S82.genes.results.gz", substrate, dose, rep)
            for substrate, dose, rep in (("P250", 250, i) for i in range(1, 4)):
                self.add_sample(archive, f"GSM864231{2+rep}_P250_{rep}_UMI_S77.genes.results.gz", substrate, dose, rep)
            for substrate, dose, rep in (("2KP", 250, i) for i in range(1, 4)):
                self.add_sample(archive, f"GSM864231{5+rep}_2KP_250_{rep}_UMI_S80.genes.results.gz", substrate, dose, rep)
        return buffer.getvalue()

    @staticmethod
    def add_sample(archive, name, substrate, dose, rep):
        rows = ["gene_id\ttranscript_id(s)\tlength\teffective_length\texpected_count\tTPM\tFPKM"]
        rows.append(f"ENSG00000130635\tENST1\t1\t1\t{rep}\t{rep+0.5}\t0")
        rows.append(f"ENSG00000204262\tENST2\t1\t1\t{rep+1}\t{rep+1.5}\t0")
        compressed = gzip.compress(("\n".join(rows) + "\n").encode())
        info = tarfile.TarInfo(name)
        info.size = len(compressed)
        archive.addfile(info, io.BytesIO(compressed))

    def test_reads_direct_targets_and_stratifies_conditions(self):
        rows = parse_archive(self.make_archive())
        self.assertEqual(len(rows), 24)
        summaries = summarize(rows)
        self.assertEqual(len(summaries), 8)
        result = next(row for row in summaries if row["gene_symbol"] == "COL5A1" and row["substrate"] == "plastic" and row["doxorubicin_nM"] == 100)
        self.assertEqual(result["n"], 3)
        self.assertEqual(result["expected_count_values"], [1.0, 2.0, 3.0])

    def test_rejects_wrong_file_count(self):
        empty = io.BytesIO()
        with tarfile.open(fileobj=empty, mode="w"):
            pass
        with self.assertRaisesRegex(ValueError, "Expected 12"):
            parse_archive(empty.getvalue())

    def test_reads_combined_proteomics_rows(self):
        data = b"Proteins,metap,metafc,adjp\nCOL5A1,0.001,2.0,0.01\nCOL5A2,0.002,3.0,0.02\n"
        rows = parse_proteomics(data)
        self.assertEqual([row["gene_symbol"] for row in rows], ["COL5A1", "COL5A2"])
        self.assertEqual(rows[1]["mean_metafc"], 3.0)

    def test_reads_run_level_proteomics_xlsx(self):
        workbook = io.BytesIO()
        with zipfile.ZipFile(workbook, "w") as archive:
            archive.writestr("xl/workbook.xml", '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets><sheet name="MS run" sheetId="1" r:id="rId1"/></sheets></workbook>')
            archive.writestr("xl/_rels/workbook.xml.rels", '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Target="worksheets/sheet1.xml"/></Relationships>')
            archive.writestr("xl/sharedStrings.xml", '<sst xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><si><t>Genes</t></si><si><t>AVG Log2 Ratio</t></si><si><t>Qvalue</t></si><si><t>COL5A1</t></si></sst>')
            archive.writestr("xl/worksheets/sheet1.xml", '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData><row r="1"><c r="A1" t="s"><v>0</v></c><c r="B1" t="s"><v>1</v></c><c r="C1" t="s"><v>2</v></c></row><row r="2"><c r="A2" t="s"><v>3</v></c><c r="B2"><v>-0.95</v></c><c r="C2"><v>0.0047</v></c></row></sheetData></worksheet>')
        rows = parse_run_table(workbook.getvalue(), 3)
        self.assertEqual(rows[0]["gene_symbol"], "COL5A1")
        self.assertEqual(rows[0]["avg_log2_ratio_plastic_vs_2kPa"], -0.95)
        self.assertEqual(rows[0]["adjusted_p_value"], 0.0047)


if __name__ == "__main__":
    unittest.main()
