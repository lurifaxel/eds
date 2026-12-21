# COL5A1 short-3′ UTR transcript: how well is the annotated model supported?

Issue [#192](https://github.com/lurifaxel/eds/issues/192). Written 2026-12-21. **Provisional; no independent review yet.** Standalone companion to the unmerged #70 seed-site report (branch `research/issue-70-mir29-seed-sites`, not touched here).

**Annotation support is not expression.** Everything below concerns how an annotation resource describes a model. None of it is an expression result, and none of it says which COL5A1 isoform dermal fibroblasts use. This report does not restate #170's exploratory GTEx counts as evidence and does not reopen the #70 statistics.

## Verdict

**Keep the caveat at its present weight. Do not downgrade it and do not close the miR-29 line.** The question was bounded to annotation credibility. It could be only partly answered, because the Ensembl host was refused and the held PolyASite output cannot address the short model's 3′ end. The criteria in #192 for downgrade (low support, not MANE/basic, no independent 3′-end evidence) were met in part and could not be confirmed in whole. The criteria for closure (well supported with skin 3′-end evidence) were not met on any point. Under the issue's own rule an unresolved case leaves the caveat standing. The #70 report needs one clause added to identify the model; its weight is unchanged (below).

## 1. The model, by identifier

All Ensembl values come from the REST responses already recorded in the committed [#75 map](col5a1-mir29-transcript-map.json) (`current_ensembl_release_at_access: 116`, GRCh38, accessed 2026-12-03). Response hashes recorded there: gene lookup `4d91ee72377b884d4ca8090858aea2649aa94f1d1b57f96d88b4b47ade4f7e7a`; cDNA `e4a95d2e13a7b9b7711b8a602fa02e64393e59a3d7da9f817954fbbea4c6595c`; CDS `674e7003373d46fe1f1a294e8b31c5d7bdd3875d4c2c94b0b007872ad8c5ac75`. These were not re-fetched.

| Field | `ENST00001122498.1` (short model) | `ENST00000371817.8` (long, for contrast) |
| --- | --- | --- |
| Biotype | protein_coding, translated | protein_coding, translated |
| Ensembl canonical | no | yes |
| cDNA / CDS / 3′ UTR (nt) | 3,035 / 2,472 / 99 | 8,442 / 5,517 / 2,540 |
| Exons | 26 | 66 |
| 3′-end coordinate | chr9:134,769,539 (+ strand, GRCh38, 1-based) | chr9:134,844,843 |
| Transcript support level | **not recorded** | not recorded |
| MANE / basic / CCDS flags | **not recorded** | not recorded |

**Support level and flags could not be established.** The committed lookup fields show `transcript_support_level: null` and `tags: []` for all ten COL5A1 transcripts, including the canonical long transcript. NCBI independently records that `NM_000093.5` is MANE Select and cross-references `ENST00000371817.8` (efetch db=gene id=1289; gene record SHA-256 `c855944ae5a139d4569e9f7ded674db998688d503c0ffa7efb1ebf13d8044c11`). The lookup endpoint output therefore omits these fields, and the empty values mean "not captured", not "absent". I did not record TSL, basic or CCDS status for the short model and do not infer them.

What the committed record does show about its structure:

- The short model shares 24 of its 25 non-terminal exons exactly with the long model (it differs only in the first exon's start). Its terminal exon (134,769,255–134,769,539, 285 nt) lies **inside an intron of the long models**, between long exons ending 134,768,463 and starting 134,772,790. It overlaps no exon of the long model.
- Its CDS is 44.8% of the long CDS (2,472 versus 5,517 nt). It is a truncated coding model with an alternative terminal exon, not a long model with a shorter UTR. Its short UTR is a consequence of ending early, so the absence of miR-29 sites follows from the missing downstream sequence.
- `ENST00001122498` does not appear in the NCBI Gene record for COL5A1 (0 occurrences in the efetch XML above). The two translated RefSeq transcripts cross-reference `ENST00000371817.8` and `ENST00000371820.5` only.

## 2. PolyASite v3.0 skin clusters: not answerable from held data

The question was whether any skin-supported cluster coincides with chr9:134,769,539. **This cannot be settled.**

- The 726 MB atlas (SHA-256 `366dc2acb97b127c473ebafd81bd5391aecad5550a3e3145abf37d3dbfff61e6`) was processed once and not kept. It is not on disk in this clone.
- The #75 script kept an atlas row only if it fell inside the 3′ UTR of a release-108 translated transcript. The eight retained skin sites span 134,842,774–134,844,842, wholly in the long UTR region. A cluster near 134,769,539 would have been discarded, so the committed output is silent on it, not negative.
- `polyasite.unibas.ch` is refused by this session's proxy (403, 2026-12-21), so the atlas could not be re-downloaded.
- Its skin samples are all one project (AgingSkinAtlas) with no cell-type annotation (#75), so even a hit would not show fibroblast use. The atlas is also built on GENCODE 42 annotation, so a cluster there would test the 3′ end, not the model.

Requirement for closing this item: the atlas file re-supplied or the host opened, then one look-up of chr9:134,769,539 ± a stated window.

## 3. RefSeq: no equivalent short-3′ UTR variant

NCBI Gene (1289) links four RefSeq RNAs (`elink gene_nuccore_refseqrna`, 2026-12-21). Re-parsed from efetch GenBank records by `scripts/analyze_issue192_short_utr.py`:

| Accession | Status | CDS | 3′ UTR (nt) | GenBank SHA-256 |
| --- | --- | --- | --- | --- |
| `NM_000093.5` | reviewed, MANE Select | 386..5902 | 2,540 | `0f3fe4c483557dfdb1c2e1e64f6ac61c723efffce0cb9ac8853881b9f79af66e` |
| `NM_001278074.1` | reviewed | 384..5900 | 2,555 | `e38b1487d5f8462cdfc5392abb7f1efb43df248999fe12c24aadf744d70c80a2` (matches the #75 hash) |
| `XM_017014266.3` | Gnomon model, GRCh38 | 386..5533 | 2,194 | `ab2e67c539774d27c226317e354ba79f39a801c4b460461d3fae1f40fec26a66` |
| `XM_054361962.1` | Gnomon model, T2T-CHM13 | 386..5533 | 2,194 | `ef45bb7bf0a1a6d836b36c881236e914b1865f555c2f4eada4ea15670727beea` |

No RefSeq RNA has a UTR near 99 nt; the shortest is 2,194 nt. The two predicted models have a shorter CDS than variant 1 but a long 3′ UTR; this is a different feature from the Ensembl model and was not analysed further. Scope limit: this is the RefSeq set linked to the gene record, not a search of every historical or non-RefSeq record. GenBank also lists mRNA `HF583467` (255 nt, "alternative protein COL5A1"), which was not examined.

## 4. What this does and does not support

- **Established (annotation):** the short model exists in Ensembl 116 as `ENST00001122498.1`, is not the canonical transcript, has a truncated CDS ending in an intronic terminal exon, and has no RefSeq or NCBI-Gene counterpart.
- **Not established:** TSL, basic and CCDS status (not captured; Ensembl unreachable); any independent 3′-end evidence (atlas not held); whether the transcript is expressed in any tissue; its abundance relative to the long models.
- **Why not downgrade:** a model absent from RefSeq and non-canonical is weak evidence of low support (absence from a curated set is not evidence the transcript is not real), and the two missing items (TSL and 3′-end evidence) are the decisive ones. A model can be poorly annotated and still be expressed.
- **Why not close:** nothing here shows the short model is used in skin or fibroblasts.

## Access and provenance

- Ensembl REST, ftp.ensembl.org, www.ensembl.org, www.gencodegenes.org and polyasite.unibas.ch: each refused with `CONNECT tunnel failed, response 403` from the proxy, 2026-12-21. Ensembl 116 live records were therefore not re-read; all Ensembl values are from the committed #75 responses.
- NCBI eutils reached 2026-12-21 (esearch/esummary/elink/efetch). Local copies in gitignored `data/issue-192-short-utr/`.
- Reproduce: `python3 scripts/analyze_issue192_short_utr.py --genbank NM_000093.gb NM_001278074.gb XM_017014266.gb XM_054361962.gb --out research/issue-192-short-utr-summary.json` (standard library only). Output committed as [issue-192-short-utr-summary.json](issue-192-short-utr-summary.json); tests in `tests/test_analyze_issue192_short_utr.py`.
- Registered as S552–S555 and E311–E314.

## Change required in the #70 report

One line, to apply when that branch merges: after its sentence naming the short release-116 model as the main caveat, append "(the model is `ENST00001122498.1`, non-canonical with a truncated CDS and an intronic terminal exon, with no RefSeq counterpart; its transcript support level and 3′-end support could not be established, #192, which leaves this caveat at full weight)".

## Next actions

Re-run with Ensembl access to record TSL, basic and CCDS flags; re-supply the PolyASite atlas to look up chr9:134,769,539. Neither would show expression. Qualified human review remains outstanding.
