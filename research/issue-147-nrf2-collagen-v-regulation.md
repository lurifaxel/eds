# Issue #147: NRF2 depletion and collagen V regulation

**Decision:** Close as a bounded descriptive analysis. The data do not show selective COL5A1 or COL5A2 regulation. This is not evidence that NRF2 cannot regulate collagen V.

## Question and scope

The frozen question asked whether two NRF2 siRNAs alter COL5A1 and COL5A2 RNA in primary human papillary skin fibroblasts. It also asked whether effects appear selective against a fixed matrix and target-engagement panel.

This dataset is not a cEDS model. It tests NRF2 depletion, not activation, causal mediation, collagen V restoration, or therapeutic benefit.

## Sources and provenance

GSE185129 contains processed sample tables for a study of papillary fibroblasts from three healthy female donors aged 22–31 years. The paper describes three biological donor replicates per RNA-seq condition: untreated, siRNA control, siNrf2_1, and siNrf2_2 [S376, S377].

The local GEO archive was downloaded from the official GEO FTP site on 2026-12-07. It contains 14 processed sample files and is 9,134,080 bytes. SHA-256: `73598ef24b46f7ee151dd6f95ea26552227dbb04ec06dd1e03aa705519ba76d6`.

The local family SOFT metadata file is 3,134 bytes. SHA-256: `f4f3b3f9e559becbbb386273f715050f3f8fece7bddb7c5e919bd822bdfe5b55`. Both source files and the per-library JSON summary remain under ignored `data/issue-147-nrf2/`.

GEO marks files as raw gene counts, but every one of 226,366 deposited values is fractional and 280 are negative. The minimum is −4.437 and the maximum is 19.879. They cannot be raw integer counts.

The values are consistent with log2-like normalized abundance. This remains an inference because GEO does not document the transformation. Exponentiated paired NFE2L2 differences approximate published fold changes, but do not exactly reproduce them. No raw-count model was fitted.

NCBI GEO encourages access but notes that submitters may claim rights to deposited data [S378]. The article record lists CC BY-NC-ND 4.0 [S381]. That article license does not establish a license for GEO data. We cite and summarize the data, but do not redistribute source tables.

## Sample and control map

The SOFT metadata explicitly map donor IDs and treatments. The primary contrast is each siRNA against the same donor’s siScramble control. Untreated samples are a separate control and are excluded from primary contrasts.

| Donor | Untreated | Matched siScramble | siNrf2_1 | siNrf2_2 | Additional library |
|---|---|---|---|---|---|
| 1 | GSM5606844 | GSM5606845 | GSM5606846 | GSM5606847 | GSM5606848, siNrf2_3 |
| 2 | GSM5606849 | GSM5606850 | GSM5606851 | GSM5606852 | GSM5606853, siNrf2_3 |
| 3 | GSM5606854 | GSM5606855 | GSM5606856 | GSM5606857 | None |

The two extra siNrf2_3 libraries are excluded from the frozen contrasts. The article’s RNA-seq methods specify siNrf2_1 and siNrf2_2. The siRNAs are separate perturbations, not extra biological replicates.

All 12 frozen targets map directly by symbol and Ensembl gene ID in all 14 files. Direct row presence is reported; expression detection or absolute abundance is not inferred from transformed values.

## Prespecified analysis

The target panel was frozen before target-level values were inspected: COL5A1, COL5A2, COL1A1, COL1A2, COL3A1, COL11A1, COL11A2, ZNF469, ELN, NQO1, SLC7A11, and NFE2L2.

For each donor and each siRNA, the script subtracts the matched siScramble value on the deposited scale. It reports the mean and standard deviation of three donor differences, plus direction concordance. These are descriptive summaries, not inferential statistics.

The table and ignored JSON include conditional geometric fold change `2^mean difference`. This is interpretable only if the deposited values are log2 normalized abundance. It is not a reproduced DESeq2 estimate.

The article describes a DESeq2 analysis, filtering and library/technical corrections. It reports fold change as the siNrf2-to-siCtrl ratio, with reciprocal ratios below one displayed as negative values. The full design matrix, normalized count scale, per-gene coefficients, standard errors, and complete target-level results are not deposited in the inspected GEO tables [S377].

## Results

Each cell below gives mean paired difference on the deposited scale, between-donor standard deviation, number of donors with a positive difference, and conditional geometric fold change if the scale is log2.

| Gene | siNrf2_1 vs matched control | siNrf2_2 vs matched control |
|---|---|---|
| COL5A1 | +0.208 (SD 0.215), 3/3; 1.155 | −0.009 (SD 0.106), 2/3; 0.994 |
| COL5A2 | +0.080 (SD 0.079), 2/3; 1.057 | +0.071 (SD 0.337), 1/3; 1.050 |
| COL1A1 | −0.473 (SD 0.202), 0/3; 0.721 | −0.579 (SD 0.071), 0/3; 0.669 |
| COL1A2 | −0.518 (SD 0.069), 0/3; 0.698 | −0.550 (SD 0.129), 0/3; 0.683 |
| COL3A1 | −0.245 (SD 0.095), 0/3; 0.844 | −0.238 (SD 0.100), 0/3; 0.848 |
| COL11A1 | +0.010 (SD 0.145), 1/3; 1.007 | −0.180 (SD 0.162), 0/3; 0.883 |
| COL11A2 | +0.110 (SD 0.184), 2/3; 1.080 | −0.042 (SD 0.217), 1/3; 0.971 |
| ZNF469 | −2.017 (SD 0.124), 0/3; 0.247 | −1.159 (SD 0.169), 0/3; 0.448 |
| ELN | +0.573 (SD 0.142), 3/3; 1.487 | +0.755 (SD 0.167), 3/3; 1.687 |
| NQO1 | −4.102 (SD 0.838), 0/3; 0.058 | −3.624 (SD 0.604), 0/3; 0.081 |
| SLC7A11 | −1.192 (SD 0.236), 0/3; 0.438 | −1.453 (SD 0.285), 0/3; 0.365 |
| NFE2L2 | −3.354 (SD 0.532), 0/3; 0.098 | −3.070 (SD 0.139), 0/3; 0.119 |

