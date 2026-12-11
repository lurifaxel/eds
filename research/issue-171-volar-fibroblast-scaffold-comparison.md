# Volar fibroblast identity and collagen/PMMA scaffold comparison

Issue [#171](https://github.com/lurifaxel/eds/issues/171). Provisional evidence assessment, 2026-12-11. Independent critical review pending.

## Question and conclusion

Can human skin studies distinguish cell-origin effects from the tissue response to a collagen/PMMA scaffold, and do either demonstrate resistance to skin injury?

The studies support two distinct signals in healthy human nonvolar skin. Sole-derived fibroblast injections are associated with selected volar-like features, including epidermal thickening and collagen-fiber measures. In the later study, collagen/PMMA was associated with recruitment of fibroblasts, endothelial cells, and immune cells across injection groups. This pattern is consistent with a host scaffold response, including foreign-body features.

The 2026 abstract explicitly reports treatment groups with and without collagen/PMMA, so the clinical study appears to include both scaffold conditions. However, the accessible abstract does not establish randomization, subject/site pairing, arm denominators, or which endpoints use contemporaneous controls. GEO says the three deposited scaffold-treated libraries were integrated with previously published cell-only samples; it does not show whether other endpoints use the study’s reported no-scaffold arms. The available records do not let us determine whether the study’s clinical results support a causal scaffold estimate or cell-by-scaffold interaction.

Neither study tested cEDS, COL5A1 haploinsufficiency, resistance to a controlled injurious load, wound incidence, or tissue failure. Increased firmness, epidermal thickness, collagen-fiber length, and cell density are structural or mechanical proxies. They do not prove protection from skin breakdown or generalized connective-tissue benefit.

## Evidence and study design

### Ectopic fibroblasts without the collagen/PMMA comparison

Lee et al. 2024 studied healthy volunteers in a phase 1 cell-therapy investigation. The paper reports 39 participants overall. Vehicle, scalp fibroblast, and sole fibroblast injections were placed at separate nonvolar thigh sites. The article describes within-participant site comparisons, but outcomes used varying subsets and the study varied cell dose, delivery schedule, and superficial-wounding preparation. Main figures aggregate those modifications; smaller subgroups were mostly not significant [S448].

Reported outcomes included durometer firmness, OCT and histologic epidermal thickness, keratinocyte size, second-harmonic-generation collagen-fiber length, papillary elastin, and skin markers. Sole fibroblasts increased some volar-like features versus vehicle or scalp fibroblasts. Scalp and sole fibroblasts both increased firmness versus vehicle in some comparisons. The paper reports tissue collection at two or five months for several structural assays and single-cell observations from two weeks through 17 months. The human study did not test pressure tolerance, friction injury, ulcer incidence, or wound repair.

The authors' stated aim was pressure adaptation and future protection from pressure-related skin problems. The reported human endpoints do not directly demonstrate that functional benefit. The broader paper also tested fibroblast pressure responses in vitro; those cell assays are not an in-vivo injury-protection outcome.

### Collagen/PMMA study and its comparison structure

Lee et al. 2026 studied healthy volunteers receiving vehicle, scalp-derived fibroblast, or sole-derived fibroblast injections at nonvolar skin sites, with and without collagen/PMMA according to the abstract. The investigators reported durometer, OCT, histology, single-cell, and spatial-transcriptomic outcomes. The abstract states that the scaffold promoted fibroblast, immune, and endothelial accumulation across treatment groups, while distinguishing these features from volar-fibroblast-associated changes in skin identity [S449].

The institutional study release describes ten healthy adults followed for five months. It says the same participants received control, scalp, and sole fibroblast sites, after collagen/PMMA was applied at predetermined sites. It also says the study was not designed to track transplanted fibroblasts separately from native cells [S453]. These details support within-person cell-source contrasts in the new cohort, but do not resolve how scaffold conditions were allocated or paired, nor endpoint-level denominators.

The institutional release says adding the filler did not substantially improve the volar-like changes. The accessible peer-reviewed abstract does not provide the effect estimates or exact tests behind that summary. Treat this as a provisional description, not a verified null effect.

GSE350894 has three GEO sample records: one vehicle, one scalp-fibroblast, and one sole-fibroblast single-cell library. GEO's overall-design field says these biopsies were collagen/PMMA-treated and were integrated with previously published matched cell-only samples without collagen/PMMA. The sample records do not state donor replication or define what “matched” means. They are not sufficient to treat individual cells as independent biological replicates or to determine participant overlap [S450].

The 2024 paper's public GEO series GSE231998 contains multiple modalities, time points, and treatment records. Its series metadata does not provide a participant crosswalk to the 2026 samples [S451]. The GEO metadata do not establish whether the historical cell-only samples are matched by participant, site, time point, dose, or protocol. We did not reanalyze cohort-level data.

The abstract reports both with-scaffold and without-scaffold conditions, but the accessible records do not show whether each endpoint uses a concurrent, paired contrast or the historical cell-only samples noted by GEO. The three deposited single-cell libraries are scaffold-treated and therefore cannot themselves estimate the scaffold effect. Recruitment across scaffold-treated vehicle and cell arms is consistent with a scaffold-associated response; it does not isolate PMMA from collagen, injection trauma, or other effects without the condition-specific design and analysis.

## Competing explanations

1. **Cell identity:** Sole-derived fibroblasts carry site-specific programs and modify selected skin features. Within-person comparisons against scalp fibroblasts and vehicle provide relevant evidence, though the outcomes remain proxies and vary by endpoint and participant subset.
2. **Scaffold or host response:** Collagen/PMMA is associated with increased stromal, endothelial, and immune-cell presence. The abstract reports with- and without-scaffold conditions, but available records do not show whether each endpoint used a concurrent paired contrast or establish allocation and arm denominators.
3. **Both:** Volar-like features may follow the source of injected fibroblasts while the scaffold independently recruits host cells. This best fits the reported pattern. The available abstract and GEO record do not show whether the clinical study estimated independent effects or an interaction with paired allocation.

Other explanations include injection injury, the collagen carrier, persistent PMMA, dose and schedule differences, and native-cell recruitment. The abstract describes foreign-body features and possible inflammatory or fibrotic/myofibroblast-associated programs. The institutional summary reports mononuclear/histiocyte-like cells around persistent PMMA, while stating that long-term effects remain unknown [S453]. These signals should not be equated with established progressive fibrosis.

## Relevance to cEDS and assay design

These are healthy-volunteer studies, not cEDS or genotype-defined models. Their transferability to COL5A1 haploinsufficiency is untested. The studies do not measure collagen V chain assembly, deposited type V collagen, fibril architecture specific to collagen V, or cEDS tissue function. The collagen/PMMA product is a mixed collagen and persistent synthetic-particle scaffold; its effects cannot be attributed to collagen V restoration.

For future cEDS compensation work that includes a scaffold, the design should separate: (a) scaffold plus vehicle, (b) scaffold plus cells or intervention, (c) the same cells or intervention without scaffold, and (d) a matched injection vehicle. Use contemporaneous donor-paired allocation when feasible. Track source-cell identity and persistence separately from native-cell recruitment. Pair cell counts and histology with prespecified tissue-level mechanics or resistance to a relevant controlled load. Include inflammation, foreign-body response, myofibroblast activation, fibrosis, tissue damage, and adverse events as separate outcomes.

A cEDS study should not treat firmness or collagen quantity alone as functional rescue. If the hypothesis is protection from injury, directly measure an appropriate injury or load-bearing endpoint. If the hypothesis is matrix compensation, measure matrix architecture and mechanics alongside cell survival and tissue integrity. These controls refine the lab-review checklist but do not satisfy its cell, assay, permission, resource, or expert-review prerequisites.

## Decision and limits

This evidence changes assay-design guidance: a scaffold can alter host-cell composition and should have a scaffold-only control. It does not advance volar fibroblasts, collagen/PMMA, or a regenerative treatment for cEDS. It does not change T03 or T05 priority scores or unblock #36 or #38.

The most decision-changing missing evidence is the full source-authored design and endpoint table, including participant/site allocation, scaffold condition, endpoint denominators, and which outcomes use the concurrent no-scaffold arms versus historical GEO comparators. This would establish which estimates are paired and which support scaffold-specific causal inference. A cEDS functional injury challenge would still be needed before disease-modifying claims.

## Data access and reuse

GSE350894 is public and contains three deposited 10x 3′ single-cell matrices. GSE231998 is also public. GEO states that it places no restrictions on GEO data use, while warning that submitters may claim copyright or other rights. No dataset-specific reuse license was located in the records inspected. No count matrix, raw reads, or participant-level data were downloaded or redistributed [S450–S452].

The 2026 article is open access under CC BY-NC-ND 4.0 according to Elsevier's article metadata. This report paraphrases findings and does not reproduce article figures or tables [S454]. The 2024 article page states an exclusive journal license; this source record does not grant permission to redistribute its article content [S448].

## Sources

- [Lee et al. 2024, *Science*](https://doi.org/10.1126/science.adi1650), full text and methods in [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11457755/). Registered as S448.
- [Lee et al. 2026, *Journal of Investigative Dermatology*](https://doi.org/10.1016/j.jid.2026.10.040), [PubMed record](https://pubmed.ncbi.nlm.nih.gov/43008965/). Abstract accessible; full article was not accessible in this review. Registered as S449.
- [GSE350894](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE350894) and [GSE231998](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE231998). Official GEO SOFT records were read for sample count, treatment labels, and design statements. Registered as S450–S451.
- [NCBI GEO data-use disclaimer](https://www.ncbi.nlm.nih.gov/geo/info/disclaimer.html). Registered as S452.
- [Johns Hopkins study release, November 10, 2026](https://www.hopkinsmedicine.org/news/newsroom/news-releases/2026/11/experimental-cell-therapy-improves-skin-resilience-advancing-treatments-for-skin-injuries). Used only for additional design and limitation details not present in the accessible abstract. Registered as S453.
- [Elsevier article metadata](https://api.elsevier.com/content/article/doi/10.1016/j.jid.2026.10.040?httpAccept=text%2Fxml). Registered as S454.

## Independent critical review

Independent critical review found and corrected a material overstatement: the primary abstract reports clinical conditions with and without scaffold. The report limits the historical-comparator caveat to the deposited single-cell integration and states that clinical allocation, pairing, arm sizes, and endpoint-specific comparator use remain unresolved. No further material issue was identified on recheck. Cohort overlap and endpoint-level denominators remain uncertain. Qualified human review is required before translating these healthy-volunteer findings to cEDS or any treatment claim.
