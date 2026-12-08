# DOI-linked research deposit audit

Bounded audit for [issue #99](https://github.com/lurifaxel/eds/issues/99), accessed 2026-12-04. It checks three papers tied to missing files in #70 and #71. It does not repeat the earlier #70 supplement review.

## Results

| Paper and queue item | Repository finding | Decision impact |
|---|---|---|
| [Thiagarajan et al. 2025](https://doi.org/10.1002/1873-3468.70051), #70 | No new public fibroblast CLIP reads or target list surfaced in the scoped searches. The article states NGS data require a request. An ETH Zurich repository copy contains the open article, not raw CLIP data. | The missing fibroblast targetome remains unresolved. The existing author request remains the correct access route. No duplicate request or priority change. |
| [Zhang et al. 2017](https://doi.org/10.1080/03008207.2017.1370465), #71 | DataCite links a version 1 Taylor & Francis Figshare item, DOI [10.6084/m9.figshare.5938771.v1](https://doi.org/10.6084/m9.figshare.5938771.v1). It is licensed CC BY 4.0. | The deposit adds figure legends, plotted reporter figures, and a primer table. It supplies no raw replicate values or cEDS patient-cell evidence. |
| [Viglio et al. 2008](https://doi.org/10.1038/jid.2008.33), #71 | No related DataCite, Dryad, or Zenodo dataset surfaced in exact DOI searches. Figshare free-text results were ambiguous. The publisher provides an open-archive article. | No additional data file was verified. The paper's existing in vitro result remains the relevant record. |

## Zhang deposit contents

The Figshare record lists three files: a Word figure-legend file, a PDF figure-legend file, and Table S1. The repository metadata identify version 1 and a CC BY 4.0 license.

Table S1 lists primers for mouse Col5a1 and Gapdh, plus primers for a pre-miR-29b2 construct. Figure legends describe luciferase reporters in NIH/3T3 and MC3T3-E1 cells. They report means, standard deviations, and n=3. They do not define whether n represents independent cultures or technical replicates.

The full article, reviewed later from a locally supplied PDF under #71, states that figures report means and standard deviations from at least three independent experiments, with individual samples run in triplicate. Figure 4 reports n=3–4. This defines repeat experiments and technical triplicates, but not independent donor replication or the between-run culture structure. ATCC identifies NIH/3T3 as mouse embryonic fibroblasts and MC3T3-E1 as mouse calvarial preosteoblasts. These are not human cEDS cells. The supplement provides no raw replicate-level measurements, donor information, collagen V assembly, or matrix-function endpoint.

This supplement improves experimental-context traceability. It does not validate human miR-29b regulation or a cEDS treatment hypothesis. It does not justify advancing a target-site blocker.

## Search and limits

The three selected papers were searched through DataCite metadata, Zenodo records, and Dryad search. Figshare metadata and publisher data-availability pages were checked where relevant. Exact DOI searches returned the Zhang Figshare relationship. Two DataCite records resolve to one versioned item.

The DataCite query for the 2025 article timed out. Zenodo and Dryad exact-DOI searches returned no records for the selected papers. Figshare's free-text search returned unrelated token matches for two DOIs. Those results were excluded. Repository indexes are incomplete; no result does not prove that no deposit exists.

The three-paper limit was reached with #70 and the two prioritized #71 papers. Issue #96's conditional sample-key check was not repeated. Its previously documented donor-mapping result remains unchanged.

## Provenance

- Figshare metadata endpoint: `https://api.figshare.com/v2/articles/5938771`.
- Figshare version 1 files were downloaded to temporary storage and inspected. No file was committed.
- Figure-legend DOCX SHA-256: `dd0477e2f62e052e68440b7d5758cdbaf8dfae6495c08fb397916dd75add9a0c`.
- Figure-legend PDF SHA-256: `6d6ce842952503d5f63be9f72821f43912bcc2a03e673716add4aed301526e11`.
- Table S1 PDF SHA-256: `e3bcfd547f874a361c9055c4968806e6a282e90ada05548c513a4c0c54bd4147`.
- API source records and the ATCC cell-line references are catalogued as S266-S272.

## Independent review

Independent critical review verified the Figshare linkage, license, files, species, DataCite/Zenodo/Dryad checks, and search limits. No material errors were found.
