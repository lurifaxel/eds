# GM21640 public documentation audit

[Issue #227](https://github.com/lurifaxel/eds/issues/227) · P1 · T01 · 2026-12-30 · independently reviewed public audit

## Decision and scope

**Stop at a catalog lead.** GM21640 does not yet satisfy [M1](validation-roadmap.md). This narrows the [human fallback search](issue-177-model-fallback.md) without qualifying a model for H11 or H12. No functional, therapeutic or clinical inference follows.

The separate Codex leadership pass integrated at 0663d54 prioritized model uncertainty ahead of the independent symptom question #225. The [prior search](lead-exploration.md#2026-12-29-coriell-cross-reference) identified a candidate. The [predeclared check](https://github.com/lurifaxel/eds/issues/227#issuecomment-8230419606) would shortlist a supported mechanism for expert review, exclude a conflicting one or stop on missing evidence. The result is unresolved.

## What the public records establish

| Question | Finding and boundary |
| --- | --- |
| Tissue and context | [GM21640](https://catalog.coriell.org/0/Sections/Search/Sample_Detail.aspx?Product=CC&Ref=GM21640) lists human skin fibroblasts, site unspecified, with a historical EDS type I label. [GM21639](https://catalog.coriell.org/0/Sections/Search/Sample_Detail.aspx?Product=CC&Ref=GM21639) is a blood B-cell lymphoblastoid record. Reciprocal references and shared remarks make them dependent sources. Neither supplies a second independent fibroblast donor or matched control. |
| Sequence | The catalog attributes a molecular finding to pre-submission work. Its exon and base-change description lacks a reference transcript version and precise coordinate. The sequence remains ambiguous. No HGVS assignment, predicted consequence, mechanism or reclassification is warranted. |
| Allele expression | The catalog calls the allele null. Neither page presents line-specific evidence from an informative expressed marker or an equivalent RNA measurement. Loss remains unverified even if the underlying claim is correct. Residual expression or an altered product has not been excluded. Absence of public evidence cannot establish normal expression either. |
| Culture and controls | The fibroblast entry includes freeze passage information. It does not establish current lot identity, a matching lot certificate, complete history, current availability or a qualified comparison set. |
| Permission | [NIGMS ordering guidance](https://www.coriell.org/1/NIGMS/Linkouts/How-to-Order-Samples-from-the-NIGMS-Repository) and [Coriell signatory rules](https://catalog.coriell.org/1/Support/MTA-Assurance-Form) describe a research intent statement and an agreement signed by a principal investigator and institutional official. The ordering page labels form 1401-05 Rev H while the catalog link filename indicates Rev K. Verify applicable terms and revision with the institution before relying on either. No project permission established. |

## Independent evidence and negative search

[PMID 10796876](https://europepmc.org/article/MED/10796876) reports absent or unstable RNA from one allele in six individuals with historical EDS labels. [Wenstrup et al.](https://europepmc.org/article/MED/10777716) (S18) report complete or nearly complete loss in eight of 28 informative probands, with causal changes identified for a subset. This distinction supports assessing expression separately from sequence. Neither abstract identifies this line. Do not assign a published variant by exon number.

[Europe PMC title and abstract search](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%22GM21640%22%20OR%20TITLE_ABS%3A%22GM21639%22&format=json) returned zero records. The corresponding unfielded search returned an unrelated insect article (PMID 3972157). These checks cannot exclude an unindexed report, alias or supplement.

## Handoff

Keep [#36](https://github.com/lurifaxel/eds/issues/36) and #38 blocked. Reassess upon receipt of permitted line-specific molecular documentation. Record exact sequence and direct allele-expression support independently. Either could narrow uncertainty, neither alone qualifies M1. Independent controls, donor replication, stock, lot history, institutional permission and specialist review remain separate requirements. No contact, purchase, agreement, private records or experimental work.

## Provenance

Public HTML and Europe PMC metadata accessed 2026-12-30. Manual comparison of catalog and policy fields and abstract text. No raw material redistributed or reuse rights assumed. SHA-256 values identify the retrieved responses. Dynamic pages may change. The two abstract lookups used Europe PMC REST search with resultType=core and format=json, querying EXT_ID:10796876 and PMC1378044 respectively.

| Response | SHA-256 |
| --- | --- |
| GM21640 | `968118cef8a1b4d23043a2010a38024b1247d682086e70e5618f2e6b2836c155` |
| GM21639 | `5627d11c5756fecba7b2eda4ab98af8131d4e72ab81be28aaad1bc63a826d75b` |
| NIGMS ordering | `d617d9fd17f238f30659a265521c1d67f69d3bbc7206e20786ae33991023d8a8` |
| Signatory rules | `f42403f9b7e9961060b9452d047a0b6309bc5df3da80a179ad7191de2bcc0205` |
| PMID 10796876 | `e1d796e4325b7b68e0d5f0c13e1a10d8edac3810fbb73b827ee9378d8d4f51fa` |
| S18 | `dbd8e9f36ca610a4e504f70c0a5cec7912a0735263427cf1f958331c0c3b8cf1` |
| Title and abstract search | `7811bb2f107de0be6f221b96cca71ac2f1f108b6ba5e18271353acc8f7c66f52` |
| Unfielded search | `1a4040c25aad8894c5286f9da63def2cdd6b3bab9bf8730535a61c206f5c0185` |

## Review

A separate Codex scientific reviewer agent examined 5c71dc1, verified all eight response checksums and found no material objection. Unindexed evidence remains possible. This was AI review only. No human expert qualification was obtained.
