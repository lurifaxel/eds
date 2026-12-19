# Issue #184: cEDS gastrointestinal symptoms, pain axis and bowel axis

Updated 2026-12-19. **Provisional, unreviewed by an independent reviewer.** Exploratory desk review of public sources; no treatment recommendation and no clinical advice. P1, T03, under D109 and D111. Public evidence only; no outreach.

## Result in one line

**Additional files 1 and 2 of Ritelli et al. 2020 could not be downloaded in this environment, so their contents are unknown and none of the three supplement questions was answered.** This is an access failure, not a documented negative about the files. No file contents are described below because none were seen.

## Task record

- **Decision affected.** Whether the supplement can decide within-individual co-occurrence, per-feature denominators and a haploinsufficiency vs dominant-negative GI split (D111), or whether the fallback applies.
- **Favorable, negative, inconclusive.** Favorable: Additional file 1 is patient-level, carries GI items and a mechanism column. Negative: it lacks them. Actual outcome: **inconclusive, files not read**.
- **Sources of the attempt (access date 2026-12-19).**
  - Licence: PMC7393722 page via WebFetch (stored copy, retrieved 2026-11-05 per the tool note) states CC BY 4.0, © The Author(s) 2020, and lists Additional file 1 (`13023_2020_1470_MOESM1_ESM.xls`, 455 KB, "Clinical and molecular features of all cEDS patients") and Additional file 2 (`13023_2020_1470_MOESM2_ESM.docx`, 71.4 KB, "Multisystemic features in the cEDS patients' cohort by sex and age"). The licence is verified from the article page only; the licence of the supplement files themselves was not seen separately.
  - Download attempts, all failed: `static-content.springer.com` (curl, proxy 403, both files); the same URL via WebFetch (refused, robots_disallowed); `ojrd.biomedcentral.com` article page (client error); the PMC `articles/instance/7393722/bin/...MOESM1_ESM.xls` path via WebFetch (rate limit, then client error on the retry). I did not probe other hosts.
- **Data handling.** `data/issue-184-ceds-gi-phenotype/` was created and confirmed ignored (`.gitignore:3:/data/`). It is empty: no file, no checksum. Nothing sample-level was obtained, committed or posted. The re-identification limits in the issue (75 people, one centre, 31 relatives) therefore remain untested; they would apply to any future read.

## Questions the supplement was to answer

| Question | Status | What is established without the file |
| --- | --- | --- |
| 1. Within-individual co-occurrence of pain, dysphagia, reflux, defecatory dysfunction, transit | Unanswered | Article text (S481, #185 extraction) reports none; whether the supplement does is unknown |
| 2. Per-feature denominators, incl. 26.3% delayed transit | Unanswered | Arithmetic only: no count over 75 gives 26.3%; the figures that round to it with a denominator of 75 or less are 5/19, 10/38 and 15/57. This shows a denominator near 19, 38 or 57 would fit; it does **not** show that is the denominator. The page text I read also does not state the denominator, and states 11 GI features assessed but lists 10 in the methods (secondary-tool reading, not verified against the article) |
| 3. GI features across haploinsufficiency vs dominant-negative | Unanswered | Authors' mechanism predictions exist for 10 novel COL5A1 variants (S481); GI results are not stratified in the accessible text |

## A. Pain axis (separate; nothing inferred from B)

- **Direct observation (S481):** unexplained abdominal pain 16% (12/75 fits exactly) in 75 molecularly confirmed cEDS patients, Brescia, human. No localisation, trigger, intensity, pain days, interference, or pain-without-bowel-symptoms breakdown in the text.
- **Definitional contrast:** Nelson 2015 (S483), any abdominal pain 56.1% in 687 clinically labelled EDS patients (denominator unstated in the abstract), is a different case definition and ascertainment; the 16% vs 56.1% difference cannot be read as prevalence. Not mapped to variant mechanism.
- **Cross-reference, not cEDS:** Topan 2026/2024 (S490, S494), hEDS/HSD: pain did not differ across dietary patterns (p=0.69); fear-of-eating ARFID screen predicted restriction.
- **Conclusion:** wall vs visceral vs central pain cannot be distinguished from any accessible cEDS source. No pain outcome is prioritised. Replication condition fails (2013 and 2020 Brescia cohorts probably overlap; not pooled).

## B. Bowel axis (separate; nothing inferred from A)

| Symptom | cEDS observation (S481) | Objective measure in cEDS | Comparator | Uncertainty |
| --- | --- | --- | --- | --- |
| Reflux | 52.3% adults (23/44), 22.6% <18 (7/31); mostly PPI-responsive | None described | S482: 6/40 | Clinician-assessed; relatives not adjusted |
| Defecatory dysfunction | 33.3% (25/75) | None described | Nelson: rectal evacuation disorder 18/30 of those with anorectal manometry (selected subset, clinical labels) | Not a prevalence comparator |
| Delayed transit | 26.3%, denominator unstated | None described | Nelson: abnormal colonic transit 13/46, abnormal gastric emptying 17/76 (selected subsets) | Denominator unresolved |
| Food intolerance | 16% | None | n/a | |
| Dysphagia | "less common", no figure | None | Zeitoun (S484) 62.6% in mostly hEDS | Not cEDS |

No cEDS source documents rectal compliance, sensation, pelvic-floor coordination or transit testing, so no measurable deficit can be selected. Distensibility vs sensory explanations cannot be tested. hEDS/HSD rectal sensation studies are not read across.

## Mechanism

Haploinsufficiency and dominant-negative are distinguished in variant counts (S481, S482), never in GI outcomes in text I could read. No re-prediction from notation was done.

## Decision, per the issue's rules

- The supplement route is **unresolved by access failure**, so the fallback applies provisionally. The issue's stop rule says no further cEDS GI review without new primary data; "authorized patient-level access beyond the published supplements" is excluded, but the published supplements are themselves still unread. **A human, or an environment that can reach `static-content.springer.com` or PMC bin paths, should open the two files; the review should not be treated as closed on the supplements until that happens.** This is a recommendation to the lead, not a closure.
- **Smallest missing comparison:** in molecularly confirmed COL5A1 cEDS, stratified haploinsufficiency vs dominant-negative, intake, an ARFID/fear-of-eating screen and a GI pain item (with localisation and meal/defecation/movement triggers) measured together within individuals, ideally with transit and anorectal testing. Not a pain-only outcome.
- **Would change the decision:** a readable Additional file 1 with GI items and a mechanism column; a prospective molecular cEDS cohort; an independent molecular cEDS GI cohort.

## Limitations and unverified items

Supplements unread. Licence from stored page copy. Per-feature counts "in Additional Table 2" per the page reading were not seen. 25 vs 26 of 28 probands (S482) still unchecked. Brescia 2013/2020 overlap unverified. Test status is below in the handoff. Not a systematic search.

## Handoff

Registry rows S496, E264, E265. `python3 -m unittest tests.test_registries` passed (6 tests). Other test modules were not run (NumPy absent). Next action: obtain the two supplements from an environment that can reach the publisher host, store under `data/issue-184-ceds-gi-phenotype/`, record checksum, and report aggregates only. No STATUS.md or decision change made.
