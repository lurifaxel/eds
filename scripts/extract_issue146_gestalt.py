#!/usr/bin/env python3
"""Extract the frozen GESTALT gene panel from the public study supplements."""

from __future__ import annotations

import argparse
import csv
import gzip
import re
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET


PANEL = ("COL5A1", "COL5A2", "COL1A1", "COL1A2", "COL3A1", "COL11A1", "COL11A2")
MAIN_NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
REL_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PKG_REL_NS = "http://schemas.openxmlformats.org/package/2006/relationships"


def _column_number(reference: str) -> int:
    letters = re.match(r"[A-Z]+", reference).group(0)
    value = 0
    for letter in letters:
        value = value * 26 + ord(letter) - ord("A") + 1
    return value


class Workbook:
    def __init__(self, path: Path):
        self.archive = zipfile.ZipFile(path)
        workbook_xml = ET.fromstring(self.archive.read("xl/workbook.xml"))
        rels_xml = ET.fromstring(self.archive.read("xl/_rels/workbook.xml.rels"))
        relationships = {
            rel.attrib["Id"]: rel.attrib["Target"]
            for rel in rels_xml.findall(f"{{{PKG_REL_NS}}}Relationship")
        }
        self.sheets = {}
        for sheet in workbook_xml.findall(f"{{{MAIN_NS}}}sheets/{{{MAIN_NS}}}sheet"):
            target = relationships[sheet.attrib[f"{{{REL_NS}}}id"]]
            if target.startswith("/"):
                path_in_zip = target.lstrip("/")
            else:
                path_in_zip = f"xl/{target}"
            self.sheets[sheet.attrib["name"]] = path_in_zip

        self.shared_strings = []
        if "xl/sharedStrings.xml" in self.archive.namelist():
            root = ET.fromstring(self.archive.read("xl/sharedStrings.xml"))
            for item in root.findall(f"{{{MAIN_NS}}}si"):
                self.shared_strings.append(
                    "".join(text.text or "" for text in item.findall(f".//{{{MAIN_NS}}}t"))
                )

    def rows(self, sheet_name: str):
        with self.archive.open(self.sheets[sheet_name]) as source:
            for _, row in ET.iterparse(source, events=("end",)):
                if row.tag != f"{{{MAIN_NS}}}row":
                    continue
                values = {}
                for cell in row.findall(f"{{{MAIN_NS}}}c"):
                    kind = cell.attrib.get("t")
                    value = cell.find(f"{{{MAIN_NS}}}v")
                    if kind == "s" and value is not None:
                        text = self.shared_strings[int(value.text)]
                    elif kind == "inlineStr":
                        text = "".join(
                            node.text or "" for node in cell.findall(f".//{{{MAIN_NS}}}t")
                        )
                    else:
                        text = value.text if value is not None else ""
                    values[_column_number(cell.attrib["r"])] = text
                if values:
                    yield values
                row.clear()


