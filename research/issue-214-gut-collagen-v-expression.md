# Issue 214 — Is collagen V expressed in gut tissue near skin levels?

**Issue:** [#214](https://github.com/lurifaxel/eds/issues/214). **Date:** 2026-12-26.
**Status:** provisional. Independent review pending.

## Question

Are COL5A1 and COL5A2 expressed in human gut tissue at levels that make internal-tissue involvement
in collagen V deficiency biologically plausible, compared with skin where the phenotype is established?
This is the expression half of the evidence that #212 requires before inferring an internal fibrosis
mechanism. It says nothing about how often adhesions or fibrosis occur, which is #210.

## Method, fixed before any gut value was read

GTEx v10 median TPM (S588, the file already held for the dose-anchor work; SHA-256
`b951fd32aae5cad48435026e07225860596a411a75efd0519e00f330b7a98294`). The rules are in
`scripts/analyze_gut_collagen_v_expression.py` and were committed before the first run, as
`39f048e`:

- **Skin reference:** the mean of the two skin tissues' median TPM.
- **Primary tissues:** stomach, terminal ileum, sigmoid colon, transverse colon, gastro-oesophageal
  junction. **Secondary, exploratory:** mucosa and muscularis sub-layers, and visceral omentum
  adipose, which is the nearest GTEx proxy for peritoneum because GTEx has no peritoneum or
  mesothelium sample.
- **Reading, per tissue, no pooled verdict:** ratio to skin of 0.25 or more supports plausibility, 0.10
  or less does not, and **between is inconclusive**.

## Result

Every primary tissue falls in the supporting band, for both genes.

| tissue | COL5A1 TPM | ratio to skin | COL5A2 ratio to skin | COL5A1 : COL1A1 |
|---|---|---|---|---|
| stomach | 19.0 | 1.15 | 1.18 | 0.16 |
| terminal ileum | 23.1 | 1.40 | 2.26 | 0.15 |
| sigmoid colon | 108.8 | 6.61 | 5.14 | 0.22 |
| transverse colon | 46.6 | 2.83 | 2.81 | 0.18 |
| gastro-oesophageal junction | 79.8 | 4.85 | 3.46 | 0.41 |
| *skin reference* | *16.5* | *1.00* | *1.00* | *0.08* |

The secondary tissues also all clear 0.25. The sub-layers differ sharply in their own median TPM:
**muscularis is 3.8 to 5.7 times skin for COL5A1, mucosa 0.36 to 0.61 times**. These are separately
normalised per-layer medians. They do not measure how much of the whole wall each layer makes up or
how much each contributes to whole-wall expression, so they do not show which layer drives the bulk
numbers; that would need a composition-weighted analysis. Omentum adipose, the peritoneum proxy, is
1.9 times skin.

By the prespecified reading, **collagen V expression in gut tissue is plausible, and in most tissues
exceeds the skin reference.** The COL5A1 to COL1A1 **transcript** ratio is also higher in gut than in
skin (0.15 to 0.41 against 0.08). That is a transcript-level observation only. It does not measure
collagen V or collagen I protein or assembled matrix, and it leaves relative protein abundance and
functional importance unresolved.

## Why this is a weaker result than it looks

- **The reference makes passing easy.** Skin bulk is a low reference for COL5A1 at 16.5 TPM, and
  cultured fibroblasts reach 188.7 (11 times skin). The bands were fixed against skin because skin is
  where the phenotype is established, but a gut tissue clearing 0.25 of a low reference is a lenient
  test. Stated against cultured fibroblasts instead (a comparison chosen after seeing the numbers,
  so exploratory only), stomach is 0.10, terminal ileum 0.12, transverse colon 0.25 and sigmoid colon
  0.58 of the fibroblast level.
- **Bulk tissue mixes cell types.** Smooth muscle and fibroblasts both express collagen genes, so a
  high number in muscularis does not say which cell makes it, or whether that cell is the one involved
  in repair or adhesion. Single-cell data would, and none was fetched here.
- **Expression is not function and not disease.** Nothing here shows that collagen V deficiency alters
  any gut tissue.
- **No peritoneum or mesothelium sample exists in GTEx.** Omentum adipose is a proxy, and its closeness
  to the real tissue is unknown.

## What it changes

It removes one reason to deprioritise #210–#212. The premise that internal tissues express these genes
is supported, so those questions are biologically plausible and the literature work under them can go
ahead. It does not support any inference about adhesions, fibrosis or any person.

## Independent review

Not reviewed. The choice of skin as the reference, and the leniency that follows from it, are the
points a reviewer should test first.
