# Constraint on the five COL5A1 3′ UTR miR-29 sites

**Issue:** [#201](https://github.com/lurifaxel/eds/issues/201) · **Track:** T04 · **Status:** provisional, independent AI review completed, qualified review still required
**Data versions:** gnomAD v4.1 genomes (76,215 individuals); UCSC hg38 phyloP100way and phastCons100way · **Accessed:** 2026-12-25

## Question

[#193](https://github.com/lurifaxel/eds/issues/193) established that the GGTGCT core of each of the five mapped sites has a co-optimal placement at the human position across eleven non-human species, and recorded the decisive residual in its own words: a conserved match is not a constrained site. It named phyloP, phastCons and TargetScan as the stronger methods and recorded them as unreachable. Two of the three are now available: `hgdownload.soe.ucsc.edu` was added to this environment's allowed hosts on 2026-12-25 at the repository owner's approval, and the gnomAD release files are reachable on their cloud mirrors.

## Method

The 3′ UTR of the MANE Select transcript ENST00000371817 was taken from the Ensembl cDNA as the 2,540 bases following the CDS, and its SHA-256 was checked against the value recorded in `research/col5a1-mir29-transcript-map.json` before use; the digest matched (`aeaacd80…927145`), which independently verifies the sequence the earlier site map was built on. Seed matches were located from sequence alone and mapped to GRCh38 through the transcript's exon structure.

Two nulls were built from the same 3′ UTR, so that neither depends on an external expectation:

- a **composition-matched sliding-window null**, over every window of the same length and the same GC count elsewhere in the UTR, with the site positions excluded;
- a **trinucleotide-context expectation**, where the per-context probability that a base carries a variant is estimated across the whole UTR and summed over each window's positions.

Script: [`scripts/analyze_col5a1_utr_site_constraint.py`](../scripts/analyze_col5a1_utr_site_constraint.py) and [`scripts/fetch_ucsc_conservation_window.py`](../scripts/fetch_ucsc_conservation_window.py); tests: [`tests/test_issue201_utr_site_constraint.py`](../tests/test_issue201_utr_site_constraint.py).

**Power, stated before the result.** The five sites total 36 bases. Across 76,215 genomes the two nulls expect 4.2 and 6.8 variant-carrying positions in that span. Only near-total depletion is detectable, so on the human side the informative outcome was always going to be "no evidence of strong constraint", and that is not the same as evidence of no constraint.

## Result 1: the site map reproduces

Five canonical sites were recovered from sequence alone, at the same UTR positions as the earlier analysis: a 6mer at 553, 7mer-m8 matches at 1039 and 1794, and 8mers at 1079 and 1413. This is an independent re-derivation of the #75 and #70 map, and it rules out a coordinate error in what follows. Nothing is averaged across the five, following #193's rule.

## Result 2: human variation — no depletion, as expected from the power

| Site | class | GRCh38 | observed variant positions | context expectation | matched-window mean |
| --- | --- | --- | ---: | ---: | ---: |
| 553 | 6mer | 134,842,856–861 | 1 | 0.75 | 1.34 |
| 1039 | 7mer-m8 | 134,843,342–348 | 1 | 0.79 | 1.29 |
| 1079 | 8mer | 134,843,382–389 | 2 | 1.01 | 1.44 |
| 1413 | 8mer | 134,843,716–723 | 0 | 0.85 | 1.44 |
| 1794 | 7mer-m8 | 134,844,097–103 | 1 | 0.82 | 1.29 |
| **total** | | | **5** | **4.22** | **6.79** |

Every variant found is at an allele frequency near 1e-5, that is, a singleton or near-singleton. There is no depletion against either null. The whole 3′ UTR carries PASS single-nucleotide variants at 517 of 2,540 positions.

## Result 3: cross-species conservation — four of the five sites are strongly constrained

Whole-UTR phyloP mean is 0.52 with a median of 0.197; phastCons median is 0.001. Percentile is taken among GC- and length-matched windows from the same UTR.

| Site | class | phyloP mean | percentile | phastCons mean | percentile |
| --- | --- | ---: | ---: | ---: | ---: |
| 553 | 6mer | +5.97 | 1.00 | 1.00 | 0.98 |
| 1039 | 7mer-m8 | +4.59 | 0.99 | 0.91 | 0.89 |
| 1079 | 8mer | +3.72 | 0.97 | 0.98 | 0.94 |
| 1413 | 8mer | +4.21 | 0.98 | 1.00 | 0.98 |
| 1794 | 7mer-m8 | +0.66 | 0.67 | 0.77 | 0.86 |

Four of the five sites sit at phyloP 3.7 to 6.0 against a UTR median of 0.2, in the top few percent of matched windows, with phastCons at or near 1. The fifth, the 7mer-m8 at 1794, is unremarkable on phyloP: none of its bases exceeds phyloP 2 and its maximum is 1.96.

**How wide is the conserved sequence?** This matters, because conservation borrowed from a large overlapping element is a different claim from conservation of the match itself. On phyloP, using a threshold of 2, the conserved runs extend at most 2 bases upstream and 1 downstream of the sites: the peaks are essentially coextensive with the matches. On phastCons, using a threshold of 0.8, the blocks around the 553 and 1079 sites extend further — 9 bases upstream and 43 downstream of 553, and 12 upstream and 9 downstream of 1079 — so an element of 30 to 60 bases containing those two sites cannot be excluded. phastCons is a segmenting hidden Markov model and widens features by construction, while phyloP scores each base independently, so the sharp phyloP peaks are the more specific evidence.

## Interpretation

The prespecified rule was that constraint is claimed only when the human and cross-species sides agree, and that either alone is reported as a single-method signal. They do not agree, so this is a single-method result: **four of the five sites are strongly conserved across 100 vertebrates at base resolution, and human population variation is uninformative at the available sample size.** This answers the residual #193 recorded, in the direction that keeps the miR-29 route alive, and it does so with a method #193 itself nominated as stronger than the one it had to use.

What it does not establish, and the list is not short:

- **Conservation is not miR-29 regulation.** A constrained hexamer can be bound by another regulator, be part of an RNA structure, or overlap an element with no relation to microRNAs. Nothing here shows that miR-29 binds these sites in a cell, and the one dataset that bears on binding is the restricted miR-CLIP workbook under [#70](https://github.com/lurifaxel/eds/issues/70), whose COL5A1 row rests on very few reads.
- **Sequence conservation is not a dose effect.** Even a functional site does not tell us the size of the expression change that losing it would cause, which is the quantity [#191](https://github.com/lurifaxel/eds/issues/191) found no human anchor for and [#202](https://github.com/lurifaxel/eds/issues/202) now bounds near zero for the common UTR markers.
- **The composition result from #70 stands.** Reference sequence still gives COL5A1 no excess of miR-29 sites over COL5A2 once base composition is matched; this report concerns the quality of the five sites, not their number.
- The 1794 site should not be carried forward as equivalent to the other four, and the conclusion for it is "not supported", not "refuted".
- Only the 100-way alignment was used. Deeper alignments and a formal element-level test were not run.

## Reproduction

```
python3 scripts/fetch_ucsc_conservation_window.py \
  --url https://hgdownload.soe.ucsc.edu/goldenPath/hg38/phyloP100way/hg38.100way.phyloP100way/chr9.phyloP100way.wigFix.gz \
  --chrom chr9 --start 134842300 --end 134844900 \
  --out data/issue-201-utr-constraint/phyloP100way_utr.json

python3 scripts/analyze_col5a1_utr_site_constraint.py \
  --vcf data/issue-201-utr-constraint/col5a1_genomes_region.vcf \
  --phylop data/issue-201-utr-constraint/phyloP100way_utr.json \
  --phastcons data/issue-201-utr-constraint/phastCons100way_utr.json \
  --json-out data/issue-201-utr-constraint/site_constraint.json
```

Software: Python 3.13.18, pysam 0.24.1. Sequence from the Ensembl REST API (GRCh38), conservation from UCSC hg38 per-chromosome wigFix files, variants from `gnomad.genomes.v4.1.sites.chr9.vcf.bgz`, all accessed 2026-12-25. The whole-genome bigWig files could not be used because the available pyBigWig build has no remote-file support; the per-chromosome wiggle files carry the same track data.
