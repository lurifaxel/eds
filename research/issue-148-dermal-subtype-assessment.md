# Issue #148: Dermal compartment and fibroblast subtype effects on collagen V baseline

**State:** Analysis complete and independently reviewed; conclusions remain descriptive.

## Question and conclusion

Do public expression datasets establish meaningful baseline COL5A1/COL5A2 differences across papillary and reticular dermis or fibroblast preparations?

The available data do not establish a reliable or selective collagen V shift. GSE109822 provides three donor-matched spatial pairs, but its deposited metric lacks documented normalization. GSE104318 directly measures both genes, but contradictory donor metadata prevent valid donor-level contrasts. Neither dataset includes cEDS samples or functional collagen V endpoints.

The results justify controlling biopsy depth and preparation in future comparisons. They do not justify adjusting current treatment hypotheses or changing blocked issue #36.

## Dataset verification

### GSE109822: spatial dermis and single-cell profiling

The GEO series and primary article describe spatial RNA profiling from three individuals and single-cell profiling from one individual. The spatial samples are six paired papillary and reticular libraries. GEO records map GSM2970492/93, 0494/95, and 0496/97 to papillary/reticular samples from donors 1, 2, and 3. The paper describes these as female breast skin donors. It microdissected the upper 100 μm as papillary dermis and 200–500 μm as reticular dermis. These are whole dermal compartments, not purified fibroblasts. [GSE109822](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE109822), [Philippeos et al. 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5869055/).

The series also contains 184 single-cell libraries from one 64-year-old female abdominal-skin donor. The processed `CD90` and `CD3145` matrices contain 92 cells each. COL5A1 and COL5A2 are direct gene rows in both matrices. I catalogued these matrices but did not use cells as replicates or calculate subtype effects. Their single-donor design cannot provide independent biological replication.

GEO describes the spatial processed values as maximal exonic read density per gene. The processed table has direct gene symbols. The deposit does not explain sample-level normalization or report a conventional RNA abundance scale. Therefore, the paired ratios below are ratios of deposited values, not verified fold changes. I did not apply the provisional 20% threshold.

### GSE104318: Affymetrix human dermal subpopulations

GEO and BioProject PRJNA412334 describe three patients, each with papillary single-cell, papillary cluster, and reticular samples, nominally duplicated. The public matrix contains 17 GSM columns, although the design expects 18. The missing label is `Patient 3_single cells_rep1`. GSM2795172 exists and is `Patient 3_clusters_rep1`; the issue’s accession-level description was inaccurate. [GSE104318](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE104318), [PRJNA412334](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA412334).

The donor mapping remains unresolved. Series design says three patients. Each sample’s growth-protocol field instead refers to six different donors and laser-microdissection experiments. GEO has no linked primary publication. Its sample source and titles do not reconcile this conflict or verify whether replicate labels are technical arrays or separate biological samples. The deposit does not establish that reconciliation is impossible, so the data are paused rather than declared unusable.

The GPL24052 custom CDF maps directly to Entrez Gene IDs. COL5A1 (1289) and COL5A2 (1290) each have one feature in the processed matrix. GEO reports background correction, quantile normalization, and RMA summarization. I did not inspect or analyze the target expression values because the donor and replicate units fail the frozen stop condition. The missing sample and contradictory metadata are recorded in [the sample map](outputs/issue-148/GSE104318-sample-map.tsv) and [stop record](outputs/issue-148/GSE104318-stop.txt).

## GSE109822 descriptive results

The frozen panel contains COL5A1/2 and COL1A1/2, COL3A1, COL11A1/2. All targets are directly measured in the spatial table. Donor-level values and ratios are stored locally under ignored `data/issue-148-dermal-subtype/derived/`. Aggregate summaries and input hashes are in [tracked outputs](outputs/issue-148/).

| Gene | Median ratio of positive deposited values | Papillary-higher pairs |
|---|---:|---:|
| COL5A1 | 1.464 | 2/3 |
| COL5A2 | 1.508 | 2/3 |
| COL1A1 | 2.716 | 2/2 estimable |
| COL1A2 | 1.353 | 2/3 |
| COL3A1 | 1.114 | 2/3 |
| COL11A1 | 1.001 | 2/3 |
| COL11A2 | not estimable | 0/0 estimable |

