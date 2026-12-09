# Assessment of the 3D fibroblast-ring tensile assay

**Issue:** [#160](https://github.com/lurifaxel/eds/issues/160)
**Tracks:** T01 and T03
**Assessment date:** 2026-12-09

## Decision

The ring model is a plausible functional endpoint to discuss with a qualified laboratory. It directly measures tensile strength and stiffness in de novo human fibroblast-derived matrix. It is not a validated cEDS assay and does not measure collagen V.

This source improves the assay handoff for #36, but does not resolve its cell, donor, access, resource, or expert-review prerequisites. Keep #36 and #38 blocked. Do not advance the tested drugs as cEDS candidates.

## Source and model

Wu et al. describe a 3D ring system formed by cultured human dermal fibroblasts in molded agarose troughs. Rings form without an exogenous scaffold. The study used juvenile normal dermal fibroblasts from PromoCell and passages no greater than P8.

The ring ECM stained for collagen types I and III and fibronectin. The paper reports no type V-specific protein measurement. No cEDS or COL5A1-haploinsufficient fibroblasts were tested.

Rings were exposed to treatments beginning 24 hours after seeding. The assay continued for up to 14 days. The study measured ultimate tensile strength and maximum tangent modulus, normalized by cross-sectional area.

## Experimental findings

At day 14, 5 μM incyclinide increased tensile strength and stiffness. The lower 1 μM dose did not increase them. At 10 μM, both measures fell below control. The authors considered toxicity a likely explanation for high-dose changes. Mechanical comparisons included 13–15 rings per group. Ring dimensions and cellularity also changed over time.

PAT-1251, a LOXL2 inhibitor, reduced tensile strength and stiffness without reducing measured collagen content. Mechanical comparisons included 11–12 rings per group. It also reduced TGF-β1-associated increases in strength and stiffness. TGF-β1 alone raised collagen content and tensile measures in this model.

These results demonstrate that bulk collagen quantity and tensile properties can move separately in this assay. They do not show benefit in cEDS. In particular, lowering strength in a normal matrix is not evidence that weakening a fragile cEDS matrix would help.

## Relevance to the cEDS assay gate

The assay could complement collagen V measurements with a direct matrix-function endpoint. A cEDS adaptation would need independent donor-defined cell units, relevant controls, and local reproducibility. It should measure collagen V deposition and assembly separately from tensile function.

The paper's ring counts do not establish independent donor replication. The article does not provide raw data publicly. Its data statement offers them from the corresponding author on reasonable request. The article is under exclusive publishing rights. No contact or data request was made.

The model also needs specialized ring molds and tensile testing. The repository has no evidence that these capabilities are available to the project. This is a feasibility question for a qualified lab, not a confirmed route to pilot execution.

## Conclusion and resumption trigger

Add the ring model as one candidate functional assay to the existing lab-review checklist. Ask whether a qualified lab can adapt it to cEDS cells and measure donor-level collagen V, assembly, matrix structure, and tensile properties with viability controls.

No new treatment lead or priority change is justified. Independent AI review found no material scientific errors. Qualified laboratory review remains pending. Reassess when a qualified laboratory confirms access to genotype-verified cells and can evaluate the ring assay's cEDS suitability. Keep #36 and #38 blocked until their recorded prerequisites are met.

## References

- Wu Y, et al. *An in vitro model to measure the strength and stiffness of the extracellular matrix synthesized de novo by human fibroblasts.* PMID [40160211](https://pubmed.ncbi.nlm.nih.gov/40160211/); [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC11950444/).
- The current [lab-review checklist](lab-review-checklist.md) frames assay qualification questions for #36.
