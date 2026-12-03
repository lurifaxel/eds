#!/usr/bin/env python3
"""Map canonical miR-29 seed matches in COL5A1/COL5A2 transcripts."""

import argparse
import csv
import gzip
import hashlib
import math
import json
import re
import urllib.request
from collections import Counter
from pathlib import Path


ENSEMBL_V108_BASE = "https://oct2022.rest.ensembl.org"
ENSEMBL_V108_RELEASE = 108
ENSEMBL_CURRENT_BASE = "https://rest.ensembl.org"
GENES = {
    "COL5A1": "ENSG00000130635",
    "COL5A2": "ENSG00000204262",
}
POLYASITE_SAMPLE_METADATA = (
    "https://polyasite.unibas.ch/download/atlas/3.0/GRCh38.GENCODE_42/"
    "sample_metadata.3.0.GRCh38.GENCODE_42.tsv"
)
POLYASITE_ATLAS_URL = (
    "https://polyasite.unibas.ch/download/atlas/3.0/GRCh38.GENCODE_42/"
    "atlas.clusters.3.0.GRCh38.GENCODE_42.tsv.gz"
)
REFSEQ_ACCESSIONS = {
    "NM_000093.5": "ENST00000371817.8",
    "NM_001278074.1": "ENST00000371820.5",
}
NCBI_EFETCH_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"

# hsa-miR-29a/b/c-3p share seed positions 2-8: AGCACCA.
# Target motifs use the reverse complement in transcript orientation.
M8 = "TGGTGCT"
SEED_6MER = "GGTGCT"
SOURCE_HASHES = {}


