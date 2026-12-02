# GSE305928: COL5A1 and COL5A2 under fibroblast mechanical perturbation

Checked 2026-12-02. Exploratory T03/T02 follow-up. No treatment is recommended.

## Decision

Treat GSE305928 as a context-only mechanobiology resource. It does not support a cEDS treatment candidate or a collagen V restoration claim.

## Verified study context

Quan et al. studied human skin dermal fibroblast mechanics in aging, not cEDS. Their 2026 primary paper links its RNA-seq data to GSE305928. The article reports altered fibroblast spreading, TGF-β/Smad and YAP/TAZ signaling, and collagen homeostasis in aged skin and cell culture. [Quan et al., 2026](https://pubmed.ncbi.nlm.nih.gov/42586406/), PMID 42586406, DOI 10.1016/j.jid.2026.07.028.

In culture, the paper reports reduced COL1A1 and CTGF and increased MMP-1 after latrunculin A (LatA). Its Figure 6 describes reversal of these measures after a 24-hour washout. Its RNA-seq panel reports partial reversal of about one-third of differentially expressed genes after an eight-hour washout. These are type I collagen and broader ECM observations, not type V collagen findings.

GEO lists 12 primary human dermal fibroblast samples: three `genotype` labels and four conditions per label. Each label has one DMSO sample, one LatA 24-hour sample, one `rec2h` sample, and one `rec8h` sample. GEO does not establish whether the labels are independent donors, cell lines, or biological replicates. [GSE305928](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE305928).

The GEO treatment protocol says LatA was removed for four or eight hours in some experiments. Sample titles are numeric; treatment characteristics include `rec2h` and `rec8h`. The paper's eight-hour RNA-seq recovery agrees in duration with GEO's `rec8h` label, but sample-level correspondence is unverified. The generic protocol conflicts with the `rec2h` label, which remains unresolved.

## Reproducible descriptive analysis

I downloaded the GEO count matrix on 2026-12-02. The compressed file was 539,597 bytes with SHA-256 `15909f4f51cbd71d81f7d58c9a23d4430f87384230c279c5543b9c5744bb94e8`. This matches the earlier GSE305928 audit. The count table directly includes COL5A1 and COL5A2.

For each GEO label and condition, I divided target-gene counts by the sample's sum of non-`__` gene counts and multiplied by one million. I then divided each non-control CPM by its within-label DMSO CPM. This is descriptive library-size normalization, not inferential differential expression. GEO does not confirm that labels represent paired donors.

| Gene | LatA 24h / DMSO, labels 307 / 3157 / 3159 | `rec2h` label / DMSO | `rec8h` label / DMSO |
| --- | --- | --- | --- |
| COL5A1 | 0.357 / 0.417 / 0.431 | 0.330 / 0.389 / 0.384 | 0.320 / 0.453 / 0.470 |
| COL5A2 | 0.559 / 0.555 / 0.614 | 0.494 / 0.503 / 0.546 | 0.602 / 0.724 / 0.698 |

Neither gene's normalized CPM reached its within-label DMSO value under any GEO condition. COL5A2 moved closer to control under the `rec8h` label in all three labels. COL5A1 did not show a consistent recovery pattern. These observations do not establish a statistically supported absence of recovery.

The paper's eight-hour global RNA recovery and GEO's `rec8h` label agree in stated duration. Their exact sample-level correspondence remains unverified. The 24-hour type I marker washout is a separate assay. These outcomes differ from the type V gene-specific CPM values. This analysis does not measure collagen V protein, secretion, assembly, matrix deposition, fibril organization, or function.

## Interpretation and limits

This dataset supports the testability of fibroblast mechanical state as a matrix-regulation context. The three GEO labels show descriptive LatA-associated reductions in type V RNA, but timing, donor identity, and sample independence remain unresolved. No cEDS sample or COL5A1 genotype is reported.

Alternative explanations include library-composition effects, label-specific cell differences, batch effects, incomplete recovery, and a genuine difference between type V and type I regulation. One sample per label and condition prevents estimating within-condition biological variance. Donor identity, true biological pairing, the original differential-expression pipeline, raw FASTQs, and sample-level mapping to the published RNA-seq figure remain unverified. Simple CPM ratios cannot separate these explanations.

The competing hypothesis is that restoring fibroblast spreading improves selected ECM functions without restoring type V RNA. A cEDS test would require genotype-confirmed cells and paired mechanical controls. It would measure morphology or force, COL5A1/COL5A2 RNA, assembled secreted collagen V, deposition, and a prespecified matrix-function endpoint. RNA recovery alone would not demonstrate compensation.

No new issue was opened. Existing issue [#36](https://github.com/lurifaxel/eds/issues/36) covers cell and assay qualification. The specific GSE305928 audit is complete under [issue #2](https://github.com/lurifaxel/eds/issues/2); broader LINCS audits remain parked. No drug ranking was performed.

## Reproduction and provenance

Download `GSE305928_readcount.txt.gz` from the GEO supplementary-files page. Verify the SHA-256 above, then run `python3 scripts/inspect_gse305928.py /path/to/GSE305928_readcount.txt.gz`. The script reports matched per-label CPM and ratios. It preserves GEO recovery labels without inferring missing metadata.

The generated [summary JSON](gse305928-recovery-results.json) contains derived CPM and ratios, not the count matrix. The raw matrix and GEO sample records were not committed. Source-specific redistribution terms were not independently reviewed. An independent AI reviewer verified the checksum, sample mapping, calculations, and interpretation. The reviewer requested clarifications about sample labels, recovery timing, and donor pairing; all were incorporated. Raw FASTQs, figure sample provenance, donor metadata, and the original differential-expression pipeline remain unverified. This assessment does not replace qualified specialist review.
