# GTEx fibroblast transcript-end feasibility audit

Issue [#170](https://github.com/lurifaxel/eds/issues/170). Provisional feasibility assessment, 2026-12-11. Independent review is pending.

## Question and conclusion

Do public GTEx v9 long-read counts establish whether cultured human skin fibroblasts use COL5A1 transcript models carrying or omitting the five previously mapped miR-29 seed matches?

The public files and API establish that the six selected sample IDs represent cultured skin fibroblasts, but do not establish their preparation or perturbation conditions. The prespecified primary analysis therefore has no verified eligible controls. The count summaries below are exploratory only and excluded from primary evidence. The FLAIR annotation also lacks explicit UTR features and does not resolve complete COL5A1 transcript ends. These data do not justify dropping either transcript reference from future assay design.

This is not selective enrichment, a binding-site result, or evidence of cEDS biology. No protein, matrix, or functional endpoint was measured.

## Sources and scope

Glinos et al. generated Oxford Nanopore cDNA data from GTEx tissue and cell-line samples. The authors report five fibroblast cell lines tested with PTBP1 knockdown and control conditions, replicate sequencing used to increase depth, and 3′ bias in long-read data. They describe the control-versus-knockdown comparison as a perturbation analysis [S443](https://doi.org/10.1038/s41586-022-05035-y).

The GTEx v9 portal provides an FLAIR GTF, raw transcript-count matrices for FLAIR and GENCODE v26, and TPM matrices. It identifies GRCh38/hg38 as the reference and says the FLAIR annotation was built after combining samples. The FLAIR GTF file describes filtered transcript models, not per-sample end completeness [S444](https://gtexportal.org/home/downloads/adult-gtex/). GENCODE release 26 is the corresponding GRCh38.p10 reference annotation [S447](https://www.gencodegenes.org/human/release_26.html).

GTEx terms require portal acknowledgement and prohibit implying endorsement. Data are provided without warranty [S445](https://gtexportal.org/home/license). No raw reads, WGS, donor variants, or controlled-access material were retrieved. Local processed data and all sample-level values remain under ignored `data/issue-170-gtex-transcript-ends/`. The public report contains aggregate counts only. No age, sex, or genotype fields were used.

## Sample mapping

Each count matrix contains one transcript-name column and 92 sample columns. The GTEx API identifies six `0008` sample IDs as skin-derived cultured fibroblasts. Their nine count columns map to six donor-derived lines, not nine biological replicates. The API fields inspected establish tissue identity, not culture or perturbation status [S446](https://gtexportal.org/api/v2/redoc).

Five donor codes in the matrix also have `_ctrl` and `_exp` columns, including numbered columns. Both arms were excluded. The article reports PTBP1 control and knockdown experiments, but the available API response and article text did not establish the condition or replicate relationship for the six unsuffixed sample IDs. We do not infer their status from their names. A source-authored sample-to-condition and library-replicate crosswalk is required before any column can qualify as baseline or control.

No cEDS cases or mutation subtypes are represented in the six-line analysis. The result cannot be stratified by COL5A1 haploinsufficiency or dominant-negative mechanism.

## Prespecified analysis

Before opening count values, [the frozen analysis plan](issue-170-analysis-plan.md) fixed COL5A1 as primary and COL5A2 as comparator. It reused only the mapped genomic intervals from issue #75. No new motif scan or wider gene panel was performed.

GENCODE v26 models were classified by whether the fixed intervals fell in explicit annotated 3′ UTR features. FLAIR models were classified only by exonic overlap, because its GTF has no explicit UTR features for these genes. A FLAIR exon overlap is not treated as proof of UTR membership or cleavage-site use.

**Protocol deviation:** The frozen plan required verified unperturbed or matched-control samples before reading counts. Tissue metadata did not verify this condition. Exploratory counts were inspected after tissue identity was established, then excluded from the prespecified primary analysis. The script now records only exploratory descriptive support for those columns. No treatment or baseline inference is made.

For this exploratory summary, the deposited unnormalized counts were reduced to the maximum single transcript count across each donor's libraries and class members. Library counts were never summed. One to nine reads were classified as low support; ten or more in at least two lines was an operational threshold. These rules do not imply biological significance. No hypothesis tests were run.

## Results

The GENCODE v26 count file had seven COL5A1 transcript models with count rows. Two annotated models contain all five fixed seed intervals in explicit 3′ UTR features. At least one model in this class had assigned reads in all six tissue-classified lines, and at least ten reads in two. Five other GENCODE models had no mapped interval in an annotated 3′ UTR; their class had assigned reads in all six, but none reached ten. These are exploratory assignments from condition-unverified columns, not eligible baseline evidence.

The FLAIR count file had four gene-assigned COL5A1 transcript models. Three models overlapped only the first mapped site interval in exons; this class had assigned reads in all six lines and at least ten in two. One model overlapped none of the five intervals and had at least ten reads in five. None of these FLAIR models had explicit UTR features. Their annotated ends may represent partial or truncated reads, distinct ends, or model-calling limits; these counts do not distinguish these explanations.

For fixed COL5A2 context, GENCODE had two site-retaining models with exploratory assigned support at ten reads in all six lines. Its single no-mapped-site model had lower counts. FLAIR had two no-site exon-overlap models and no site-overlapping model. Because the columns' conditions are unverified, the FLAIR models lack UTR features, and the genes differ in transcript architecture, this comparator does not demonstrate selective COL5A1 regulation.

The primary transcript-reference question is **not answerable from this audit** because no sample condition was verified. The exploratory assignments cannot establish which transcript models are present in baseline fibroblast cultures. Separately, neither annotation resolves sample-matched complete 3′ ends. Low counts are not evidence of biological absence. Retain both site-retaining and no-site reference categories for future assays.

## Limitations and decision-changing evidence

- The six lines are cultured healthy GTEx references, not cEDS fibroblasts.
- Counts are assigned to annotations and are sensitive to coverage, transcript ambiguity, and 3′ bias.
- The FLAIR GTF was constructed from combined samples; it cannot assign a model’s support to a particular donor’s complete transcript end.
- Repeated libraries are nested within six donor-derived lines. Their preparation and perturbation conditions are not verified; no inferential test or differential comparison was appropriate.
- No result demonstrates miR-29 binding, a functional binding site, allele-selective regulation, or increased functional collagen V.

The first decision-changing missing evidence is a source-authored crosswalk mapping each count column to its preparation, perturbation condition, and biological or technical replicate. This would establish whether any columns qualify for the planned baseline question. Even then, sample-matched, position-resolved evidence is needed to distinguish complete polyadenylated ends from truncated molecules. More gene-expression counts alone would not resolve either gap.

No separate issue is warranted. The next actionable task is already queued as [#171](https://github.com/lurifaxel/eds/issues/171), a distinct T03/T05 comparison of fibroblast source and scaffold effects in human skin remodeling. Keep #36, #38, and #70 blocked under their existing prerequisites.

## Reproducibility and provenance

All inputs were downloaded on 2026-12-11 and verified by SHA-256. GTEx’s page listed sizes for its three processed files; the exact local byte counts and hashes are preserved in ignored `data/issue-170-gtex-transcript-ends/download-metadata.json`. The public GENCODE v26 annotation was retrieved from the release page’s linked file [S447].

| Input | Bytes | SHA-256 |
| --- | ---: | --- |
| GTEx FLAIR GTF | 14,022,086 | `c30ff2a1d8c80539eab0edabc25028e6faa1a5112303eb6d508fc72a95775d2a` |
| GTEx FLAIR raw counts | 7,261,599 | `dd345ac1597c5b8e462019a1a0bd355e65aa2e5a80a91c8618a40e4abf8f39a4` |
| GTEx GENCODE raw counts | 5,374,270 | `2a295abe3e1e6b2016ea18ffc4a1a8fb65f3ab42b645af9de3a567a60f25790b` |
| GENCODE v26 GTF | 37,607,127 | `e84157bb3ddfe6b1dd0b8816ec71b553074ed162ab0940ac48b80375f6cb18bd` |

Reproduce the aggregate output locally:

```sh
python3 -m unittest tests/test_gtex_transcript_ends.py -v
python3 scripts/analyze_gtex_transcript_ends.py \
  --data-dir data/issue-170-gtex-transcript-ends \
  --output data/issue-170-gtex-transcript-ends/analysis-aggregate.json
```

The script uses Python’s standard library. The output contains aggregate donor counts and input hashes. Sample IDs, per-sample counts, and downloaded files are excluded from Git.

GTEx acknowledgement: Data for this audit were obtained from the GTEx Portal on 12/11/2026 [S445](https://gtexportal.org/home/license).

## Review status

This report and code are provisional until independent critical review checks the sample selection, transcript mapping, counts, and limits. Review identified the unverified sample-condition issue, a missing count-column order check, and labels that could imply sample eligibility. The script now checks exact header order and describes these columns as sample-classified only. The report excludes their counts from primary evidence. Review confirmed the conservative aggregation and transcript classification; a final recheck of the revised labels is pending. Qualified human review remains appropriate before any experimental assay or clinical claim.
