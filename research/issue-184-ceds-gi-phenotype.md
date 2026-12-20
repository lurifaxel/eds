# Issue #184: cEDS gastrointestinal symptoms, pain axis and bowel axis

Updated 2026-12-20. **Provisional, independent review pending.** Exploratory desk review of public sources; no treatment recommendation and no clinical advice. P1, T03, under D109 and D111. Public evidence only; no outreach. Replaces the 2026-12-19 access-failure version.

## Result in one line

**The Ritelli 2020 supplement is a per-patient workbook that carries all 11 GI features, so co-occurrence and denominators can be answered for 75 people from one centre; it carries no per-patient mechanism, so the haploinsufficiency vs dominant-negative question cannot be answered. No cEDS objective GI measurement exists in it.** The supplement route is now closed with a documented partial result; the fallback comparison below still applies.

## Task record

- **Decision affected.** Whether the supplement decides co-occurrence, per-feature denominators and a mechanism split (D111), or the fallback applies.
- **Outcome.** Co-occurrence: answered descriptively. Denominators: answered and reconciled. Mechanism: not answerable (negative). Objective physiology: absent.
- **Source (S496), accessed 2026-12-20.** `MOESM1_ESM.xls` (465,920 bytes, SHA-256 `b0583350b9ae73e06f641bf7e1ae857cfec4457f25672302654acaaa42defb3d`), "Clinical and molecular features of all cEDS patients"; `MOESM2_ESM.docx` (73,133 bytes, SHA-256 `80cfee3e7cbdc51ea9a6ead8e56cf7d1cf2ad2349b6bfea2d32726f80c8ab967`), "Multisystemic features by sex and age"; both from `static-content.springer.com/esm/art%3A10.1186%2Fs13023_2020_1470...`, article https://pmc.ncbi.nlm.nih.gov/articles/PMC7393722/ . Licence: the article page re-read 2026-12-20 states CC BY 4.0; the supplements' own licence line was not separately seen.
- **Data handling.** Files are under `data/issue-184-ceds-gi-phenotype/` (gitignored, `.gitignore:3`). The script holds per-patient values only in memory and writes only aggregates. Counts of 1-4 are withheld as "<5", with complementary suppression where a withheld value could be recovered from a published total. Open access is public, not unrestricted: nothing per-patient is in Git, this report or any comment.

## What the files contain (inspected before interpreting)

**Additional file 1** (legacy .xls, 10 sheets; rows x columns): `2017 Criteria` 84x28; `2017 Criteria-multiple visits ` 35x29; `Mucocutaneous` 79x41; `Osteoarticular` 80x21; `Orthopedic and Muscular` 80x37; `Gastrointestinal` 80x21; `Cardiovascular` 80x17; `Uro-gineco and Atopic` 80x20; `Neuropsychiatric-Pain terapy` 80x29; `Ocular-facial features` 81x26. Every sheet except the last has 9 identifier columns, verbatim: `Pt n°`, `Family n°`, `Patient(s) LOVD IDs`, `Reference`, `Gene`, `Pathogenic variant`, `Sex`, `Age at last evaluation`, `Relationship to proband`. `Gastrointestinal` then has 11 coded columns (+ / - / NA) plus a free-text `OTHER`, verbatim: dysphagia; gastroesophageal reflux; hiatal hernia; defecatory dysfunction; various food intolerances; dolichocolon; delayed  gastric and/or small bowel and colonic transit; inflammatory bowel disease; confirmed celiac disease; unexplained abdominal pain; visceroptosis. There are 75 patient rows, 44 families, genes COL5A1 63, COL5A2 6, COL1A1 6; sex 30 M / 45 F. Rows are aligned across sheets on `Pt n°` and `Family n°` (checked in code). **There is no mechanism, haploinsufficiency or dominant-negative column**; the variant column is HGVS notation. There are no GI test results, pain scores, pain days, localisation or trigger columns. Only presence of each sign is coded. Related items on other sheets: hernia, joint-hypermobility pain, back pain, headache/migraine, allodynia, analgesic classes.

