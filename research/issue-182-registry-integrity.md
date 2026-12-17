# Issue #182: Evidence and source registry integrity

Updated 2026-12-18. This is a registry maintenance report, not a new scientific assessment.

## Findings and repairs

The default-branch registry suite initially failed on E49 capitalization, four malformed evidence rows, and repeated source URLs. CSV parsing showed that unquoted commas shifted fields in E156, E158, E219, and E220. The records now parse into the eight declared columns.

| Record | Corrected field boundary | Preserved meaning |
| --- | --- | --- |
| E49 | Test now compares case-insensitively | The existing sentence and evidence record remain unchanged. |
| E156 | Rejoined comma-separated reviewer status text | GTEx credible-set and review limitations remain intact. |
| E158 | Restored the limitations phrase and status boundary | Proteomics caveats and provenance remain intact. |
| E219 | Rejoined the final status clause | The preliminary mismatch remains explicitly unresolved. |
| E220 | Restored the context, limitations, and status boundaries | Nonmatched variants and assay caveats remain explicit. |

Corrections were checked against maintained reports: `gtex-v10-col5a2-finemapping.md`, `matrix-proteomics-audit.md`, and `issue-157-beshg-integrin-reassessment.md`. This repair did not independently revalidate the underlying publications or datasets. No scientific claim, grade, hypothesis, or priority changed.

## Source aliases

All 465 source IDs remain available. Seventeen rows now identify their canonical same-URL record in `notes`. Titles, types, access dates, and prior notes remain present. Historical registry and report references therefore continue to resolve.

| Canonical ID | Alias IDs |
| --- | --- |
| S39 | S140 |
| S40 | S141 |
| S138 | S42 |
| S135 | S44 |
| S134 | S45 |
| S467 | S57 |
| S391 | S69 |
| S95 | S394 |
| S196 | S370, S378, S390, S397, S434, S452 |
| S197 | S285, S446 |
| S199 | S282 |

The registry test requires each repeated-URL group to have exactly one canonical record. Every alias must point directly to that record, which must share its URL.

## Validation and limitations

`python3 -m unittest tests.test_registries -v` passed all six tests. `git diff --check` passed.

The documented full-suite command ran 173 tests. Four modules failed to import because NumPy is unavailable in the active Python 3.14.5 environment. Six tests were skipped. These environment-related failures are outside the registry changes; the full suite is not reported as passing.

No source datasets or private data were acquired. Existing acquisition tests used mocked responses and temporary files outside the checkout. The unrelated untracked `.agents/skills/modal/` directory was preserved.
