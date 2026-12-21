# COL5A1 short-3′ UTR transcript: how well is the annotated model supported?

Issue [#192](https://github.com/lurifaxel/eds/issues/192). Written 2026-12-21. **Provisional; two independent reviews applied (version 3). The second found no material issue; qualified human review is pending.** Standalone companion to the unmerged #70 seed-site report (branch `research/issue-70-mir29-seed-sites`, not touched here).

**Annotation support is not expression.** Everything below concerns how an annotation resource describes a model. None of it is an expression result, and none of it says which COL5A1 isoform dermal fibroblasts use. This report does not restate #170's exploratory GTEx counts as evidence and does not reopen the #70 statistics.

## Verdict

**Partial downgrade of the #70 caveat, on structural grounds only. Do not close the miR-29 line.** The #70 caveat's premise is that, if dermal fibroblasts predominantly express the short-UTR isoform, every site counted is absent from "the transcript that matters". That premise is refuted on annotation and protein structure alone, with no expression claim: the short model is in the long reading frame for its first 762 codons, then stops inside the triple-helical region (§1a). It encodes none of the C-terminal region of pro-α1(V) and so cannot supply a trimerisation-competent chain for a collagen V molecule, whatever its abundance. Even if this transcript dominated the mRNA pool, the miR-29 sites would still sit on the only transcripts that can give a trimerisation-competent chain. The caveat is weakened because the short model cannot be the transcript that matters for *functional collagen V output*, not because it is lowly expressed.

What this does not do: it does not establish that the transcript is unexpressed, and it does not show it is an artefact. Transcript support level and independent 3′-end evidence could not be obtained and stay recorded as **unresolved**; they bear on whether the model is real, not on whether it can matter for functional collagen V. Nothing here shows skin or fibroblast use, so the closure criterion of #192 is not met. #192's downgrade branch lists "not MANE" (now established, §1) and "plausibly a truncated model" (now met and verified, §1a) among its criteria; the other two, and the “basic” half of the second criterion, are the unobtainable items.

## 1. The model, by identifier

All Ensembl values come from the REST responses already recorded in the committed [#75 map](col5a1-mir29-transcript-map.json) (`current_ensembl_release_at_access: 116`, GRCh38, accessed 2026-12-03; the live Ensembl hosts were refused on 2026-12-21, so these are second-hand values dated 2026-12-03). Response hashes recorded there: gene lookup `4d91ee72377b884d4ca8090858aea2649aa94f1d1b57f96d88b4b47ade4f7e7a`; cDNA `e4a95d2e13a7b9b7711b8a602fa02e64393e59a3d7da9f817954fbbea4c6595c`; CDS `674e7003373d46fe1f1a294e8b31c5d7bdd3875d4c2c94b0b007872ad8c5ac75`. These were not re-fetched.

| Field | `ENST00001122498.1` (short model) | `ENST00000371817.8` (long, for contrast) |
| --- | --- | --- |
| Biotype | protein_coding, translated | protein_coding, translated |
| Ensembl canonical | no | yes |
| cDNA / CDS / 3′ UTR (nt) | 3,035 / 2,472 / 99 | 8,442 / 5,517 / 2,540 |
| Exons | 26 | 66 |
| 3′-end coordinate | chr9:134,769,539 (+ strand, GRCh38, 1-based) | chr9:134,844,843 |
| Transcript support level | **not recorded** | not recorded |
| MANE | **not MANE Select** (established, below) | MANE Select |
| basic / CCDS flags | **not captured** | not captured |

**MANE is established; the rest is not.** `NM_000093.gb` (SHA-256 `0f3fe4c4…af66e`) carries `MANE Ensembl match :: ENST00000371817.8` and the gene XML names no second MANE pairing, so `ENST00001122498.1` is definitively not MANE Select, and no RefSeq RNA linked to the gene is MANE Plus Clinical. COL5A1 MANE Select is `NM_000093.5` / `ENST00000371817.8` (NCBI, 2026-12-21). Being non-MANE is nearly uninformative on its own, since only one transcript per gene can hold it. **Support level, basic and CCDS status could not be established.** The committed lookup fields show `transcript_support_level: null` and `tags: []` for all ten COL5A1 transcripts, including the canonical long transcript. NCBI independently records that `NM_000093.5` is MANE Select and cross-references `ENST00000371817.8` (efetch db=gene id=1289; gene record SHA-256 `c855944ae5a139d4569e9f7ded674db998688d503c0ffa7efb1ebf13d8044c11`). The lookup endpoint output therefore omits these fields, and the empty values mean "not captured", not "absent". I did not record TSL, basic or CCDS status for the short model and do not infer them.

What the committed record does show about its structure:

- All 25 of the short model's pre-terminal exons are shared exactly with the full-length models `ENST00000371820` and `ENST00001136603` (both 66 exons, 2,540-nt 3′ UTR, CDS start 464); it is 24 of 25 against the canonical `ENST00000371817`, whose first exon starts 79 nt later. Its terminal exon (134,769,255–134,769,539, 285 nt) lies **inside an intron of the long models**, between long exons ending 134,768,463 and starting 134,772,790. It overlaps no exon of the long model.
- It is a truncated coding model with an alternative terminal exon, not a long model with a shorter UTR (CDS 2,472 versus 5,517 nt; the domain consequence in §1a matters more than the length ratio). Its short UTR is a consequence of ending early, so the absence of miR-29 sites follows from the missing downstream sequence.
- `ENST00001122498` does not appear in the NCBI Gene record for COL5A1 (0 occurrences in the efetch XML above). The two translated RefSeq transcripts cross-reference `ENST00000371817.8` and `ENST00000371820.5` only.
- The committed `gencode_42_genes.COL5A1` in the #75 map lists seven transcripts and `ENST00001122498` is not among them, so the model is new since Ensembl 108 / GENCODE 42. The recency cuts both ways: it is a recent addition, plausibly from a long-read expansion that would itself imply some read support (the source of the Ensembl 116 addition was not established, so this is speculation and nothing here rests on it), and it was absent from the annotation that older resources were built on.

### 1a. Domain arithmetic: what the short model encodes

Checked 2026-12-21 against the committed #75 map and `NM_000093.gb` (feature table; UniProt P20908.3 propagated features; mRNA coordinates, 1-based).

- Short model: 5′ UTR 464 nt (`cds_start_0based` 464, identical to `ENST00000371820`), cDNA 3,035, CDS 2,472 nt, terminal exon 285 nt of which 99 nt is 3′ UTR. Coding part of the terminal exon = 285 − 99 = 186 nt (61 residues plus stop, intron-derived). CDS carried by the 25 pre-terminal exons = 2,472 − 186 = 2,286 nt = **762 codons, phase 0**, base-for-base the long reading frame from the same ATG. The phase is established from the primary record, not inferred: `NM_000093.5`'s own exon table gives exon 25 as mRNA 2618..2671, so the shared junction falls at 2671 and 2671 − 385 = 2,286 = 3 × 762, a codon boundary. Only the genomic exon identities are second-hand, from the committed #75 map. Check: 2,472 nt = 824 codons = 823 residues plus stop = 762 + 61.
- Long chain: `NM_000093.5` CDS `386..5902` (5,517 nt, 1,838 residues plus stop). Residue *n* occupies mRNA positions 386+3(*n*−1) to 388+3(*n*−1). The 762 shared codons therefore end at mRNA position 386 + 2,286 − 1 = **2671**.
- Record features: `mat_peptide 497..5200`; `Region: Triple-helical region 2060..5095` = residues 559–1570 (1,012 residues; (2060−386)/3+1 = 559, (5095−386+1)/3 = 1570). The record has no feature labelled C-propeptide. The sequence after 5200 (702 nt, 233 residues plus stop) and after the helix (5096..5902, 807 nt, 268 residues plus stop) is the C-terminal telopeptide and propeptide (NC1) region. The telopeptide half is record-supported: `Region: Nonhelical region 5096..5200` is annotated, and `mat_peptide 497..5200` implies the 5201..5899 remainder is cleaved from the mature chain. Only the identification of that remainder as the C-propeptide (NC1) rests on the general fibrillar-collagen domain layout rather than on a record feature.
- Overlap: shared residues inside the helix = 762 − 559 + 1 = **204 of 1,012 (about 20%)**. The remaining 808 helix residues (mRNA 2672..5095) and all 268 residues after the helix are not encoded by the short model.
- Biology used (general collagen knowledge, not from this record): the C-propeptide of fibrillar procollagen chains directs chain selection and trimerisation, so a chain without it cannot assemble into a collagen V trimer. The 61 intron-derived residues at the end are not from the long chain and are not claimed to have any function.
- Not claimed: that the transcript is unexpressed or an artefact, that a truncated product is made or stable, or that it has no other role.

## 2. PolyASite v3.0 skin clusters: not answerable from held data

The question was whether any skin-supported cluster coincides with chr9:134,769,539. **This cannot be settled.**

- The 726 MB atlas (SHA-256 `366dc2acb97b127c473ebafd81bd5391aecad5550a3e3145abf37d3dbfff61e6`) was processed once and not kept. It is not on disk in this clone.
- The #75 script kept an atlas row only if it fell inside the 3′ UTR of a release-108 translated transcript. The eight retained skin sites span 134,842,774–134,844,842, wholly in the long UTR region. A cluster near 134,769,539 would have been discarded, so the committed output is silent on it, not negative.
- `polyasite.unibas.ch` is refused by this session's proxy (403, 2026-12-21), so the atlas could not be re-downloaded.
- Its skin samples are all one project (AgingSkinAtlas) with no cell-type annotation (#75), so even a hit would not show fibroblast use. PolyASite v3.0 is built on GENCODE 42 annotation, in which this transcript does not exist (§1), so the atlas could not have annotated its 3′ end even if the file were on disk; a cluster there would test the genomic position, not the model.

Requirement for closing this item: the atlas file re-supplied or the host opened, then one look-up of chr9:134,769,539 ± a stated window.

## 3. RefSeq: no equivalent short-3′ UTR variant

NCBI Gene (1289) links four RefSeq RNAs (`elink gene_nuccore_refseqrna`, 2026-12-21). Re-parsed from efetch GenBank records by `scripts/analyze_issue192_short_utr.py`:

| Accession | Status | CDS | 3′ UTR (nt) | GenBank SHA-256 |
| --- | --- | --- | --- | --- |
| `NM_000093.5` | reviewed, MANE Select | 386..5902 | 2,540 | `0f3fe4c483557dfdb1c2e1e64f6ac61c723efffce0cb9ac8853881b9f79af66e` |
| `NM_001278074.1` | reviewed | 384..5900 | 2,555 | `e38b1487d5f8462cdfc5392abb7f1efb43df248999fe12c24aadf744d70c80a2` (matches the #75 hash) |
| `XM_017014266.3` | Gnomon model, GRCh38 | 386..5533 | 2,194 | `ab2e67c539774d27c226317e354ba79f39a801c4b460461d3fae1f40fec26a66` |
| `XM_054361962.1` | Gnomon model, T2T-CHM13 | 386..5533 | 2,194 | `ef45bb7bf0a1a6d836b36c881236e914b1865f555c2f4eada4ea15670727beea` |

No RefSeq RNA has a UTR near 99 nt; the shortest is 2,194 nt. The two predicted models have a shorter CDS than variant 1 but a long 3′ UTR; this is a different feature from the Ensembl model and was not analysed further. Scope limit: this is the RefSeq set linked to the gene record, not a search of every historical or non-RefSeq record. GenBank also lists `HF583467` ("Homo sapiens COL5A1 gene for alternative protein COL5A1, isolate 151713"); one `esummary` call on 2026-12-21 (response SHA-256 `bcd2abc2ad9f75c2634a4e4a242c59257d4f283a834e1d3012b78fbd802b05b2`) gives 255 nt in total, so it cannot be a COL5A1 mRNA variant of any UTR length and is not a counterpart (S556).

## 4. What this does and does not support

- **Established (annotation and structure):** the short model exists in Ensembl 116 as `ENST00001122498.1` (second-hand values, accessed 2026-12-03), is not MANE Select and not canonical, is new since Ensembl 108, has no RefSeq or NCBI-Gene counterpart, and encodes the first 762 residues of pro-α1(V) (204 of the 1,012 triple-helical residues) followed by 61 intron-derived residues, with none of the C-terminal region (§1a).
- **Consequence, structural only:** it cannot be the transcript that matters for functional collagen V output at any abundance, so the #70 premise "every site is absent from the transcript that matters" fails.
- **Not established (unresolved):** transcript support level, basic and CCDS status (not captured; Ensembl unreachable); any independent 3′-end evidence (atlas not held); whether the transcript is expressed in any tissue; its abundance relative to the long models. An earlier draft called the first two "decisive"; that was asserted, not argued. They bear on whether the model is real, not on whether it can matter for functional collagen V.
- **Why partial, not full, downgrade:** the issue's downgrade criteria are only partly met (not MANE and a truncated model are verified; TSL and 3′-end evidence are not), and non-MANE status is nearly uninformative on its own. A truncated product could in principle have other roles; that is not examined.
- **Why not close:** nothing here shows the short model is used in skin or fibroblasts, which the closure branch of #192 requires.
- **Annotation support is not expression**, and nothing in this report is an expression result.

## Access and provenance

- Ensembl REST, ftp.ensembl.org, www.ensembl.org, www.gencodegenes.org and polyasite.unibas.ch: each refused with `CONNECT tunnel failed, response 403` from the proxy, 2026-12-21. Ensembl 116 live records were therefore not re-read; all Ensembl values are from the committed #75 responses.
- NCBI eutils reached 2026-12-21 (esearch/esummary/elink/efetch). Local copies in gitignored `data/issue-192-short-utr/`.
- Reproduce: `python3 scripts/analyze_issue192_short_utr.py --genbank NM_000093.gb NM_001278074.gb XM_017014266.gb XM_054361962.gb --out research/issue-192-short-utr-summary.json` (standard library only). Output committed as [issue-192-short-utr-summary.json](issue-192-short-utr-summary.json), which still reports `cds_fraction_of_long: 0.448`, a true length ratio; the decision-relevant figure is the protein coverage, 762 of 1,838 residues (§1a), not the CDS length ratio; tests in `tests/test_analyze_issue192_short_utr.py`.
- Registered as S552–S556 and E311–E315.

## Change required in the #70 report

One clause, to apply when that branch merges: after its sentence naming the short release-116 model as the main caveat, append "(the model is `ENST00001122498.1`, not MANE Select, with a CDS that leaves the long reading frame inside the triple-helical region after 762 of 1,838 residues, into an alternative terminal exon, and encodes none of the C-terminal region, and with no counterpart among the RefSeq RNAs linked to the COL5A1 gene record; it therefore cannot supply a trimerisation-competent chain, so this caveat is partly downgraded on structural grounds; its transcript support level and independent 3′-end evidence could not be established and nothing here is an expression result, #192)".

## Next actions

Re-run with Ensembl access to record TSL, basic and CCDS flags; re-supply the PolyASite atlas to look up chr9:134,769,539. Neither would show expression. Qualified human review remains outstanding.