**Additional file 2** (.docx): one table, "Additional Table 2. Multisystemic features in the cEDS patients' cohort by sex and age", 140 rows; columns Total, Males, Females, p-valueA, Patients <18, Patients >=18, p-valueB, each N/T and %. It is the published aggregate table; no patient-level data.

## Questions, answered only as far as the data support

### a. Within-individual co-occurrence (aggregate counts; individuals are not independent, so no p-value)

Of 75 patients, 44 had at least one of six core features and 31 none; 19 had three or more. 15 families have two or more members (largest 8), so clustering is real. Diagonal = patients with the feature; off-diagonal = patients with both. Counts of 1-4 are withheld.

| | pain | dysphagia | reflux | defecatory | delayed transit | food intol. |
| --- | --- | --- | --- | --- | --- | --- |
| **pain** | 12 | <5 | 10 | 8 | 8 | 5 |
| **dysphagia** | | 7 | 5 | <5 | 5 | <5 |
| **reflux** | | | 30 | 16 | 13 | 7 |
| **defecatory dysfunction** | | | | 25 | 17 | 7 |
| **delayed transit** | | | | | 20 | 6 |
| **food intolerance** | | | | | | 12 |

Features cluster beyond what independence would give (e.g. defecatory dysfunction with delayed transit 17 vs about 6.7 expected; pain with delayed transit 8 vs about 3.2) but "expected" is only descriptive here. A one-person-per-family sensitivity (44 people) keeps defecatory dysfunction with delayed transit (11), reflux with defecatory dysfunction (11) and reflux with delayed transit (10) as the commonest pairs. This is co-occurrence of clinician-coded presence, not temporal or causal linkage.

### b. Denominators and the 26.3% figure

All 11 numerators in the workbook equal the published Additional Table 2. Denominators: 75 for reflux, dysphagia, defecatory dysfunction, delayed transit, food intolerance, abdominal pain, IBD and visceroptosis; 73 for hiatal hernia; 74 for dolichocolon and celiac disease (NA cells). Whole-cohort figures: reflux 30/75 (40.0%), defecatory dysfunction 25/75 (33.3%), delayed transit 20/75 (26.67%), food intolerance 12/75 (16.0%), abdominal pain 12/75 (16.0%), dysphagia 7/75 (9.3%).

