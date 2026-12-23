# Issue 196: repeated-load damage assessment

Status: provisional assessment, 2026-12-23. Source extraction and independent review are ongoing.

## Decision and scope

Determine whether repeated loading merits a companion to the conditional ring-strength endpoint from #179.
The alternative is that fatigue differences reflect geometry or loading rather than incremental damage information.
A negative finding retains the single-pull endpoint. Missing matched measurements leave the question unresolved.

## Prespecified evidence gates

Include primary studies with a defined Col5a1 haploinsufficiency model and matched controls.
Record species, tissue, age, sex, genotype, geometry, loading protocol, sample independence, and uncertainty.
Separate fatigue life, progressive damage, crack propagation, reversible relaxation, and peak tensile failure.
Compare nominal force and estimated stress where reported. Do not equate tendon with skin.

Advance a companion endpoint only if independent experiments show reproducible additional discrimination beyond peak strength.
Require comparable geometry and loading, uncertainty estimates, and evidence that differences are not explained by specimen size alone.
One study, a non-independent replication, or an unmatched loading protocol is insufficient to pass this gate.
The numerical effect and uncertainty will be reported as published; no post hoc effect-size threshold establishes success.
A precise negative requires adequate sensitivity for a prespecified effect, which may be unavailable in historical studies.

## Starting sources

- Connizzo et al., mouse supraspinatus: https://pmc.ncbi.nlm.nih.gov/articles/PMC4686235/
- Carlson et al., patellar tendon conference report: https://www.upoj.org/volume-30-june-2020/

Verify the full sources, study independence, and access conditions before drawing conclusions.

## Provisional source extraction

Connizzo et al. studied male mouse supraspinatus tendons, including Col5a1 heterozygotes and wild-type controls.
Twenty additional specimens per group underwent fatigue testing at 1 Hz.
Both groups used 0.75–2.75 N; the conditional null group used a different force range and is not directly comparable.
The authors reported approximately 40% fewer cycles to failure in heterozygotes.
They reported smaller cross-sectional area in heterozygotes, with no detected difference in maximum load or maximum stress.
The comparison therefore motivates further study but does not isolate a material fatigue effect from geometry.
Static and fatigue tests used different specimens, limiting individual-level incremental comparisons.
The authors' proposed fibril-sliding failure mechanism remains an interpretation, not a directly demonstrated tear pathway.
Source: [Connizzo et al. 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC4686235/), accessed through indexed public full text on 2026-12-23.
The PMC XML endpoint returned metadata only; Europe PMC returned an HTTP 500 response.

A later regression study explicitly reused data from Connizzo et al. and is not independent replication.
See [Connizzo et al. 2016 regression analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC4885754/).
The independent-replication gate remains open, as do the patellar report, tissue transfer, and direct tear-propagation evidence.

Carlson et al. reported female mouse patellar fatigue after injury and in uninjured controls.
Their 2020 report describes 60 mice, 1 Hz loading, and stress-based loading limits.
It reports changes in fatigue properties, but does not establish independent replication of the supraspinatus cycles-to-failure result.
The authors overlap with Connizzo et al.; the tissues, sex, injury context, and protocols differ.
The report does not establish incremental discrimination over matched single-pull strength.
Source: [Carlson et al., 2020, pages 190–192](https://www.upoj.org/wp-content/uploads/v30/UPOJ_v30_2020.pdf#page=202), accessed 2026-12-23.

Independent review identified an important comparator limitation: the ramp-to-failure followed preconditioning, relaxation, and frequency sweeps.
It is not a pristine single-pull test. Animals were 120-day-old males.
Reported fatigue cycles were 5,336 ± 2,849 for controls and 3,117 ± 2,068 for heterozygotes, as mean ± SD.
These are separate specimens from the preconditioned failure tests.

## Provisional decision

Retain #179's conditional ring-strength endpoint. The prespecified companion-endpoint gate is not met.
The current evidence does not establish a precise negative for cyclic loading or a tear-propagation endpoint.
Reassess with independently replicated, geometry-aware matched fatigue and failure data in a relevant tissue.
Independent scientific review confirmed the force ranges and confounding, and identified the preconditioned comparator limitation.
Expert biomechanics review remains necessary before experimental use.

## Search and review

On 2026-12-23, searches combined COL5A1, haploinsufficiency, fatigue, tendon, skin, and tear propagation.
They identified Connizzo, Carlson, and a regression paper that reuses Connizzo data.
This bounded search found no directly comparable skin tear-propagation study; it does not exclude unpublished evidence.
The indexed sources were read without copying full text. Their reuse licenses were not verified.
Sources S564–S566 and evidence E324 record provenance and limitations.
An independent AI reviewer checked the key results and corrections. Qualified biomechanics review remains outstanding.
