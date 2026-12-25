# Conservation and human variation at the five COL5A1 3′ UTR miR-29 sites

**Issue:** [#201](https://github.com/lurifaxel/eds/issues/201) · **Track:** T04 · **Status:** provisional; independent AI review completed and its findings applied; qualified review still required
**Data versions:** gnomAD v4.1 genomes (76,215 individuals); UCSC hg38 phyloP100way and phastCons100way · **Accessed:** 2026-12-25

## Question

[#193](https://github.com/lurifaxel/eds/issues/193) recorded the decisive residual in its own words: a conserved match is not a constrained site. It named phyloP, phastCons and TargetScan as the stronger methods and recorded them as unreachable. Two of the three are now available: `hgdownload.soe.ucsc.edu` was added to this environment's allowed hosts on 2026-12-25 at the repository owner's approval, and the gnomAD release files are reachable on their cloud mirrors.

**What #193 actually concluded, carried over with its own qualifications.** Across eleven non-human species the GGTGCT core of each site has a co-optimal placement at the human position in the longest-UTR record of every species that reaches it, by a **post-hoc unbanded alignment**; with the motif masked the placement stays optimal at the 6mer at 553 and the 8mer at 1413 but is **not established** at the other three, with 1079 the weakest call; the 1413 and 1794 sites were evaluable in ten species, not eleven; and #193's prespecified gapless-flank method recognised too few sites to be informative. #193 also reports a matched-window conservation enrichment of its own, in which five of ten pan-mammalian-conserved GC-matched windows were the five cores, so the matched-window idea below is a continuation of that, not a new device.

## Method

The 3′ UTR of the MANE Select transcript ENST00000371817 was taken from the Ensembl cDNA as the 2,540 bases following the CDS, and its SHA-256 was checked against the value recorded in `research/col5a1-mir29-transcript-map.json`; the digest matched (`aeaacd80…927145`). Seed matches were located from sequence alone and mapped to GRCh38 through the transcript's exon structure. Site-class definitions follow the canonical miR-29 seed-match classes used in #70 (S214, S215).

**This is a re-implementation check, not independent confirmation.** The script reads the same transcript map for the exon model, CDS offsets and UTR length, and validates its sequence against that file's own digest. Following the wording [#70](https://github.com/lurifaxel/eds/issues/70) adopted for the equivalent check, agreement rules out a coding error in the earlier script and demonstrates that the Ensembl extraction reproduces, and nothing more.

Two nulls were built from the same 3′ UTR:

- a **composition-matched sliding-window null**, over every window of the same length and GC count elsewhere in the UTR, with site positions excluded;
- a **trinucleotide-context expectation**, where the per-context probability that a base carries a variant is estimated across the whole UTR and summed over each window's positions.

**Departures from the prespecified method, disclosed rather than left implicit.** The issue prespecified windows matched jointly on length, GC content and trinucleotide context; the script instead builds those two matches separately and does not join them. It also prespecified a summed-allele-frequency comparison against matched windows, and the primate and placental conservation subsets alongside the 100-way. The allele-frequency null and the alignment subsets were not run. The joint matching matters more than it sounds: GC count is a composition match, not a mutability match, because CpG dinucleotides mutate roughly an order of magnitude faster, and **none of the five sites contains a CpG**. A CpG-free matched null is therefore the fairer comparison and is reported alongside the other two.

Scripts: [`analyze_col5a1_utr_site_constraint.py`](../scripts/analyze_col5a1_utr_site_constraint.py), [`fetch_ucsc_conservation_window.py`](../scripts/fetch_ucsc_conservation_window.py); tests: [`tests/test_issue201_utr_site_constraint.py`](../tests/test_issue201_utr_site_constraint.py).

**Power, stated before the result.** The five sites total 36 bases. Across 76,215 genomes the nulls expect between 4 and 7 variant-carrying positions in that span. Only near-total depletion is detectable, so on the human side the informative outcome was always going to be "no evidence of strong constraint", which is not evidence of no constraint.

## Result 1: the site map reproduces

Five canonical sites were recovered from sequence alone, at the same UTR positions as the earlier analysis: a 6mer at 553, 7mer-m8 matches at 1039 and 1794, and 8mers at 1079 and 1413. No per-site value is averaged across sites; counts are summed only for the power statement.

## Result 2: human variation — no depletion, as the power statement anticipated

| Site | class | GRCh38 | variant positions | allele counts | context expectation | GC-matched null | CpG-free null |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: |
| 553 | 6mer | 134,842,856–861 | 1 | 3 | 0.75 | 1.34 | ~1.0 |
| 1039 | 7mer-m8 | 134,843,342–348 | 1 | 2 | 0.79 | 1.29 | ~1.0 |
| 1079 | 8mer | 134,843,382–389 | 2 | 1, 1 | 1.01 | 1.44 | ~1.2 |
| 1413 | 8mer | 134,843,716–723 | 0 | — | 0.85 | 1.44 | ~1.2 |
| 1794 | 7mer-m8 | 134,844,097–103 | 1 | 2 | 0.82 | 1.29 | ~1.0 |
| **total** | | | **5** | | **4.22** | **6.79** | **5.42** |

There is no depletion against any of the three nulls, and the CpG-free null accounts for most of the gap between the other two. The whole 3′ UTR carries PASS single-nucleotide variants at 517 of 2,540 positions.

No per-position coverage filter was applied. The two variants inside the 1079 8mer carry allele numbers near 82,700 against roughly 152,100 elsewhere, so that site is genotyped in about half the samples; only 7 of the 517 variant positions in the UTR have an allele number below 100,000. Reduced detection would make a no-depletion result conservative rather than inflated.

## Result 3: cross-species conservation — four of the five sites are strongly conserved

Whole-UTR phyloP mean is 0.52 with a median of 0.197; phastCons mean is 0.266 with a median of 0.001, a strongly bimodal track. Percentile is taken among GC- and length-matched windows from the same UTR; recomputing against all same-length windows changes the percentiles by at most 0.01.

| Site | class | phyloP mean | pct | phyloP flanks (20 bp up / down) | phastCons mean | pct | phastCons flanks |
| --- | --- | ---: | ---: | --- | ---: | ---: | --- |
| 553 | 6mer | +5.97 | 1.00 | 2.15 / 3.25 | 1.00 | 0.98 | 0.89 / 1.00 |
| 1039 | 7mer-m8 | +4.59 | 0.99 | 0.19 / 0.94 | 0.91 | 0.89 | 0.03 / 0.63 |
| 1079 | 8mer | +3.72 | 0.97 | 0.92 / 0.60 | 0.98 | 0.94 | 0.76 / 0.46 |
| 1413 | 8mer | +4.21 | 0.98 | 1.11 / 0.97 | 1.00 | 0.98 | 0.58 / 0.39 |
| 1794 | 7mer-m8 | +0.66 | 0.67 | −0.28 / −0.37 | 0.77 | 0.86 | 0.06 / 0.01 |

Four of the five sites sit at phyloP 3.7 to 6.0 against a UTR median of 0.2, in the top few percent of matched windows, with phastCons at or near 1. The fifth, the 7mer-m8 at 1794, is unremarkable on phyloP: no base exceeds 2 and the maximum is 1.96. It should not be carried forward as equivalent to the other four, and its status is "not supported", not "refuted".

**How localised is the conservation?** The flanking-window means above answer this better than a contiguous run above a threshold, which breaks on single-base dips, including dips inside the sites: at phyloP above 2, only 6 of 7 bases of the 1039 site and 5 of 8 of the 1079 site clear it, and the apparent 2-base flank at 1413 is produced by one position scoring 0.06 between two above 2.9.

- For **1039, 1079 and 1413**, the 20-base flanks score far below the sites on both tracks, so the conserved sequence is local to the match.
- For **553, it is not.** Its flanks score phyloP 2.15 upstream and 3.25 downstream and phastCons 0.89 and 1.00, and its phastCons block extends 9 bases upstream and 43 downstream. The site with the highest score is therefore the one whose conservation is **not** specific to the match; a wider element containing it cannot be excluded. The same applies in weaker form to 1079 (phastCons block 12 up, 9 down) and 1413 (5 up, 7 down), so a wider element is possible for three of the four strong sites.
- At **1079** the phyloP peak is offset from the motif: the first three bases score 0.08, 0.09 and 1.02, and the site mean comes from five of eight bases. That converges with #193's masked-alignment doubt about 1079 rather than overturning it, and it means the two analyses do not agree on the site-level ordering — #193's strong pair was {553, 1413} and its weak pair {1079, 1794}, while on raw score here 1079 ranks third. On localisation rather than raw score the two orderings reconcile better: 1413 is strong in both, 1794 weak in both, 553 strong but not specific, and 1079 is the site both methods find hardest to call.

The two tracks are built differently — phastCons is a segmenting hidden Markov model and widens features by construction, while phyloP scores each base independently (S582, S583) — and that is a factual reason to read phyloP as the more specific of the two. It is not a licence to use whichever supports site specificity: at **1794** phastCons gives the narrowest and most motif-specific block of all five, 0.95 to 0.99 across five bases with 0.000 immediately upstream, while phyloP is flat there. The track difference drives the element-width sub-claim, not the four-of-five headline, on which both tracks agree.

## Interpretation

The prespecified rule was that constraint is claimed only when the human and cross-species sides agree, and that either alone is a single-method signal. They do not agree, so this is a single-method result: **four of the five sites are strongly conserved across 100 vertebrates at base resolution, three of them with the conservation localised to the match, and human population variation is uninformative at the available sample size.** That answers the residual #193 recorded, in the direction that keeps the miR-29 route alive, using a method #193 itself nominated as stronger than the one it could reach.

What it does not establish:

- **Conservation is not constraint on the site as a miR-29 element, and is not miR-29 regulation.** A constrained hexamer may be bound by another regulator, form part of an RNA structure, or overlap an element unrelated to microRNAs. Nothing here shows that miR-29 binds these sites in a cell; the only dataset bearing on binding is the restricted miR-CLIP workbook under #70, whose COL5A1 row rests on very few reads.
- **Sequence conservation is not a dose effect.** Even a functional site does not give the size of the expression change that losing it would cause, which is what #191 found no human anchor for and what [#202](https://github.com/lurifaxel/eds/issues/202) now bounds near zero for the common UTR markers.
- **The composition result from #70 stands.** Reference sequence still gives COL5A1 no excess of miR-29 sites over COL5A2 once base composition is matched; this report concerns the quality of the five sites, not their number.
- Only the 100-way alignment was used, and the primate and placental subsets that would separate deep from recent constraint were prespecified and not run.

## Independent review

One independent AI reviewer (Opus 5, 2026-12-25) reproduced the JSON output byte-identically from the committed script, verified all five site intervals by fetching Ensembl sequence for each, checked the wigFix parse for off-by-one errors against the authentic exon-16 splice sites, confirmed the GC matching is immaterial and the context-model circularity negligible, and confirmed that issue #201 was created before any output file was written. Three material findings are applied here: the contiguous-run statistic did not support the claim that the peaks were coextensive with the matches and has been replaced with flanking-window means, which show that site 553's conservation is not local; the phastCons block at 1413 was omitted and the track-width argument was applied unevenly, with site 1794 a counterexample; and the heading claimed constraint where the evidence shows conservation. Findings on the undisclosed departures from the prespecified method, the CpG mutability gap, the overstated independence of the site-map re-derivation, the compressed summary of #193, missing checksums, the coverage caveat and a vacuous test assertion are also applied. The reviewer confirmed no prior conservation work exists in the repository and that the novelty claims are defensible. Qualified review remains necessary.

## Reproduction

```
python3 - <<'EOF'
import pysam
vf = pysam.VariantFile("https://storage.googleapis.com/gcp-public-data--gnomad/release/4.1/vcf/genomes/gnomad.genomes.v4.1.sites.chr9.vcf.bgz")
with open("data/issue-201-utr-constraint/col5a1_genomes_region.vcf", "w") as out:
    out.write(str(vf.header))
    for rec in vf.fetch("chr9", 134641723, 134844843):
        out.write(str(rec))
EOF

python3 scripts/fetch_ucsc_conservation_window.py \
  --url https://hgdownload.soe.ucsc.edu/goldenPath/hg38/phyloP100way/hg38.100way.phyloP100way/chr9.phyloP100way.wigFix.gz \
  --chrom chr9 --start 134842300 --end 134844900 \
  --out data/issue-201-utr-constraint/phyloP100way_utr.json

python3 scripts/fetch_ucsc_conservation_window.py \
  --url https://hgdownload.soe.ucsc.edu/goldenPath/hg38/phastCons100way/hg38.100way.phastCons/chr9.phastCons100way.wigFix.gz \
  --chrom chr9 --start 134842300 --end 134844900 \
  --out data/issue-201-utr-constraint/phastCons100way_utr.json

python3 scripts/analyze_col5a1_utr_site_constraint.py \
  --vcf data/issue-201-utr-constraint/col5a1_genomes_region.vcf \
  --cdna-cache data/issue-201-utr-constraint/col5a1_cdna.txt \
  --phylop data/issue-201-utr-constraint/phyloP100way_utr.json \
  --phastcons data/issue-201-utr-constraint/phastCons100way_utr.json \
  --json-out data/issue-201-utr-constraint/site_constraint.json
```

Input checksums (SHA-256): genomes slice `f221bb93c5847b4d56985e2d4687b4222cf5c5a4f3f93b34a6aa1d6e0ffe761b`; phyloP window `070c4231e60d437c8ea93b597eb7e8d176f1a6d5974425a0c8fd22258adbb75d`; phastCons window `8db41e6727d55e630b42d1fb715abb79206a0b341a46b186588f08a6fe8b6290`. Software: Python 3.13.18; pysam 0.24.1 for the VCF slice only, since the analysis script parses plain text. Sequence from the Ensembl REST API (GRCh38), conservation from UCSC per-chromosome wigFix files (S575, S576), variants from `gnomad.genomes.v4.1.sites.chr9.vcf.bgz` (S574), all accessed 2026-12-25. The whole-genome bigWig files could not be used because the available pyBigWig build has no remote-file support; the per-chromosome wiggle files carry the same track data.