COL5A1 and COL5A2 point in the papillary-higher direction in two donors, but the remaining donor points lower. Several fibrillar-collagen comparators show mixed directions. COL1A1 has one pair with a zero reticular value. COL11A2 has at least one zero in every pair. Zero values are not proof of absent transcription; their ratios are not estimable.

These observations do not support selective collagen V enrichment. The metric’s normalization is undocumented, the donor count is three, and compartment samples include multiple cell types. The results are descriptive only. They neither establish fibroblast-intrinsic expression differences nor predict collagen V protein, fibrillogenesis, matrix function, or cEDS severity.

## Evidence and uncertainty

- **Measured observations:** GEO directly deposits spatial gene-level values and array features. Published methods identify compartment depth and one-donor single-cell design.
- **Computational summaries:** I calculated within-donor ratios of the deposited spatial values. These ratios are not verified normalized fold changes.
- **Unresolved:** GSE104318 sample donor identities, replicate units, and the missing Patient 3 papillary single-cell replicate remain unresolved.
- **Contradictory evidence:** GSE109822 donor directions vary. Multiple collagen comparators also vary; collagen V is not uniquely affected.
- **Not studied:** Neither dataset tests COL5A1 haploinsufficiency, dominant-negative cEDS, collagen V protein assembly, matrix deposition, or tissue function.

The evidence supports careful control of tissue depth and cell preparation in future cEDS sampling. The single missing item most likely to change this assessment is an authoritative GSE104318 sample-to-donor crosswalk that reconciles the three-patient and six-donor records and replicate units. No outreach was performed.

## Data provenance and rights

Processed inputs were downloaded from official NCBI GEO FTP paths on 2026-12-07. The article for GSE109822 states CC BY 4.0, but that article license does not itself license GEO-submitted files. GSE104318 has no linked article or dataset-specific license statement. GEO’s general notice cautions that submitters may claim rights. Raw inputs remain local and ignored. Only code, provenance hashes, sample maps, and limited derived summaries are tracked.

## Reproduction

From the repository root, with the six ignored processed inputs and GPL24052 SOFT file present:

```bash
python3 scripts/analyze_issue_148_dermal_subtype.py
python3 -m unittest tests.test_issue148_dermal_subtype -v
```

The script uses Python’s standard library. It validates expected sample maps, direct target mappings, zero-value handling, and fixed-panel outputs. Donor-level values are written only under ignored `data/issue-148-dermal-subtype/derived/`. It does not retrieve data, fit inferential models, or estimate disease or treatment effects.

All five focused tests pass. At the time, the registry suite failed on malformed evidence rows 34, 156, and 158, one case-sensitive assertion, and nine duplicate source URLs already present on `origin/main`. The new registry rows independently parsed to their expected column counts, and their source URLs did not duplicate `origin/main` URLs. The later registry integrity follow-up is documented in [issue #182](issue-182-registry-integrity.md).

## Decision and next action

Complete issue #148 as a bounded descriptive baseline audit after independent review. Keep T01 and T03 priorities, candidate rankings, and issue #36 status unchanged. Reopen this dataset question only if GEO metadata or authorized source documentation resolves the GSE104318 donor and replicate conflict, or a separately validated normalized GSE109822 matrix becomes available.

**Independent critical review:** A separate AI reviewer reproduced the seven spatial aggregate summaries, verified the seven input hashes, sample mappings, metadata stop, and privacy correction, and found the revised assessment fit to integrate. No cEDS treatment or clinical inference is made.

## Privacy-boundary correction

An initial pushed analysis commit briefly included the donor-level spatial values, contrary to the frozen plan. After independent review identified this issue, the branch history was rewritten with a lease. The tracked donor-level file and donor-specific report ratios were removed. The script now writes donor-level output only beneath the ignored `data/issue-148-dermal-subtype/derived/` path. Five focused tests verify this boundary. Remote retention of unreachable Git objects, server caches, or previous clones cannot be verified here.