The NFE2L2 conditional signed reciprocal ratios are −10.225 for siNrf2_1 and −8.400 for siNrf2_2. The paper reports −10.791 and −8.550. This close agreement supports a log2-like interpretation, but does not identify the exact transform or replicate the paper’s fitted model.

COL5A1 changes are small and differ across siRNAs. COL5A2 changes are small, donor-discordant, and similar across the two siRNAs. COL1A1, COL1A2, and COL3A1 decrease in all donors in both contrasts. ELN increases in all donors. The pattern does not support selective collagen V regulation.

Issue #144 separately found that ZNF469 knockdown effects on COL5A1 and COL5A2 were smaller than the median fibrillar-collagen comparator response. Its datasets also had unresolved biological replicate units or experimental confounding. That result does not establish a causal NRF2–ZNF469 pathway. Together, the two bounded analyses provide no selective collagen V RNA signal [the #144 report](issue-144-znf469-selectivity-results/report.md).

In Supplementary Table S2, neither collagen V gene appears among the 37 shared matrisome genes selected using fold-change and significance thresholds. This does not reveal the underlying individual gene estimates or prove the genes had no effect [S377].

No standard errors, P values, confidence intervals, or adjusted P values were calculated from the deposited transformed values. The three donors provide limited precision. Cross-gene direction comparisons do not constitute a formal interaction test.

## Protein, fibril, and opposing context evidence

The paper’s stable lentiviral shNrf2 experiments are separate from transient siRNA RNA-seq. In the stable-shRNA assays, COL1A1 and COL1A2 decreased, while COL5A1 transcript did not significantly change. Collagen V immunofluorescence did not differ significantly intracellularly or with intra-plus-extracellular staining. A western blot showed a nonsignificant collagen V increase [S377].

The same stable-shRNA experiment showed reduced SHG signal and thinner, disorganized collagen fibrils. TEM mean diameters were 17.50 ± 0.23 nm for shNrf2 and 23.46 ± 0.61 nm for controls. AFM found no significant stiffness difference. These fibril effects cannot be assigned to collagen V specifically. The paper did not establish whether fibril measurements represent independent donor units.

GSE180484 and its linked paper examine constitutive genetic Nrf2 activation in mouse fibroblasts and skin. The GEO experiment measures miRNAs, not a directly comparable mRNA transcriptome. The mouse study reports reduced collagen and elastin in its activation context [S379, S380]. Species, duration, genetic intervention, and assay differ, so this is not the opposite arm of the human knockdown experiment.

## Conclusion and missing evidence

The publicly available processed tables support direct mapping and descriptive donor-paired summaries. They do not support statistical claims of selective collagen V RNA regulation. Stable-shRNA results support altered collagen fibril organization after NRF2 depletion but do not show functional collagen V restoration or collagen-V-specific causation.

One missing item most likely to change the transcript-level conclusion is the complete original per-gene DESeq2 output for the fixed panel. It should include effect estimates, uncertainty, adjusted P values, and the donor-aware design. Such output could establish whether small collagen V RNA effects were statistically distinguishable. It could not establish protein assembly, deposition, fibril contribution, or disease benefit.

**Priority:** No change. This result does not resolve the qualified donor-cell and functional-assay blockers in #36 and #38. No candidate is advanced. No new issue is opened because no accessible complete model output or experimental lead is available.

## Reproducibility and review

Run the local analysis with:

```bash
python scripts/analyze_issue_147_gse185129.py --data-dir data/issue-147-nrf2 --output data/issue-147-nrf2/issue-147-summary.json
python -m unittest tests.test_analyze_issue_147_gse185129 -v
```

The script validates the 14-library sample map, gene identifiers, values, controls, and contrasts. It writes the summary only under ignored `data/issue-147-nrf2/`. The source files and summary are not committed or uploaded.

Independent review reproduced all 24 paired contrasts and direction counts. The reviewer agreed that no selective-enrichment conclusion is justified as a bounded descriptive finding. The reviewer also confirmed that the log2 interpretation remains provisional and the paper’s model was not reproduced.

Validation: the focused unit test, Python compilation, new registry-row checks, and `git diff --check` passed. The repository registry test also ran, but failed on issues already present in `origin/main`: three malformed evidence rows, eight duplicate source URLs, and one case-sensitive wording assertion. No raw reads, cloud resources, laboratory work, external outreach, or patient data were used.

## References

- [GSE185129](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE185129) and its official [GEO FTP archive](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE185nnn/GSE185129/suppl/GSE185129_RAW.tar).
- Salamito et al. (2023), [NRF2 shortage in human skin fibroblasts](https://doi.org/10.1016/j.jid.2022.07.034).
- NCBI [GEO data-use disclaimer](https://www.ncbi.nlm.nih.gov/geo/info/disclaimer.html).
- [GSE180484](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE180484) and Hiebert et al. (2022), [NRF2 activation and skin aging](https://doi.org/10.1016/j.matbio.2022.09.002).
