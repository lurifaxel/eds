# Issue #166: Muscle stem-cell findings and cEDS transferability

**Assessment date:** 2026-12-11  
**Question:** Does collagen V–CALCR muscle stem-cell biology justify retaining a therapeutic compensation hypothesis for classical EDS?

## Decision

Retain the mouse study as a tissue-specific mechanistic precedent. Park CALCR-directed treatment as a cEDS hypothesis. The available human atlas confirms transcript detection in some independently labeled muscle stem-cell/progenitor cells, but it does not establish a conserved quiescence mechanism or cEDS relevance. No treatment candidate advances.

The single most decision-changing missing evidence is a genotype-resolved human cEDS muscle regeneration study measuring satellite-cell state and functional repair after a defined challenge, with suitable non-cEDS controls. A controlled human study is not required before a later model experiment, but would materially change the present transfer assessment.

## Mouse study and correction

Baghdadi et al. studied adult mouse muscle satellite cells. These cells expressed Col5a1, Col5a2, and Col5a3. Satellite-cell-specific conditional Col5a1 deletion impaired quiescence and self-renewal, particularly in injury-associated outcomes. Systemic elcatonin, a calcitonin derivative, improved reported satellite-cell quiescence and self-renewal measures in that model.

This is not a lifelong, heterozygous, whole-organism Col5a1 haploinsufficiency model of cEDS. It does not show restoration of functional collagen V, normal fibril assembly, improved muscle strength, or systemic cEDS benefit. Reported outcomes include satellite-cell counts and state markers, cell-cycle entry, and ex-vivo reserve-cell measures. These are biologically relevant but are not equivalent to muscle force or patient function.

The article reports that COLV acts as a local surrogate ligand through CALCR. Conditional Calcr depletion and cell-based signaling assays support receptor involvement in the mouse mechanism. Elcatonin substituted for depleted COLV in an ex-vivo reserve-cell assay and rescued reported quiescence/self-renewal defects after systemic administration. This does not establish that elcatonin benefits cEDS or that transcript detection predicts receptor function in human muscle.

A 2025 author correction replaced an incorrectly displayed condition in one Extended Data Fig. 5a(H) panel. The correction states that the compared groups did not differ from the same DMSO-COLV control, so the change did not alter the article's interpretation. This correction was checked and does not change this assessment.

## Human cEDS muscle evidence

Nygaard et al. report Danish and Dutch clinically diagnosed cEDS biopsy cohorts, alongside vEDS and control participants. Vastus lateralis measurements concern resting muscle morphology, mRNA, myosin/alpha-actin ratio, and protein synthesis after standardized feeding and tracer administration. They do not measure injury response, satellite-cell behavior, regeneration, or post-challenge strength.

Four of five Danish cEDS participants were tested for COL5A1/COL5A2 variants; three of those four had reported mutations. The accessible report does not genotype the Dutch cEDS cases. These cohort labels and ascertainment limits are preserved; participants are not retroactively reclassified. The paper reports no detected cEDS-control differences in its measured baseline outcomes. The small cohorts and unreported equivalence margins mean this is not evidence of equivalence or normal regenerative capacity.

## Independent human cell-state reference

GSE143704 is a De Micheli et al. human skeletal-muscle single-cell atlas. The source describes 10 adult donors, ages 41–81, and 22,058 transcriptomes after quality control. The original study used surgically discarded muscle from otherwise healthy participants. Donors contributed different anatomical sites and unequal cell numbers. Original labels were retained without reannotation from the target genes. The study distinguishes PAX7-positive/DLK1-positive MuSCs and progenitors from PAX7-low/MYF5-positive cells; these labels are not functional assays of quiescence.

The deposited raw gene-symbol count matrix directly measures CALCR, COL5A1, and COL5A2. We prespecified only these three targets before inspecting their counts. Metadata and raw matrix cell identifiers matched exactly across 22,058 columns. Nine donors contributed cells to each of the two source-defined states; per-donor cell counts were highly imbalanced, with medians of 10 and 13 cells.

We aggregated raw target counts by donor and source-defined state, divided by summed source `nCount_RNA`, and summarized donor-level CPM and detection fractions. We report no inferential tests because the small, imbalanced donor-by-state counts and atlas sampling do not support a reliable cEDS or treatment inference. The donor, rather than cell, is the descriptive unit.