def get_json(url):
    request = urllib.request.Request(
        url, headers={"Accept": "application/json", "User-Agent": "eds-research/0.1"}
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        content = response.read()
    SOURCE_HASHES[url] = sha256_bytes(content)
    return json.loads(content)


def get_bytes(url):
    request = urllib.request.Request(url, headers={"User-Agent": "eds-research/0.1"})
    with urllib.request.urlopen(request, timeout=60) as response:
        content = response.read()
    SOURCE_HASHES[url] = sha256_bytes(content)
    return content


def sha256_bytes(value):
    return hashlib.sha256(value).hexdigest()


def scan_seed_sites(utr):
    """Return overlapping canonical sites, classifying the strongest match."""
    sequence = utr.upper().replace("U", "T")
    sites = []
    occupied = []

    for match in re.finditer(f"(?={M8})", sequence):
        core_start = match.start()
        is_8mer = core_start + len(M8) < len(sequence) and sequence[core_start + len(M8)] == "A"
        start = core_start
        end = core_start + len(M8) + int(is_8mer)
        sites.append({
            "site_type": "8mer" if is_8mer else "7mer-m8",
            "utr_start_1based": start + 1,
            "utr_end_1based": end,
            "target_sequence": sequence[start:end],
            "seed_core_start_1based": core_start + 1,
        })
        occupied.append((core_start, end))

    for match in re.finditer(f"(?={SEED_6MER})", sequence):
        core_start = match.start()
        has_a1 = core_start + len(SEED_6MER) < len(sequence) and sequence[core_start + len(SEED_6MER)] == "A"
        start = core_start
        site_end = core_start + len(SEED_6MER) + int(has_a1)
        if any(prior_start <= core_start and site_end <= prior_end for prior_start, prior_end in occupied):
            continue
        sites.append({
            "site_type": "7mer-A1" if has_a1 else "6mer",
            "utr_start_1based": start + 1,
            "utr_end_1based": site_end,
            "target_sequence": sequence[start:site_end],
            "seed_core_start_1based": core_start + 1,
        })
        occupied.append((core_start, site_end))

    return sorted(sites, key=lambda site: site["utr_start_1based"])


def parse_genbank_transcript(text):
    """Extract a simple mRNA CDS range and sequence from a GenBank flatfile."""
    locus = re.search(r"^LOCUS\s+\S+\s+(\d+) bp", text, re.MULTILINE)
    cds = re.search(r"^\s{5}CDS\s+(\d+)\.\.(\d+)\s*$", text, re.MULTILINE)
    origin = re.search(r"^ORIGIN\s*\n(.*?)^//", text, re.MULTILINE | re.DOTALL)
    if not (locus and cds and origin):
        raise ValueError("GenBank record lacks a simple CDS feature or sequence")
    sequence = re.sub(r"[0-9\s]", "", origin.group(1)).upper()
    length = int(locus.group(1))
    cds_start_1based, cds_end_1based = map(int, cds.groups())
    if len(sequence) != length or cds_end_1based > length:
        raise ValueError("GenBank LOCUS length does not match extracted sequence")
    return {
        "transcript_length": length,
        "cds_start_1based": cds_start_1based,
        "cds_end_1based": cds_end_1based,
        "sequence": sequence,
    }


def fetch_refseq_transcripts():
    records = {}
    for accession, ensembl_transcript in REFSEQ_ACCESSIONS.items():
        url = (
            f"{NCBI_EFETCH_URL}?db=nuccore&id={accession}"
            "&rettype=gb&retmode=text"
        )
        record = parse_genbank_transcript(get_bytes(url).decode("utf-8"))
        utr3 = record["sequence"][record["cds_end_1based"]:]
        sites = scan_seed_sites(utr3)
        records[accession] = {
            "ensembl_cross_reference": ensembl_transcript,
            "transcript_length": record["transcript_length"],
            "cds_start_1based": record["cds_start_1based"],
            "cds_end_1based": record["cds_end_1based"],
            "utr3_length": len(utr3),
            "utr3_sha256": sha256_bytes(utr3.encode("ascii")),
            "sites": sites,
        }
    return records


def transcript_position_to_genome(position, exons, strand):
    """Map one 1-based spliced cDNA position to a 1-based genome position."""
    ordered = sorted(exons, key=lambda exon: exon["start"], reverse=(strand == -1))
    offset = 0
    for exon in ordered:
        exon_length = exon["end"] - exon["start"] + 1
        if offset < position <= offset + exon_length:
            within_exon = position - offset - 1
            return exon["start"] + within_exon if strand == 1 else exon["end"] - within_exon
        offset += exon_length
    raise ValueError(f"cDNA position {position} exceeds the spliced exon length")


def genome_position_to_transcript(position, exons, strand):
    """Map an exonic 1-based genome position to 1-based spliced cDNA position."""
    ordered = sorted(exons, key=lambda exon: exon["start"], reverse=(strand == -1))
    offset = 0
    for exon in ordered:
        if exon["start"] <= position <= exon["end"]:
            within_exon = position - exon["start"] if strand == 1 else exon["end"] - position
            return offset + within_exon + 1
        offset += exon["end"] - exon["start"] + 1
    return None


def map_site(site, cds_start_0based, cds_length, exons, strand):
    c_start = cds_start_0based + cds_length + site["utr_start_1based"]
    c_end = cds_start_0based + cds_length + site["utr_end_1based"]
    genomic = [
        transcript_position_to_genome(position, exons, strand)
        for position in range(c_start, c_end + 1)
    ]
    return {
        **site,
        "cdna_start_1based": c_start,
        "cdna_end_1based": c_end,
        "genomic_segments_1based": genomic_segments(genomic),
    }


def genomic_segments(positions):
    segments = []
    for position in sorted(positions):
        if segments and position == segments[-1][1] + 1:
            segments[-1][1] = position
        else:
            segments.append([position, position])
    return segments


def fetch_transcripts(base, expected_release=None):
    info = get_json(f"{base}/info/data?content-type=application/json")
    releases = info.get("releases", [])
    if len(releases) != 1 or (expected_release and releases != [expected_release]):
        raise ValueError(f"Unexpected Ensembl release response: {releases}")

    genes = {}
    for symbol, gene_id in GENES.items():
        gene = get_json(
            f"{base}/lookup/id/{gene_id}?expand=1;content-type=application/json"
        )
        transcripts = []
        for transcript in gene.get("Transcript", []):
            row = {
                "transcript_id": transcript["id"],
                "transcript_version": transcript.get("version"),
                "biotype": transcript["biotype"],
                "is_canonical": bool(transcript.get("is_canonical")),
                "has_translation": bool(transcript.get("Translation")),
                "transcript_support_level": transcript.get("transcript_support_level"),
                "tags": transcript.get("tag", []),
                "exon_count": len(transcript.get("Exon", [])),
            }
            if row["has_translation"]:
                transcript_id = transcript["id"]
                cdna = get_json(
                    f"{base}/sequence/id/{transcript_id}?type=cdna;"
                    "object_type=transcript;content-type=application/json"
                )["seq"].upper().replace("U", "T")
                cds = get_json(
                    f"{base}/sequence/id/{transcript_id}?type=cds;"
                    "object_type=transcript;content-type=application/json"
                )["seq"].upper().replace("U", "T")
                cds_start = cdna.find(cds)
                if cds_start < 0 or cdna.find(cds, cds_start + 1) >= 0:
                    raise ValueError(f"Could not uniquely locate CDS in cDNA: {transcript_id}")
                utr3 = cdna[cds_start + len(cds):]
                sites = [
                    map_site(
                        site, cds_start, len(cds), transcript["Exon"], gene["strand"]
                    )
                    for site in scan_seed_sites(utr3)
                ]
                row.update({
                    "cdna_length": len(cdna),
                    "cds_start_0based": cds_start,
                    "cds_length": len(cds),
                    "utr3_length": len(utr3),
                    "utr3_sha256": sha256_bytes(utr3.encode("ascii")),
                    "exons": [
                        {"start": exon["start"], "end": exon["end"]}
                        for exon in transcript["Exon"]
                    ],
                    "sites": sites,
                })
            transcripts.append(row)
        genes[symbol] = {
            "gene_id": gene_id,
            "genome_assembly": gene.get("assembly_name"),
            "chromosome": gene["seq_region_name"],
            "strand": gene["strand"],
            "gene_start_1based": gene["start"],
            "gene_end_1based": gene["end"],
            "transcript_count": len(transcripts),
            "biotype_counts": dict(Counter(row["biotype"] for row in transcripts)),
            "transcripts": transcripts,
        }
    return releases[0], genes


def summarize_polyasite_metadata():
    content = get_bytes(POLYASITE_SAMPLE_METADATA)
    rows = list(csv.DictReader(content.decode().splitlines(), delimiter="\t"))
    skin = [row for row in rows if row.get("scinpas_organ") == "skin"]
    return {
        "url": POLYASITE_SAMPLE_METADATA,
        "sha256": sha256_bytes(content),
        "bytes": len(content),
        "metadata_rows": len(rows),
        "unique_sample_labels": len({row["scinpas_sample"] for row in rows}),
        "skin_metadata_rows": len(skin),
        "skin_unique_sample_labels": len({row["scinpas_sample"] for row in skin}),
        "skin_projects": dict(Counter(row["project.project_core.project_short_name"] for row in skin)),
        "skin_selected_cell_types": dict(Counter(
            row.get("cell_suspension.selected_cell_type") or "(blank)" for row in skin
        )),
    }


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_polyasite_atlas(path, genes):
    target_ids = {gene["gene_id"]: symbol for symbol, gene in genes.items()}
    result = {symbol: [] for symbol in genes}
    with gzip.open(path, "rt", encoding="utf-8", newline="") as source:
        header = source.readline().rstrip("\r\n").split("\t")
        required = {"rep", "gene_id", "gene_name", "annotation", "skin", "perc_tissues", "stringency_level"}
        if not required.issubset(header):
            raise ValueError("PolyASite atlas is missing expected columns")
        index = {name: header.index(name) for name in required}
        for line in source:
            fields = line.rstrip("\r\n").split("\t")
            gene_id = fields[index["gene_id"]].split(".", 1)[0]
            symbol = target_ids.get(gene_id)
            if not symbol:
                continue
            try:
                skin_rpm = float(fields[index["skin"]] or 0)
                representative_site = int(fields[index["rep"]])
            except ValueError:
                continue
            if not math.isfinite(skin_rpm) or skin_rpm <= 0:
                continue
            site = {
                "representative_site_1based": representative_site,
                "gene_name": fields[index["gene_name"]],
                "annotation": fields[index["annotation"]],
                "skin_mean_rpm": skin_rpm,
                "percent_tissues": float(fields[index["perc_tissues"]] or 0),
                "stringency_level": fields[index["stringency_level"]],
            }
            for transcript in genes[symbol]["transcripts"]:
                if not transcript.get("has_translation"):
                    continue
                cpos = genome_position_to_transcript(
                    representative_site,
                    transcript["exons"],
                    genes[symbol]["strand"],
                )
                if cpos is None:
                    continue
                utr_position = (
                    cpos - transcript["cds_start_0based"] - transcript["cds_length"]
                )
                if not 1 <= utr_position <= transcript["utr3_length"]:
                    continue
                site["transcript_positions"] = site.get("transcript_positions", {})
                site["transcript_positions"][transcript["transcript_id"]] = {
                    "utr3_position_1based": utr_position,
                    "site_relations": [
                        "before" if utr_position < seed_site["utr_start_1based"] else
                        "within" if utr_position < seed_site["utr_end_1based"] else
                        "at_or_after_end"
                        for seed_site in transcript["sites"]
                    ],
                }
            if not site.get("transcript_positions"):
                continue
            result[symbol].append(site)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--polyasite-atlas", required=True, type=Path)
    parser.add_argument("--output", type=Path, default=Path("research/col5a1-mir29-transcript-map.json"))
    args = parser.parse_args()

    ensembl_v108, genes_v108 = fetch_transcripts(
        ENSEMBL_V108_BASE, ENSEMBL_V108_RELEASE
    )
    current_release, current_genes = fetch_transcripts(ENSEMBL_CURRENT_BASE)
    refseq = fetch_refseq_transcripts()
    for accession, record in refseq.items():
        ensembl_id = record["ensembl_cross_reference"].split(".", 1)[0]
        ensembl_models = [
            tx for tx in genes_v108["COL5A1"]["transcripts"]
            if tx["transcript_id"] == ensembl_id
        ]
        record["utr_matches_ensembl_release108"] = bool(
            ensembl_models and record["utr3_sha256"] == ensembl_models[0]["utr3_sha256"]
        )
    polyasite = read_polyasite_atlas(args.polyasite_atlas, genes_v108)
    result = {
        "analysis": "Versioned COL5A1/COL5A2 transcript seed-site scan with PolyASite skin PAS context",
        "ensembl_v108_release": ensembl_v108,
        "current_ensembl_release_at_access": current_release,
        "genome_assembly": "GRCh38",
        "sequence_method": "Ensembl cDNA minus CDS; seed matches scanned in transcript orientation",
        "seed": "hsa-miR-29a/b/c-3p positions 2-8: AGCACCA",
        "polyasite": {
            "atlas_url": POLYASITE_ATLAS_URL,
            "atlas_sha256": sha256_file(args.polyasite_atlas),
            "sample_metadata": summarize_polyasite_metadata(),
            "skin_supported_sites": polyasite,
        },
        "source_response_sha256": SOURCE_HASHES,
        "gencode_42_genes": genes_v108,
        "current_ensembl_genes": current_genes,
        "refseq_transcripts": refseq,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