def _write_tsv(path: Path, fieldnames: list[str], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, delimiter="\t", extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def _parse_sample_matrix(path: Path) -> list[dict[str, str]]:
    with gzip.open(path, "rt", newline="") as handle:
        matrix = list(csv.reader(handle, delimiter="\t"))
    rows = {row[0]: row[1:] for row in matrix if row and row[0] in {"!Sample_title", "!Sample_geo_accession"}}
    titles = rows.get("!Sample_title", [])
    accessions = rows.get("!Sample_geo_accession", [])
    if len(titles) != 82 or len(accessions) != 82:
        raise ValueError(f"Expected 82 GEO samples; found {len(titles)} titles and {len(accessions)} accessions")
    parsed = []
    for title, accession in zip(titles, accessions, strict=True):
        match = re.fullmatch(r"SKIN_AGE(\d+)_([MF])_GR([^_]+)_Gt(\d+)", title)
        if not match:
            raise ValueError(f"Unrecognized GEO sample title: {title}")
        age, sex, group, donor = match.groups()
        parsed.append({
            "sample_accession": accession,
            "sample_title": title,
            "donor_id": f"GT{donor}",
            "age": age,
            "sex": sex,
            "geo_group_label": group,
        })
    if len({sample["donor_id"] for sample in parsed}) != 82:
        raise ValueError("GEO donor IDs are not unique")
    return parsed


def _rna_panel(workbook_path: Path) -> list[dict[str, str]]:
    workbook = Workbook(workbook_path)
    sheet_name = "coding transcripts-linear model"
    if sheet_name not in workbook.sheets:
        raise ValueError(f"Missing RNA model sheet: {sheet_name}")
    iterator = iter(workbook.rows(sheet_name))
    header_row = next(iterator)
    headers = [header_row.get(i, "") for i in range(1, max(header_row) + 1)]
    columns = {name: index + 1 for index, name in enumerate(headers)}
    required = ("Gene_ID", "baseMean", "beta coefficient", "lfcSE", "stat", "pvalue", "padj", "Gene_Name")
    if any(name not in columns for name in required):
        raise ValueError(f"Unexpected RNA supplement columns: {headers}")
    results = []
    for row in iterator:
        gene = row.get(columns["Gene_Name"], "")
        if gene in PANEL:
            results.append({
                "gene_symbol": gene,
                "ensembl_id": row.get(columns["Gene_ID"], ""),
                "base_mean": row.get(columns["baseMean"], ""),
                "age_beta_log2_per_year": row.get(columns["beta coefficient"], ""),
                "age_beta_se": row.get(columns["lfcSE"], ""),
                "wald_statistic": row.get(columns["stat"], ""),
                "p_value": row.get(columns["pvalue"], ""),
                "bh_adjusted_p_value": row.get(columns["padj"], ""),
            })
    found = {row["gene_symbol"] for row in results}
    if found != set(PANEL):
        raise ValueError(f"RNA panel coverage mismatch: missing={sorted(set(PANEL)-found)}")
    if len(results) != len(PANEL):
        raise ValueError("RNA model contains multiple rows for a panel gene")
    return results


def _protein_panel(workbook_path: Path) -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    workbook = Workbook(workbook_path)
    annotation_sheet = "Age Beta & Annotation"
    intensity_sheet = "Protein Intesity"
    if annotation_sheet not in workbook.sheets or intensity_sheet not in workbook.sheets:
        raise ValueError("Proteome supplement sheet names do not match the verified workbook")

    annotation_rows = iter(workbook.rows(annotation_sheet))
    header = next(annotation_rows)
    headers = {header[i]: i for i in header}
    required = ("ProteinID", "AgeBeta", "pvalue", "BHAdjPval", "UniprotAccession", "Protein names", "Gene names", "Gene (Primary)")
    if any(name not in headers for name in required):
        raise ValueError("Unexpected proteome age-results table columns")
    annotation = []
    for row in annotation_rows:
        gene = row.get(headers["Gene (Primary)"], "")
        if gene in PANEL:
            annotation.append({
                "gene_symbol": gene,
                "protein_id": row.get(headers["ProteinID"], ""),
                "published_age_beta_log2_per_year": row.get(headers["AgeBeta"], ""),
                "published_p_value": row.get(headers["pvalue"], ""),
                "published_bh_adjusted_p_value": row.get(headers["BHAdjPval"], ""),
                "uniprot_accession": row.get(headers["UniprotAccession"], ""),
                "protein_name": row.get(headers["Protein names"], ""),
            })

    intensity_rows = iter(workbook.rows(intensity_sheet))
    intensity_header = next(intensity_rows)
    intensity_columns = {intensity_header[i]: i for i in intensity_header}
    meta_names = ("idno", "age", "sex", "race", "bmi")
    if any(name not in intensity_columns for name in meta_names):
        raise ValueError("Unexpected proteome donor metadata columns")
    protein_ids = [item["protein_id"] for item in annotation]
    missing_columns = [protein_id for protein_id in protein_ids if protein_id not in intensity_columns]
    if missing_columns:
        raise ValueError(f"Protein IDs missing from abundance matrix: {missing_columns}")

    values = []
    for row in intensity_rows:
        donor_id = row.get(intensity_columns["idno"], "").upper().replace("-", "")
        if not donor_id:
            continue
        for item in annotation:
            values.append({
                "gene_symbol": item["gene_symbol"],
                "protein_id": item["protein_id"],
                "donor_id": donor_id,
                "age": row.get(intensity_columns["age"], ""),
                "sex_code": row.get(intensity_columns["sex"], ""),
                "race_code": row.get(intensity_columns["race"], ""),
                "bmi": row.get(intensity_columns["bmi"], ""),
                "log2_normalized_abundance": row.get(intensity_columns[item["protein_id"]], ""),
            })
    return annotation, values


def _validate_crosswalk(rna_samples: list[dict[str, str]], protein_values: list[dict[str, str]]) -> list[dict[str, str]]:
    unique_values = {}
    for row in protein_values:
        unique_values[row["donor_id"]] = row
    rna_ids = {row["donor_id"] for row in rna_samples}
    protein_ids = set(unique_values)
    if len(protein_ids) != 82 or rna_ids != protein_ids:
        raise ValueError(f"Donor crosswalk mismatch: RNA={len(rna_ids)}, protein={len(protein_ids)}, shared={len(rna_ids & protein_ids)}")
    sex_map = {}
    for sample in rna_samples:
        protein = unique_values[sample["donor_id"]]
        if sample["age"] != protein["age"]:
            raise ValueError(f"Age mismatch for {sample['donor_id']}")
        sex_map.setdefault(protein["sex_code"], set()).add(sample["sex"])
        if len(sex_map[protein["sex_code"]]) > 1:
            raise ValueError("Proteome sex codes disagree with GEO sex labels")
    return [
        {
            **sample,
            "proteome_sex_code": unique_values[sample["donor_id"]]["sex_code"],
            "proteome_race_code": unique_values[sample["donor_id"]]["race_code"],
            "proteome_bmi": unique_values[sample["donor_id"]]["bmi"],
        }
        for sample in rna_samples
    ]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", type=Path, default=Path("data/issue-146-gestalt"))
    parser.add_argument("--output-dir", type=Path, default=Path("data/issue-146-gestalt/derived"))
    args = parser.parse_args()
    rna_samples = _parse_sample_matrix(args.data_dir / "GSE226189_series_matrix.txt.gz")
    rna_results = _rna_panel(args.data_dir / "ACEL-22-e13915-s004.xlsx")
    protein_annotations, protein_values = _protein_panel(args.data_dir / "ACEL-21-e13609-s002.xlsx")
    crosswalk = _validate_crosswalk(rna_samples, protein_values)
    _write_tsv(args.output_dir / "rna_published_panel.tsv", list(rna_results[0]), rna_results)
    _write_tsv(args.output_dir / "protein_published_panel.tsv", list(protein_annotations[0]) if protein_annotations else ["gene_symbol"], protein_annotations)
    _write_tsv(args.output_dir / "protein_panel_values.tsv", list(protein_values[0]) if protein_values else ["gene_symbol"], protein_values)
    _write_tsv(args.output_dir / "donor_crosswalk.tsv", list(crosswalk[0]), crosswalk)
    counts = {gene: sum(row["gene_symbol"] == gene for row in protein_annotations) for gene in PANEL}
    print(f"GEO samples: {len(rna_samples)}; unique donors: 82; matched paired donors: {len(crosswalk)}")
    print("Protein-group coverage:", ", ".join(f"{gene}={counts[gene]}" for gene in PANEL))
    print(f"Extracted files: {args.output_dir}")


if __name__ == "__main__":
    main()