- **26.3% is resolved.** It is not an unstated denominator: the file and the authors' own table give 20/75 = 26.66-26.67%. The 26.3% in the article text is a discrepancy with the authors' table. The earlier suggestion of 5/19, 10/38 or 15/57 is superseded.
- **52.3% and 22.6% are not whole-cohort reflux rates.** They are adults (23/44) and under-18s (7/31). #185's treatment of them as figures that "fit integers over 75" misread the source; the whole-cohort rate is 40.0%.
- **Table errors in Additional Table 2** (aggregate, public): delayed-transit females are printed 25/45 (55.55%) but the workbook and male+female sum give 15/45. Age strata are printed 31 under 18 and 44 aged 18+, while ages in the workbook give 32 and 43 (one person's classification differs; one age is stored as text; GI numerators otherwise match). Neither changes a whole-cohort figure.

### c. Mechanism split: not answerable

The file states gene, not mechanism. COL5A1/COL5A2/COL1A1 sub-groups (63/6/6) leave nearly every feature-by-gene cell below 5, so they are withheld. I also derived a class from notation (**my inference, not the authors' prediction**; null-type = nonsense/frameshift 41, structural = missense/in-frame 26, unresolved = canonical splice, rearrangement or unparsed 8). Most feature-by-class cells are below 5 and withheld, and the cells that reach 5 are clustered by family and uninterpretable at this size. I draw no mechanism conclusion. Authors' own predictions in the article text cover 11 novel variants only and are not tied to patients in the file. No claim of a split is made.

## A. Pain axis (separate; nothing inferred from B)

- **Direct observation:** unexplained abdominal pain in 12/75 (16%), all 12 also with at least one other core bowel feature (reflux 10, defecatory dysfunction 8, delayed transit 8 of the 12); the age split is not given because one stratum is below 5. Pain presence only: no localisation, trigger, intensity, days or interference.
- **Pain without bowel symptoms:** 0 of 12 here. This is not evidence that it cannot occur: with 12 people a zero is weak, and "unexplained" has no stated work-up. 32 patients had a bowel feature without abdominal pain.
- **Other pain items, descriptive:** of the 12, 6 had articular pain, 9 back pain, 8 headache/migraine, 6 allodynia; hernia with abdominal pain is below the disclosure threshold (<5). Compatible with widespread pain in some, but cannot separate abdominal-wall, visceral or central pain.
- **Definitional contrast** (Nelson 2015, S483: any pain 56.1% in 687 clinically labelled EDS vs 16% unexplained pain here) stays a definitional difference, not prevalence.
- **Conclusion:** wall, visceral and central pain cannot be distinguished from any cEDS source. No pain outcome is prioritised. Replication fails (no independent molecular cEDS cohort; 2013 and 2020 Brescia cohorts probably overlap).

## B. Bowel axis (separate; nothing inferred from A)

| Symptom | cEDS observation (whole cohort, S496) | Objective measure in cEDS | Comparator | Uncertainty |
| --- | --- | --- | --- | --- |
| Reflux | 30/75 (40.0%); adults 23/44, <18 7/32 by workbook age | None | S482: 6/40 | Clinician-coded; relatives not adjusted |
| Defecatory dysfunction | 25/75 (33.3%) | None | Nelson: rectal evacuation disorder 18/30 with anorectal manometry (selected, clinical labels) | Not a prevalence comparator |
| Delayed transit | 20/75 (26.67%); 17 of these also have defecatory dysfunction | None | Nelson: abnormal colonic transit 13/46, gastric emptying 17/76 (selected) | Coded sign, no test named |
| Food intolerance | 12/75 (16.0%) | None | n/a | |
| Dysphagia | 7/75 (9.3%) | None | Zeitoun (S484) 62.6%, mostly hEDS | Not cEDS |

Delayed transit and defecatory dysfunction overlap strongly (17 patients in common), but neither is tied to a named test, so this is a coded-sign association, not a functional correlate. No cEDS source here documents rectal compliance, sensation, pelvic-floor coordination or transit testing, so no measurable deficit can be selected and distensibility vs sensory explanations cannot be tested.

## Decision, per the issue's rules

- **The supplement route is exhausted:** it supplies co-occurrence and denominators but no mechanism and no objective measure. Per the stop rule, no further cEDS GI symptom review without new primary data.
- **Smallest missing comparison (unchanged):** in molecularly confirmed COL5A1 cEDS, stratified haploinsufficiency vs dominant-negative, intake, an ARFID/fear-of-eating screen and a GI pain item (localisation; meal, defecation and movement triggers) measured together, ideally with transit and anorectal testing. Not a pain-only outcome. Candidate target, not a result: defecatory dysfunction with delayed transit, because it is the commonest pair here.
- **Would change the decision:** an independent molecular cEDS GI cohort, or a prospective cohort pairing symptoms with objective physiology.

## Limitations and unverified items

- One tertiary centre, 2010-2019, clinician-assessed presence only. 31 relatives from 15 multi-member families: individuals are not independent, no inference statistics given.
- Re-identification limits: all cells of 1-4 withheld, including COL5A2/COL1A1-stratified features, dysphagia pairs and hernia with pain; I did not report per-patient variants, family sizes beyond the maximum, or any variant-feature pairings.
- The class derived from notation is my inference. The reason for the age-cut-off difference, and the meaning of "unexplained", are not stated.
- Licence of the supplement files themselves is from the article page, not a file-level line. 25 vs 26 of 28 probands (S482) and Brescia 2013/2020 overlap are still unchecked. Not a systematic search; no independent reviewer yet.

## Reproducibility

`python3 -I scripts/analyze_issue184_ritelli_supplement.py --out research/issue-184-ceds-gi-phenotype-aggregates.json` (Python 3.13.18, xlrd 2.0.2, standard library otherwise; reads the files under `data/issue-184-ceds-gi-phenotype/`, verifies their SHA-256). Tests: `python3 -m unittest tests.test_issue184_supplement tests.test_registries` (24 tests, synthetic data plus an optional local-file check that asserts only aggregates). Registry rows: S496, E264-E269. The aggregate output contains no patient-level values.
