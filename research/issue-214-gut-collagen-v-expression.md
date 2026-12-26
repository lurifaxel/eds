# Issue 214 — Is collagen V expressed in gut tissue near skin levels?

**Issue:** [#214](https://github.com/lurifaxel/eds/issues/214). **Date:** 2026-12-26.
**Status:** provisional. One independent review (2026-12-26) acted on; further review welcome. Exploratory; conclusions limited to relative bulk RNA.

## Question

Are COL5A1 and COL5A2 expressed in human gut tissue at levels that make internal-tissue involvement
in collagen V deficiency biologically plausible, compared with skin where the phenotype is established?
This is the expression half of the evidence that #212 requires before inferring an internal fibrosis
mechanism. It says nothing about how often adhesions or fibrosis occur, which is #210.

## Method, fixed before any gut value was read

GTEx v10 median TPM (S588, the file already held for the dose-anchor work). The script refuses to
run on any bytes other than the frozen file, SHA-256
`b951fd32aae5cad48435026e07225860596a411a75efd0519e00f330b7a98294`, and checks the header and every
row's width before using a value. The rules are in
`scripts/analyze_gut_collagen_v_expression.py` and were committed before the first run, as
`39f048e`:

- **Skin reference:** the mean of the two skin tissues' median TPM.
- **Primary tissues:** stomach, terminal ileum, sigmoid colon, transverse colon. Whether each GTEx
  sample spans the whole wall was not verified, so "whole wall" is not claimed anywhere here.
  **Secondary, exploratory:** the gastro-oesophageal junction, the mucosa and muscularis sub-layers,
  visceral omentum adipose and cultured fibroblasts.
- **A change made after the first run, on review:** the gastro-oesophageal junction was first listed
  as primary. GTEx describes its specimen as muscularis propria, which is a layer and not a bulk wall
  sample, so it was moved to secondary. This was a correction on factual grounds made after the
  numbers were seen, so it is disclosed here. It changes nothing: all four remaining primary tissues
  read the same.
- **COL5A2 is exploratory.** The issue prespecified the bands for COL5A1 only; applying them to
  COL5A2 is an extension, and its readings are reported but not counted as prespecified.
- **Reading, per tissue, no pooled verdict:** ratio to skin of 0.25 or more supports plausibility, 0.10
  or less does not, and **between is inconclusive**.

## Result

Every primary tissue falls in the supporting band for COL5A1, and the exploratory COL5A2 readings agree.

| tissue | COL5A1 TPM | ratio to skin | COL5A2 ratio to skin | COL5A1 : COL1A1 |
|---|---|---|---|---|
| stomach | 19.0 | 1.15 | 1.18 | 0.16 |
| terminal ileum | 23.1 | 1.40 | 2.26 | 0.15 |
| sigmoid colon | 108.8 | 6.61 | 5.14 | 0.22 |
| transverse colon | 46.6 | 2.83 | 2.81 | 0.18 |
| *skin reference* | *16.5* | *1.00* | *1.00* | *0.08* |

The secondary tissues also all clear 0.25, including the gastro-oesophageal junction (COL5A1 4.85
times skin, a muscularis propria specimen). The layer-specific tissues are named by organ, because
the ranges below span three organs and not one:

| organ | mucosa, COL5A1 ratio to skin | muscularis, COL5A1 ratio to skin |
|---|---|---|
| stomach | 0.36 | 4.34 |
| transverse colon | 0.57 | 5.70 |
| oesophagus | 0.61 | 3.83 |

So **muscularis is 3.8 to 5.7 times skin for COL5A1 across stomach, transverse colon and oesophagus,
and mucosa 0.36 to 0.61 times**. These are separately normalised per-layer medians. They do not
measure how much of the wall each layer makes up or how much each contributes to bulk expression,
so they do not show which layer drives the bulk numbers; that would need a composition-weighted
analysis. Visceral omentum is adipose tissue and is included as an exploratory comparison only (1.9
times skin); it says nothing about the peritoneum or mesothelium.

By the prespecified reading, **COL5A1 transcript levels in these bulk gut tissues are at or above the
skin reference, which is consistent with plausibility.** The bands are plausibility conventions, not
validated cut-offs, and the conclusion is limited to relative bulk RNA. The COL5A1 to COL1A1 **transcript** ratio is also higher in gut than in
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
- **No peritoneum or mesothelium sample exists in GTEx.** Omentum is adipose tissue and cannot
  establish peritoneal expression; no statement about the peritoneum follows from it.
- **Cultured fibroblasts are not bulk skin.** They differ in cell composition, culture state and
  normalisation, so the comparison against them is not like for like.
- **Single-cell access was not checked.** The issue made single-cell evidence conditional on
  confirming access to a public atlas first. No atlas was fetched or tested from this environment,
  which has a restricted network, so this report is bulk only and that part of #214 stays open.

## What it changes

It removes one reason to deprioritise #210–#212. The premise that internal tissues express these genes
is supported, so those questions are biologically plausible and the literature work under them can go
ahead. It does not support any inference about adhesions, fibrosis or any person.

## Independent review

One review on 2026-12-26 (commit `90f0dbb`) asked for the changes above: tests runnable by the
documented unittest command, a checksum and shape check before reading values, the junction
reclassified, COL5A2 labelled exploratory, single-cell access recorded, the omentum and fibroblast
limits stated, and conclusions limited to relative bulk RNA. All are made. The choice of skin as the
reference, and the leniency that follows from it, remain the first points a further reviewer should
test.
