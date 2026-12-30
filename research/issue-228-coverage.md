# Does GSE289489 resolve the COL5A1 cassette pathway?

[T04 #228](https://github.com/lurifaxel/eds/issues/228), 2026-12-30. Published tables and serialized fit independently checked by AI.

## Decision boundary

After #226 the independent Codex research lead prioritized the E340 measurement gap. [Prespecified gate](https://github.com/lurifaxel/eds/issues/228#issuecomment-8230832214): require compatible coordinates and units, at least 20 informative spliced reads in each of at least two replicates per arm for a direct junction contrast, and evidence distinguishing cassette entry from completed inclusion. A measured change could motivate a separate fibroblast evidence question. Missing coverage cannot resolve flux. A detectable gene or an annotated alternative transcript alone is insufficient.

## Target identity

GRCh38, chr9, plus strand. The [Ensembl alternative transcript](https://rest.ensembl.org/lookup/id/ENST00000371820?expand=1;content-type=application/json) ENST00000371820.5 exon 64 ends at 134830176 and its next exon begins at 134834971. That path skips the E340 cassette. [ENST00000371817.8](https://rest.ensembl.org/lookup/id/ENST00000371817?expand=1;content-type=application/json) instead ends exon 64 at 134830044. [ENST00000465877.1](https://rest.ensembl.org/lookup/id/ENST00000465877?expand=1;content-type=application/json) shares the entry boundary but ends within the region. Thus assigning all alternative transcript abundance or all entry reads to completed inclusion would misclassify the event.

Use the [existing E340 conventions](../scripts/measure_col5a1_cassette_inclusion.py) for intron bases, inclusive. Entry 134830177–134832741, exit 134832892–134834970 and skips 134830177–134834970 or 134830045–134834970. Current annotations check coordinates, not equality across annotation releases.

## Public deposit and publication

- [GSE289489](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE289489), updated 2026-05-18, lists three TimeLapse replicates per arm plus one unlabeled short-read and one Iso-seq library per arm in HEK-293. These are not independent sets of six biological replicates per arm. GEO lists the [bioRxiv version](https://pubmed.ncbi.nlm.nih.gov/40161772/). The final [Genome Biology article](https://doi.org/10.1186/s13059-026-04204-w) is indexed as [PMID 42458539](https://europepmc.org/article/MED/42458539) and names this accession. Use the DOI for the final paper.
- [GEO archive](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE289nnn/GSE289489/suppl/GSE289489_RAW.tar): all 96 member names match the sample manifest. These are TDF coverage tracks by strand and conversion bin across eight short-read libraries, despite the bedgraph wording. Neither direct junction counts nor replicate isoform tables are in the TAR. No long-read supplementary file was listed per GSM. Coverage across a region does not establish read pairing across a splice. No full archive download.
- [Mabin et al. Additional file 2](https://static-content.springer.com/esm/art%3A10.1186%2Fs13059-026-04204-w/MediaObjects/13059_2026_4204_MOESM2_ESM.xlsx) contains processed estimates outside GEO. Table S2A reports ENST00000371817 (mean 1.14 versus 1.0475 TPM in DMSO versus SMG1i), S2B reports NM_000093.5. Neither provides the requested event. No COL5A1 rows identified by symbol or ENSG00000130635 in S2C/D. S6B has 252,555 data rows. Neither identifier nor any target boundary within two bases appeared in its worksheet scan. Filtered table absence cannot establish biological absence or lack of raw reads.
- [Author repository](https://github.com/isaacvock/EZbakR_Isoforms_and_NMD_scripts) links [Figshare version 1](https://doi.org/10.6084/m9.figshare.28660403.v1). The single Ensembl abundance export (file 53217230) includes the alternative transcript identifier. A single fitted abundance file cannot establish replicate junction coverage. No overlapping chr9 feature was found in the Mix trimmed annotation (53217242) across the interval between the reference donor and next exon. Do not equate annotation filtering with lack of transcription.
- [ENA PRJNA1223303](https://www.ebi.ac.uk/ena/browser/view/PRJNA1223303) lists 186,393,271,108 compressed FASTQ bytes across the six labeled runs, more than the available local space (about 60 GiB). Full raw read alignment was not performed. Streaming or external reprocessing would require separate resource planning and validation.

## Serialized fit changes the coverage assessment

**Stop before estimating a cassette share or flux.** Unlike S6B, the authors' Ensembl fit (Figshare file 53217281) contains individual junction feature summaries. We checked the six labeled libraries only. The article identifies 11j as the inhibitor. In each arm the reference skip has at least 20 assigned reads in every labeled replicate. Regional coverage is present. The alternative skip does not have positive rows in at least two inhibitor replicates. Neither inclusion boundary has a reported row in either arm. Missing summaries are not zeros.

| Path | DMSO replicates with a positive row | SMG1i replicates with a positive row |
| --- | ---: | ---: |
| Reference skip | 3/3 | 3/3 |
| Alternative skip | 3/3 | 1/3 |
| Cassette entry | 0/3 | 0/3 |
| Cassette exit | 0/3 | 0/3 |

Reference skip mean ± sample SD of feature counts was 65.3 ± 12.7 in DMSO and 39.3 ± 8.5 in SMG1i. These are coverage diagnostics without library-size adjustment. No differential effect is inferred. No reported alternative skip row reached 20. The prespecified regional read floor alone cannot establish completed inclusion. The serialized kinetics table has ENST00000371817 in all six labeled libraries, with no ENST00000371820 or ENST00000465877 rows. There is no matched target degradation contrast to estimate. The two missing inhibitor alternative-skip rows preclude a replicated complete-case skip contrast under the gate. Do not equate steady-state shares with flux.

[Reproduction script](../scripts/audit_gse289489_coverage.R) checks the deposited MD5, joins the fraction table to the treatment metadata, excludes unlabeled controls and rejects duplicate sample-path pairs. The [EZbakR documentation](https://github.com/isaacvock/EZbakR/blob/32a7d434afff646603e20fa83af3f4df7cd60b5d/R/EZbakRFractions.R#L383) defines n as feature-assigned reads. The exact software revision used for the deposit is unverified. A resource-intensive Python RDS parsing attempt was stopped before yielding results. Reanalysis used base R 4.5.0 (Debian 4.5.0-3) from the signed Debian archive.

```sh
Rscript --vanilla tests/test_gse289489_coverage.R
Rscript --vanilla scripts/audit_gse289489_coverage.R data/geo/GSE289489/ensembl.rds
```

This bounded result is specific to the processed HEK-293 data. It does not show suppression, absence of splicing or low expression in tissues. Resume on validated event-resolving replicate junction data or a relevant tissue dataset. A neuronal surrogate would not resolve the missing HEK-293 measurement or establish a dermal mechanism. Keep E340 unresolved and #36, #37 and #38 blocked.

## Access and reproducibility

Public checks on 2026-12-30. [NCBI molecular data policy](https://www.ncbi.nlm.nih.gov/home/about/policies/#data) permits use subject to possible contributor rights. [Final article](https://pmc.ncbi.nlm.nih.gov/articles/PMC13651330/) CC BY 4.0 except as noted. Figshare API license fields were empty. No redistribution rights assumed. Only aggregate observations and provenance shared.

Local commands, headers, source responses and checksums are under ignored `data/geo/GSE289489/`. For each tar header, request 512 bytes starting at offset 0, validate HTTP Content-Range and parse with Python tarfile.TarInfo.frombuf. Advance by 512 plus the member size rounded up to the next multiple of 512, stopping on an all-zero block. Compare sorted names with the non-NONE sample file list. Manifest rows are tab-separated decimal offset, name, size and SHA-256 of header bytes. The manifest hash is not a full TAR hash.

Resolve workbook relationships and shared strings in the XLSX archive. Check S2A–D and S6B for gene symbol and Ensembl gene ID. Cross-check S6B independently of gene naming for the five boundaries above with ±2 bp offsets. Compare Ensembl REST lookup records with expand=1 to the spliced paths. Verify Figshare MD5 against the article file metadata before inspection.

SHA-256 of local source responses and manifest:

```text
cf1ce5a9f4a979c85f8d74b4ecb20e5606b5e824a0a4c82bfccdc02114b23e34  series.txt
463702fda677a9ba7630223260bfc2ba9d182da2405826417ac1c0181a95bf89  gsm.txt
cd3f1aa71c46163bcca0aa34cb3d35d0499b49d78e0dd5ec5c0ac3b3944f1f9e  members.tsv
bad2b89cd9a722006dc4a5662b0e3231ed01be01ee79fef060386ce48963cda7  supp.xlsx
301742e285874eed172739d8fc4f6dfa4c9de098d94dfb2d9cccae247f664e17  pub.json
08d9cf17a5b32f6778e7e86e3389c63c118ef6c6267071bf7fc3d6a1df62b80a  pmc.html
c803ecdb44058050f537b815004f880af6ed74cd8091ebb886a836f4cea8ec11  ena.tsv
d0a3902ce31442804d0bd3c65a298a9a44c681f272e4a66ea78fb09510e29fad  ENST00000371817.json
dec7cd1e31af072dbe845daba126ca5a150f9a3326e35d6c889cd6124e0bf625  ENST00000371820.json
5dbba238559912aa0a88e7b4748f14c1646635635e6d547f358f1267cdbe797f  ENST00000465877.json
d705e59198875f763193d80cde23b29ccaad4b8caac3d1a081bcc6302325d31f  figarticle.json
f258550e751b43dfe51aa80d6ca94a9fcc5aa9eec4815bc29e6a8b5ac5537d48  ensembl.results
0513b54802bea53f4934b7d3443c151d2103a50310530fa6d2706feeabc20753  mix.gtf
9201f5a491ebd2a4118f7a2ab8b0cc2cb3cb3df6d7204accc8c59a7a51da8673  ensembl.rds
c99a36bb9daa8c6d14dc505a11a860a8a9cca7a5c94bf5c3961542decf563dad  ncbipolicy.html
bfb23cfd6d520b527328d52c1eeaac606266971d7d353dcbcd073b95e78084b2  preprint.json
```

## Independent check

A separate Codex scientific reviewer verified source identity, 96 matching member names, transcript paths, S2A/B identifiers and aggregate means and the missing targets in S2C/D and all 252,555 S6B rows at 96eab9e. No material objection to the processed-table limit. No human expert review.

The same independent reviewer rechecked the serialized fit contribution at 0ca2c1a, matched its MD5, ran the R checks and independently reproduced the aggregate coverage, control exclusions and target kinetics availability. No material objection to closing the processed-data question at the coverage gate. Additional validation ran 651 Python tests with 631 passes and 20 skips for optional dependencies, research environments or local inputs. The separate base R checks passed.
