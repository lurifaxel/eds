# Collaboration and resource brief

Issue [#48](https://github.com/lurifaxel/eds/issues/48). Desk review checked 2026-12-03. This brief extends the assay plan in [#5](https://github.com/lurifaxel/eds/issues/5); it does not repeat assay design.

## Decision

The bounded review checked Coriell/NIGMS and ATCC catalogs and the GSE117680 study. It did not verify a currently obtainable dermal fibroblast line with confirmed COL5A1 haploinsufficiency. Several useful expert and service leads exist, but none confirms access to such cells or a qualified collagen V assembly assay. Keep experimental work in [#36](https://github.com/lurifaxel/eds/issues/36) blocked until those dependencies are resolved. No outreach, purchase, or funding application was made.

## Cell access leads

| Lead | Verified public information | Relevance and limits |
| --- | --- | --- |
| Coriell GM21815 | Cataloged as skin fibroblasts from a clinically affected person with COL5A1 p.Ser530Gly (S530G). The catalog lists frozen format, passage information, and prices of $262 academic and $448 commercial. These prices do not establish current inventory. [S112](../registries/sources.csv) | A possible structural-variant comparator, not a COL5A1 haploinsufficiency model. It cannot answer T01 restoration questions for a null allele. Confirm current stock, terms, genotype documentation, and intended use before any order. |
| Coriell GM21459 | Cataloged with a COL5A1 frameshift, but it is an Epstein-Barr-virus-transformed B-cell line. [S55](../registries/sources.csv) | Not a dermal fibroblast model. The listing does not establish a matched skin line or functional haploinsufficiency in fibroblasts. |
| ATCC CRL-1394 and CRL-1365 | The public pages describe EDS skin fibroblasts. Both currently show a stock-notification option. Public pages do not establish a COL5A1 genotype or cEDS subtype. The CRL-1394 product sheet is unavailable publicly. [S114](../registries/sources.csv) | Not qualified primary models. Do not infer mutation subtype or availability from the diagnosis label. Request lot-specific identity, genotype, and availability details if a future collaboration justifies it. |
| GSE117680 donor strains | The original cEDS fibroblast study used four strains. The published crosswalk classifies two COL5A1 cases as haploinsufficient, one COL5A1 case as dominant-negative, and one COL5A2 case as dominant-negative. See the [dataset curation](geo-sample-curation.md) and [original study](https://doi.org/10.1371/journal.pone.0211647). | Historical research material, not proof of present availability. Keep gene and variant mechanisms distinct. Ask whether cell stocks, genotype records, permissions, and transfer terms remain available. |

Coriell's general catalog also includes EDS lines without a confirmed cEDS genotype. Such records are not sufficient for model selection. [S1](../registries/sources.csv) and [S112–S115](../registries/sources.csv) are source records, not cell-access confirmations.

## Potential collaborators and services

| Lead | Public capability evidence and contact route | Limits and questions for a future inquiry |
| --- | --- | --- |
| University of Brescia EDS mechanisms group | Its institutional profile describes research on inherited connective-tissue disorders and EDS mechanisms. Its group includes authors of the four-donor cEDS fibroblast study. Public institutional contacts include Marco Ritelli (marco.ritelli@unibs.it), Marina Colombi (marina.colombi@unibs.it), and Nicoletta Zoppi (nicoletta.zoppi@unibs.it). [S117](../registries/sources.csv) | Historical authorship does not prove stored cells, current cEDS experimental work, willingness to collaborate, or transfer authority. Ask whether archived strains remain viable and shareable, and whether genotype, allele-expression, consent, passage, and culture records are available. |
| UW Medicine Collagen Diagnostic Laboratory | The institutional page describes EDS genetic testing, targeted splice analysis, and a cell and DNA repository. It states no active laboratory research projects are underway. [S116](../registries/sources.csv) | A potential variant-interpretation or splice-testing contact, not a confirmed fibroblast source or active research collaborator. Ask whether fee-for-service or consultation is available and what sample and consent requirements apply. The test-guide lists Dru Leistritz as a clinical genetic-counselor contact, not a research-cell contact. |
| NIH NHLBI Electron Microscopy Core | The core lists TEM preparation and external-user rates. Non-NHLBI sample preparation is listed at $460 per resin sample; fixation is listed at $120 per experiment. [S120](../registries/sources.csv) | General EM capability does not establish collagen V-specific labeling, fibril measurement, or eligibility for this project. Ask about immunogold experience, sample requirements, external access, and a written quote. TEM alone does not establish molecular identity or functional rescue. |
| UT Southwestern Electron Microscopy Core | The institutional FAQ states external academic users may apply. It estimates a minimum of about $600 to process two tissue pieces through assisted imaging at current rates. Published turnaround averages six to eight weeks. [S123](../registries/sources.csv) | The estimate is for a tissue workflow, not cultured fibroblast matrix or collagen V-specific analysis. Confirm sample suitability, external rates, required preparation, and a project-specific quote. |

No group or core was contacted. Public research capability is not evidence that a specific assay, collaboration, or sample is available.

## Funding and access terms

The Ehlers-Danlos Society describes annual clinical and basic-science grant calls and a Research Inner Circle. Its listed 2026 MCAS biomarker request had an August 14, 2026 deadline and does not directly fit this cEDS treatment question. The page does not verify an open, matching cEDS call on the date checked. Monitor future announcements only after a qualified institutional team and feasible scope exist. [S121](../registries/sources.csv)

The Society's Research Inner Circle describes periodic opportunities for researchers to present proposals to supporters. This is a potential future route, not a currently verified award or guaranteed funding source. [S124](../registries/sources.csv)

Coriell ordering requires institutional review of the sample-specific terms and intended use. The NIGMS repository describes an institutional MTA and research-intent process. ATCC's MTA limits use to research and restricts transfer; commercial or service use can require additional permission. Sample-specific donor consent and secondary-use permissions remain unknown from public catalog pages. [S112–S115, S118–S119](../registries/sources.csv)

The existing [assay feasibility brief](assay-feasibility.md) contains UAB TEM rate anchors and the staged pilot proposal. Those published rates are not a total budget. Cell acquisition, assay development, staff time, standards, shipping, ethics, and specialist review remain unquoted. Do not infer a feasible total from core prices alone.

## Smallest actionable next step

After a qualified investigator and institution are identified, ask the Brescia group whether the GSE117680 donor strains remain available and transferable. In parallel, obtain current catalog and MTA details from Coriell for GM21815 only if a structural-variant comparator is useful. Neither path substitutes for a confirmed haploinsufficient fibroblast model.

Before a pilot, resolve the following with the responsible laboratory:

1. Obtain genotype, allele mechanism, culture history, authentication, mycoplasma status, consent scope, and transfer conditions for each proposed donor and control.
2. Confirm availability of an orthogonal assay for secreted and matrix-associated collagen V assembly, with sensitivity and recovery appropriate to fibroblast abundance.
3. Use donor-level biological replication and the mechanism-specific gates in [#5](https://github.com/lurifaxel/eds/issues/5). A cell-line access result alone does not authorize an experiment.
4. Obtain written costs, biosafety review, ethics determination, and institutional approval before committing resources.

### Draft inquiry for human review

> Subject: cEDS fibroblast availability and collaboration feasibility
>
> We are preparing a preclinical study of COL5A1 haploinsufficiency and functional type V collagen in dermal fibroblasts. Does your group retain any genotype-confirmed COL5A1 haploinsufficient donor strains, including strains used in GSE117680? If so, could you advise whether they remain viable and whether their genotype, allele-expression, culture, consent, and transfer records permit external research use? We are also assessing access to validated collagen V assembly and matrix assays. We have not initiated experiments or requested a transfer. We would welcome guidance on feasibility, relevant controls, and appropriate institutional approvals.

This draft is not sent. Do not contact researchers or repositories without explicit authorization from the responsible project lead.

## Handoff and review

- **#36:** remains blocked on confirmed cells, assay qualification, and specialist review. This brief does not unblock experimental work.
- **#37:** remains blocked on a genotype-matched model and qualified variant-specific assay.
- **#38:** remains blocked on a qualified model and assay for matrix supplementation.
- **#8 / T05:** the Brescia group is an exploratory lead for cell-state expertise, not evidence of reprogramming capability or a current collaboration.
- **#5:** assay design remains in its existing brief; use that document for endpoints and pilot gates.

This is a public-source feasibility assessment. Qualified cEDS, collagen-biochemistry, and laboratory reviewers must assess the model and assay plan before experimental claims or work. The availability search is bounded and does not prove that no private or unindexed cells exist.

An independent AI review found the initial availability statement too broad. It now names the repositories and records checked. This is not qualified scientific or laboratory review.

No candidate treatment was selected, no experiment or data analysis was run, and no new efficacy evidence was generated.
