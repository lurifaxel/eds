# GEO sample and contrast audit

Issue [#1](https://github.com/lurifaxel/eds/issues/1). Checked 2026-12-02. This is a metadata and header audit, not a differential expression analysis.

**Update 2026-12-04:** The focused [GSE264169 mapping audit](gse264169-mapping-audit.md) resolved the day-14 cilengitide arm at group level and added a descriptive target-CPM summary. It does not resolve two individual raw-count identities or the conflicting day-19 transfer fields.

## Decision: human signature is confounded

GSE117680 has four cEDS arrays and nine controls. All cases were scanned on 2016-06-08. Three controls were scanned on 2012-10-05 and six on 2014-09-02.

These dates are embedded in the original CEL headers. The case indicator is identical to the indicator for the 2016 scan date. An unrestricted model cannot separately estimate disease and scan-date effects from these samples.

This does not prove that scan date caused any observed expression difference. It does mean the case-control contrast cannot independently establish a disease-specific signature. Do not use it as an unqualified cEDS signature for drug ranking.

The original study reports qPCR on separate RNA extractions from four cases and six controls. This supports targeted technical follow-up but does not deconfound the genome-wide array contrast. Independent, contemporaneously processed genotype-defined samples are needed. [Original study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6361458/)

GEO submission dates also differ by group. Submission dates are not scan dates and should not be used as evidence of assay timing.

## Human sample and mutation mapping

The [sample inventory](geo-sample-inventory.csv) links GEO patient titles to P1–P4 in the [original supplementary table](https://doi.org/10.1371/journal.pone.0211647.s001). Two patients have reported COL5A1 haploinsufficiency. The other two have reported dominant-negative COL5A1 or COL5A2 variants. These are publication classifications, not independent clinical variant reinterpretations.

All nine controls also appear in GSE102042. Shared controls are not independent replication. Culture conditions, passage, case/control processing, and other batches need further verification.

## Mouse count and sample ambiguities

- The GSE264169 series describes a day 14 wild-type fibroblast transfer arm. Titles for GSM8213378–80 include `fibro`, but their treatment fields say only `wounded`.
- GSM8213384–86 titles indicate day 19 CKO samples, while their treatment fields say `wounded+WT fibroblasts`. These fields conflict. Do not assign transfer status without clarification.
- Two raw count headers, `CKO1-f_D14` and `CKO2-g_D14`, resemble GEO titles `CKO_f_D14` and `CKO_g_D14`. The extra digits are unexplained. Their mappings are provisional.
- The cilengitide file has 12 count columns matching the 12 relevant GEO titles. Four cilengitide samples omit time from their individual characteristics. The series design says day 14.
- The raw file has 29,082 RefSeq rows and 22,831 distinct gene labels. Of 3,906 repeated gene labels, 377 have identical count vectors across their rows. Another 3,529 have differing vectors.
- The GEO sample processing fields describe uniquely aligned reads, exon counting in SeqMonk, and mm9. Resolve transcript and exon counting semantics before aggregating rows. Repeated labels alone do not prove double counting.

These observations come from [GSE264169](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE264169) and its two [supplementary count files](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE264nnn/GSE264169/suppl/). Confirm treatment labels and provisional mappings with original records before interpreting contrasts.

## Reproduction and provenance

- Run `python3 scripts/fetch_geo.py` to acquire GEO series and sample records. Then resolve the content-addressed sample file from its manifest:

```sh
python3 scripts/geo_cel_scan_dates.py "data/geo/$(python3 -c 'import json; print(next(r["file"] for r in json.load(open("data/geo/manifest.json")) if r["accession"] == "GSE117680" and r["target"] == "gsm"))')"
```
- [CEL header results](gse117680-cel-scan-dates.csv) include exact URLs, timestamps, and SHA-256 hashes of the first 32,768 decompressed bytes. They are not hashes of complete CEL files.
- The scan-date command reads only the header, not the full CEL files. It does not determine sample preparation dates or prove a causal batch effect.
- The human supplementary table was accessed at the DOI above. GEO sample records provide GSM-to-patient labels. The sample inventory preserves both raw labels and publication classifications.
- Count files were downloaded on 2026-12-02 from the supplementary directory. SHA-256 of compressed `GSE264169_raw_counts.txt.gz`: `d12a3508b883bd841923c17b63b5ef34dda8349dd09c7311a5fc37328fbde467`.
- SHA-256 of compressed `GSE264169_cil_rnaseq2.txt.gz`: `e9ef856d2c282011834f04e94e7b35b62d77b7f1d25279e7b59e184dae10cd5c`. The count files are not redistributed here.
- Row counts use tab-separated parsing. Count vectors use the 23 sample columns, excluding identifiers, gene length, and trailing empty columns.

The sample and count matching is exploratory. Independent review and source clarification are required before treating ambiguous mappings as verified.

## Independent critical review

A separate AI reviewer independently reproduced the 13 CEL header timestamps and hashes. The reviewer also reproduced mouse count-file hashes, column names, and repeated-label counts. The reviewer identified a stale reproduction path; it was corrected and tested. This targeted review is not specialist or systematic review.