| Source-defined state | Gene | Donors with detected transcript | Median donor detection fraction | Median donor CPM |
|---|---:|---:|---:|---:|
| PAX7+ DLK1+ MuSCs and progenitors | CALCR | 5/9 | 0.100 | 28.5 |
|  | COL5A1 | 8/9 | 0.467 | 227.8 |
|  | COL5A2 | 8/9 | 0.286 | 128.7 |
| PAX7low MYF5+ MuSCs and progenitors | CALCR | 5/9 | 0.068 | 21.4 |
|  | COL5A1 | 8/9 | 0.241 | 82.7 |
|  | COL5A2 | 8/9 | 0.333 | 70.7 |

These descriptive values show that transcripts can be detected in both source-defined cell groups. CALCR detection is sparse and donor-dependent. The findings do not establish CALCR protein, receptor activity, ligand dependence, collagen V protein assembly, selective enrichment, or a cell-state transition. The RNA-level observations do not replicate the human aging atlas's CALCR-defined quiescent state: that atlas used CALCR in its state definition, making CALCR a circular validation marker. It reported COL5A2 in that state, but it is an aging reference, not a cEDS study.

## Interpretation, alternatives, and falsification

The strongest supported interpretation is that the mouse result identifies one plausible satellite-cell-specific role for collagen V, while human reference data show low-resolution transcript compatibility. An alternative is that the human atlas differences reflect donor, muscle-site, cell-composition, dissociation, or dropout effects. Another is that the conditional deletion phenotype depends on cell-autonomous loss and injury context, not the systemic dosage reduction of cEDS.

Transfer would be weakened if genotype-defined cEDS satellite cells show no reproducible state or repair defect under a qualified challenge, or if a proposed CALCR perturbation fails to improve a prespecified repair endpoint. A marker shift alone would not satisfy this criterion. Any later intervention assessment should measure muscle function and adverse effects separately from stem-cell markers and collagen transcript levels.

## Reproducibility and data handling

The analysis is implemented in `scripts/analyze_issue166_gse143704.py`, with focused tests in `tests/test_issue166_gse143704.py`. The command below reproduces aggregate summaries from local GEO files:

```sh
python scripts/analyze_issue166_gse143704.py \
  data/issue-166-muscle-regeneration/GSE143704_metadata.txt.gz \
  data/issue-166-muscle-regeneration/GSE143704_rawdata.txt.gz \
  data/issue-166-muscle-regeneration/derived
```

The local manifest records accessions, file sizes, checksums, target panel, and analysis method. Public files and donor-level outputs remain under ignored `data/`; no sample-level data are committed or sent to GitHub. GEO's data-use disclaimer says submitters may claim rights despite NCBI imposing no restrictions. We therefore retain source links and checksums, not the raw files in Git.

Validation: `python -m unittest discover -s tests -p 'test_issue166_gse143704.py' -v` passed 2 tests. The full targeted analysis completed successfully. No large normalized GEO matrix was downloaded.

## Sources and review limits

- Baghdadi MB et al. 2018. [Nature, DOI 10.1038/s41586-018-0144-9](https://doi.org/10.1038/s41586-018-0144-9); [PubMed](https://pubmed.ncbi.nlm.nih.gov/29795344/).
- [2025 author correction, DOI 10.1038/s41586-025-09787-1](https://www.nature.com/articles/s41586-025-09787-1.pdf).
- Lai et al. 2024. [Nature, DOI 10.1038/s41586-024-07348-6](https://doi.org/10.1038/s41586-024-07348-6); [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11062927/).
- De Micheli et al. 2020. [Cell Reports, PMC7336639](https://pmc.ncbi.nlm.nih.gov/articles/PMC7336639/); [GEO GSE143704](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE143704).
- Nygaard et al. 2017. [J Appl Physiol, DOI 10.1152/japplphysiol.01044.2016](https://doi.org/10.1152/japplphysiol.01044.2016); [PubMed](https://pubmed.ncbi.nlm.nih.gov/28596275/).
- [NCBI GEO data-use disclaimer](https://www.ncbi.nlm.nih.gov/geo/info/disclaimer.html).

This is an AI research assessment, not qualified muscle-specialist review or clinical advice. It supports retaining a mechanism as a research precedent only. No human or animal experiment was performed.

**Independent critical review:** A separate AI reviewer found no material scientific, computational, or interpretive errors. The reviewer verified the primary claims and confirmed that the script's donor-level denominator and normalization match the stated method. The reviewer did not independently recalculate local output values. Qualified muscle-specialist review remains pending.
