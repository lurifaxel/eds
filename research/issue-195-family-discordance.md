# Issue 195: family discordance feasibility

Status: prospective protocol, 2026-12-24. No participant-level extraction has been performed for this issue.

## Decision

Determine whether public family data justify seeking a genotype-linked replication of skin fragility discordance.
The alternative is that ascertainment, age, injury opportunity, measurement, or variant uncertainty explains apparent differences.
Failure of a feasibility gate is not evidence that protective modifiers do not exist.

## Prespecified gates

Assess whether direct fragility and extensibility are recorded consistently for at least two relatives per family.
Do not substitute scarring for direct fragility or presume common pathogenic mechanism from family membership.
Check age at assessment, ascertainment and injury opportunity separately. Age is not a measure of injury exposure.
Advance a replication proposal only if at least five independent families show relevant discordance after these checks.
Require verified shared causal variant and mechanism before treating a family as a genotype-linked comparison.
If exposure or mechanism is unavailable, state that the corresponding gate is unassessable rather than satisfied.
This threshold is a feasibility rule, not a power calculation or evidence of a modifier.

## Privacy and provenance

The Ritelli supplement contains patient-level data. Keep source material under ignored local data storage.
Do not publish individual records, variants linked to phenotypes, or reconstructable small counts.
Avoid releasing family-level tables, denominators, and statistics that permit differencing against published tables.
Seek independent disclosure review before publishing any derived numerical result.
Source: [Ritelli et al. 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7393722/), with supplemental file provenance in the existing #184 assessment.

For this exploratory gate, age comparability requires the same adult/minor category and a gap of at most ten years.
The threshold is a conservative screening choice, not a validated clinical equivalence.
Missing age fails the age-comparability gate. An unrecorded exposure remains unknown, not zero.

## Provisional feasibility finding

The 2017 criteria sheet records traumatic splitting, generalized skin hyperextensibility, and age at evaluation.
Its headers do not include an injury-opportunity measure or a variant-mechanism classification.
Header inspection does not exclude information in free-text fields elsewhere.
The workbook also records variant notation, but this alone does not establish a shared causal mechanism.
Thus the prespecified exposure and mechanism gates are currently unassessable.
The age rule screens comparability but does not adjust for exposure or referral bias.

The local family screen keeps its output in ignored storage. No family counts or threshold outcomes are published.
A disclosure reviewer could not clear even a qualitative threshold without cross-release reconstruction analysis.
Do not treat this limitation as evidence for or against a protective modifier.

The public supplement was retrieved on 2026-12-24 and matched the SHA-256 recorded in #184.
The article states CC BY 4.0 and applies CC0 to data unless otherwise credited; the supplement has no separately verified license line.
No patient-level source material is committed. Independent scientific and disclosure review remain in progress.

## Independent review and reproducibility

An independent AI reviewer checked the schema, source checksum, local screening code, and saved summary.
The screen accepts matching positive or matching negative extensibility codes. It does not isolate hyperextensible relatives.
The reviewer confirmed the family pairing and age rule, and found no blank family identifiers or invalid numeric ages.
Nonnumeric or missing ages are excluded from age screening; potentially informative textual ages may be missed.
The screen does not assess injury exposure, ascertainment, shared genotype, or mechanism.
Review of code is not privacy clearance. No data-dependent count or threshold is cleared for publication.

Run `PYTHONPATH=<xlrd-directory> python3 scripts/analyze_issue195_feasibility.py` from the repository root.
The script requires xlrd 2.0.2 and the checksum-verified workbook in the ignored issue data directory.
It writes a private summary there and prints no patient-level output. Do not commit the generated summary.

## Decision and reopening

Do not propose genotype-linked protective-modifier replication from these data alone.
The relevant missing comparison is a family-level study with comparable injury opportunity and independently established variant mechanisms.
Reopen when such data become available with suitable disclosure safeguards and expert genetics review.
This feasibility result is not a negative test of protective modifiers.
