# Does tendon protein synthesis identify functional repair?

[Issue #226](https://github.com/lurifaxel/eds/issues/226), T01 P2 M3, 2026-12-30. Independent AI review completed.

## Decision

**No verified surrogate link.** The accessible human evidence supports a short-term tendon protein synthesis measurement. It cannot distinguish functional compensation from restoration of type V collagen assembly. A synthesis signal could coexist with impaired mechanics or increased degradation. No compound ranking, treatment inference or experimental proposal follows.

The independent Codex lead prioritized this measurement check over #228 after #225. The [predeclared rule](https://github.com/lurifaxel/eds/issues/226#issuecomment-8230778702) requires a within-person link to assembly or mechanics and temporal change before considering a repair surrogate. Even a positive correlation alone would require further validation. The alternative is a synthesis response without detectable functional change.

## Evidence contrast

| Source and design | Measurement and controls | What is missing |
| --- | --- | --- |
| [Nielsen et al., PMID 25103963](https://europepmc.org/article/MED/25103963), five historical classic EDS cases and ten matched healthy controls | Six-hour tracer interval, skin and patellar tendon protein fractional synthesis rate (FSR). The authors compare IGF-I exposure with contralateral saline at an acute endpoint. They report similar baseline values and a within-case-group tendon response. | The abstract does not resolve genotype coverage, molecular mechanism, exact protein fraction, type V specificity, individual exclusions, missing specimens or a paired functional response. |
| [Nielsen et al., PMID 25122555](https://europepmc.org/article/MED/25122555), S407, cross-sectional clinical cEDS, historical BJHS and healthy groups | Seven cEDS biomechanics observations after one exclusion per [#162](issue-162-resistance-training-assessment.md). Eight BJHS and eight healthy comparators. Stiffness and Young's modulus about half those of comparison groups (p<0.05), dimensions similar. Four of five cEDS ultrastructure samples showed irregular fibrils. | COL5A1 variants in three of four tested cases. Remaining mechanisms and genotype-to-outcome mapping unresolved. No longitudinal repair contrast or reported FSR pairing in the abstract. |
| [Møller et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4241422/), S406, prior [#162](issue-162-resistance-training-assessment.md) and [#173](issue-173-human-functional-baseline.md) assessment | Four-month uncontrolled pilot. Three genetically verified classic EDS completers from nine consenting mixed diagnoses. Within-person patellar stiffness increased in all three. | Selection, lack of concurrent controls and undisclosed variants limit interpretation. No paired synthesis endpoint established in the previous assessment. |

### Quantitative boundary

PMID 25103963 reports mean ± SE in % per hour for cEDS versus healthy controls. Skin baseline 0.005 ± 0.002 versus 0.007 ± 0.002. Tendon baseline 0.008 ± 0.001 versus 0.009 ± 0.002. Tendon differences between exposed and contralateral sides 0.007 ± 0.002 versus 0.001 ± 0.001. The authors describe a significant response in cases and a nonsignificant response in controls. This does not establish a between-group interaction. No equivalence margin or interaction interval was verifiable. The contralateral comparison is distinct from longitudinal repair. The abstract does not establish a pre-exposure measurement in the same tendon.

Synthesis measures production over a window. Net accumulation also depends on loss. Neither net accumulation nor the assembly, deposition or organization of collagen V can be read from these summaries. The tissue protein label alone does not establish a purified collagen fraction. The two Nielsen reports share authors, tissue and year. No participant crosswalk was verified for these reports or the pilot. Do not treat them as independent replications, assume shared participants, pool them or correlate group averages.

## Access, provenance and resumption

On 2026-12-30 the Europe PMC REST search endpoint returned one result (25103963) for `TITLE_ABS:"Ehlers-Danlos" AND TITLE_ABS:tendon AND TITLE_ABS:("protein synthesis" OR "fractional synthesis")`. This bounded search can miss alternative wording or supplementary material. Primary abstracts were retrieved by EXT_ID with resultType=core and format=json. [Synthesis publisher](https://journals.physiology.org/doi/full/10.1152/japplphysiol.00157.2014), [mechanics publisher](https://faseb.onlinelibrary.wiley.com/doi/full/10.1096/fj.14-249656) and the Copenhagen, Aarhus and Birmingham records linked by [OpenAlex](https://api.openalex.org/works/https://doi.org/10.1152/japplphysiol.00157.2014) returned HTTP 403 here. OpenAlex identified no open synthesis full text. This is a retrieval limitation, not evidence that omitted details were never measured. Only public metadata, abstract summaries and prior reviews used. No redistribution rights assumed.

Local response SHA-256 values:

```text
848034f295f631d0cf8a14c96a9bb0dd1f38f941ad996f0fbed132021bf2eed2  25103963.json
d58606d8124ed9def3693e243a103664fe929d266ee209bbcc110ed32498a95d  25122555.json
086242ae1b7a85822584f443074b861b33e432a3d8b13e6581cc4def4936ae93  openalex.json
d0ba8a655116a989fe489adb3512d8fbdced1a6f730a01701e92bec6ff77f6f6  search.json
```

Park this surrogate claim. Resume on a permitted report linking participant-level change in a defined synthesis fraction to matched assembly or mechanical outcomes, with uncertainty, timing and mechanism documented. More precise fraction information alone would not meet the criterion. No additional human access request warranted. Preserve #36 and #38 blockers.

## Review

An independent Codex scientific reviewer matched all four checksums and group estimates at 19ca6a1. No material objection. Participant overlap and full-text access remain unresolved. No human expert review.
