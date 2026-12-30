# Meal symptoms and daily intake in functional dyspepsia

[T03 #225](https://github.com/lurifaxel/eds/issues/225), 2026-12-30. Independent AI review completed.

## Decision

**Update the indirect symptom comparison only.** Early satiety improved more with low FODMAP education in the UK trial. The pain contrast weakened after multiplicity adjustment. Neither trial establishes less pain with adequate daily energy and protein. Neither estimates an EDS effect. No diet recommendation follows.

The independent Codex lead selected this P1 extension of [#209](issue-209-nutrition-and-intake.md) over the #226 measurement question. [Rules before extraction](https://github.com/lurifaxel/eds/issues/225#issuecomment-8230700842) require controlled pain benefit alongside measured adequate intake. Reduced eating, expectation, overlapping IBS or selective follow-up could explain apparent improvement. No pooled effect across different populations, measures and times.

## Trial contrasts

Both compared low FODMAP advice with active traditional advice. Positive differences favor low FODMAP. The last column gives our **unadjusted** percentage-point difference and two-sided 95% Newcombe interval using Wilson limits for independent proportions. These intervals address sampling uncertainty only.

| Study and response | Low FODMAP | Traditional | Difference (95% CI) |
| --- | ---: | ---: | ---: |
| [Shiha et al.](https://eprints.whiterose.ac.uk/id/eprint/242320/) UK postprandial distress, Leuven subscale decrease ≥0.5 at six weeks | 19/31 | 11/29 | 23.4 (−1.8 to 44.7) |
| Same cohort, ≥0.7 | 19/31 | 6/29 | 40.6 (15.7 to 59.1) |
| [Goyal et al.](https://europepmc.org/article/MED/34555865) broader Rome IV functional dyspepsia, ≥50% SF-NDI symptom reduction at four weeks | 36/54 | 29/51 | 9.8 (−8.5 to 27.4) |

### UK trial

- [NCT05810168](https://clinicaltrials.gov/study/NCT05810168) first posted before enrollment. The current record names the 0.5 threshold comparing baseline to the weeks 4–6 average. The [publication](https://europepmc.org/article/MED/42297316) presents both thresholds. The manuscript describes exploring 0.7 and groups both thresholds under the primary endpoint. It is absent from the registry primary definition. Exact averaging in the analysis and correction across the two thresholds were not verified.
- The accepted manuscript reports logistic marginal differences of 22.5 points (95% CI 0.6 to 44.4, p=0.04) and 36.4 (21.1 to 51.6, p<0.001), respectively. These differ from crude arithmetic. The discrepancy cannot be fully resolved from the report. The 0.5 result is sensitive to method. Post hoc adjustment for baseline somatic and gastrointestinal scores gives 19.8 (−8.9 to 48.6) and 36.2 (13.3 to 59.1). Secondary adequate relief at least half the time at weeks 4 and 6 was 71.0% versus 34.5% (p=0.005).
- Both groups received 30–45 minutes of dietetic consultation and materials. Traditional advice addressed meal size, regularity and dietary triggers. Registry masking was none. The manuscript describes concealing the alternative diet. Of 60 starters, four versus one were lost. Modified intention-to-treat counted subsequent dropouts as primary nonresponders and described last observation carried forward. Self-reported frequent or consistent adherence was 74% versus 79%. Achieved restriction was not objectively quantified.
- IBS was present in 38/60. Randomization was stratified by IBS. Both strata favored low FODMAP descriptively. Adjustment for IBS does not test effect modification. No formal interaction was located.
- Table 2 between-arm mean changes on the 0–4 scale, lower better, with Benjamini–Hochberg adjusted p values: early satiety −0.68 (0.02), fullness −0.67 (0.05, rounded boundary), epigastric pain −0.58 (0.06, nominal 0.04), nausea −0.31 (0.32). The combined epigastric pain syndrome subscale also remained uncertain (−0.44, adjusted p=0.10). Global relief does not establish a pain effect.
- A nutritional intake questionnaire was registered as secondary. We found no reported daily energy or protein adequacy, weight change or systematic harms comparison in the accepted manuscript. The registry has no posted results. Reintroduction and durability beyond six weeks remain unresolved.

### India trial

[CTRI/2019/06/019852 via WHO](https://trialsearch.who.int/Trial2.aspx?TrialID=CTRI/2019/06/019852) lists four-week symptom response without the abstract's numerical cutoff. The record targets 120 and describes participant and investigator masking. The abstract reports 105 randomized of 184 screened and single blinding. The discrepancy is unresolved. The planned comparator included smaller regular meals and trigger avoidance. Contact intensity and adherence could not be verified. Predominant competing GI symptoms including IBS were excluded in the record. Actual IBS overlap is unclear.

The primary comparison was inconclusive (p=0.32), despite improvement within both arms. The subgroup signal for postprandial distress or bloating (p=0.04) lacks a verified interaction or multiple-testing correction in the accessible sources. The randomized denominators do not establish complete follow-up. Systematic reintroduction was advised during weeks 4–12. Adherence, sustained effect, withdrawals, imputation, separate pain, early satiety, fullness, nausea, energy and protein adequacy and weight change remain unverified. Minor adverse events were reported as similar, without arm counts in the abstract. Full text was subscription-listed. No assumption of missing outcomes in the full paper.

## Direct evidence and provenance

The Europe PMC title/abstract search below returned zero matches. [NCT05148039](https://clinicaltrials.gov/study/NCT05148039) and [NCT06325345](https://clinicaltrials.gov/study/NCT06325345) showed no posted results in API v2. These checks can miss alternative terms or publications. Retain the [Swedish evidence boundary](issue-185-symtomlindring.md) until controlled EDS pain and intake outcomes are available.

Accessed 2026-12-30. Shiha et al., accepted version, White Rose 242320, CC BY 4.0 except as noted. Public download extracted with pdftotext -layout 25.03.0. Other sources used as public metadata and abstracts only, no redistribution rights assumed. Europe PMC REST search format=json, resultType=core with EXT_ID for each PMID, and this separate search with default result type:

```text
TITLE_ABS:("Ehlers-Danlos" OR "hypermobility spectrum") AND TITLE_ABS:(FODMAP OR dyspepsia) AND TITLE_ABS:(trial OR randomized OR randomised)
```

Reproduce the contrasts with Python 3.14.5 and SciPy 1.18.1:

```python
from math import hypot
from scipy.stats import binomtest
for a,n,b,m in [(19,31,11,29),(19,31,6,29),(36,54,29,51)]:
    p,q = a/n,b/m
    l,u = binomtest(a,n).proportion_ci(method="wilson")
    L,U = binomtest(b,m).proportion_ci(method="wilson")
    print([round(100*t,1) for t in (p-q,p-q-hypot(p-l,U-q),p-q+hypot(u-p,q-L))])
```

Local response SHA-256 values (UK accepted manuscript, public records and searches):

```text
d695d8524dfd3e55d35925bd6dcf35ccc46e9041564e0e11ef4047f0008d8c6f  rose.pdf
5f0e45f33ede9dbb6af488ffb8ef671cd3111ede7f6cc3b0811962faa0d1ce0c  34555865.json
acbd2d2b19f0e798a7851a25815352d488083528eb486e1aa5185f2f985f22fe  42297316.json
2c7be74c52f68d822d8ef7490cc9a748ca2b9bdda662de5cc57f5ac0e7cf521a  NCT05148039.json
df66c8302cd7ca5711ed822254d10532c18c6237057f54ee64c299ec9fc3a7e7  NCT05810168.json
d8073b2c3715218b8aafd38c0a719db42ba07f6e558cd0eddb323e50d778309b  NCT06325345.json
1ae1f3a69bbd9620e6eab73d670fb6d0d845b93b500d5c8c6100c3d942cdf082  eds.json
eac13f22dcd2d2d48ec00f8d5e730dddb9de129e2b6d290f12e133f6da6c2b46  ctriwho.html
```

## Review

An independent Codex reviewer verified the eight source checksums and reproduced all three intervals at 9a5ec44. No material objection. Clarified how the manuscript describes the additional threshold. Clinical review remains outstanding.
