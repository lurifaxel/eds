# COL5A1 3′ UTR miR-29 sites: presence and conservation in orthologous 3′ UTRs

Issue [#193](https://github.com/lurifaxel/eds/issues/193). Run 2026-12-23. **Provisional; not yet independently reviewed.** Standalone companion to the #70 seed-site report ([issue-70-mir29-seed-sites.md](issue-70-mir29-seed-sites.md), D120). Machine-readable results: [issue-193-mir29-site-conservation.json](issue-193-mir29-site-conservation.json); script `scripts/analyze_issue193_mir29_conservation.py`; tests `tests/test_analyze_issue193_mir29_conservation.py` (21).

## Verdict

**The seed core `GGTGCT` of the COL5A1 sites is conserved well beyond primates, at four of the five sites, against a G/C-matched background. This is the favourable direction of the issue's three, not the decisive negative it expected.** It is a post-hoc finding: the *prespecified* method was too insensitive to see it. Both results are reported. Conservation is weak evidence of function on its own and is not evidence that miR-29 regulates COL5A1 in fibroblasts.

- **Prespecified method (orthologue presence by gapless flank match).** Present in a minority of species at every site except two, and absent from all species at the 8mer at 1079. It is shown below to miss sites that a simple inspection of the orthologue's own site list finds, so it is **not** read as non-conservation.
- **Post-hoc banded alignment of the two 3′ UTRs.** Core conserved in 11 of 11 species at 553 (6mer), 9 of 11 at 1039 (7mer-m8), 6 of 11 at 1079 (8mer; the other five sit in an alignment gap), 9 of 9 evaluable at 1413 (8mer, class retained in all nine including opossum and chicken), and 5 of 9 evaluable at 1794 (7mer-m8; four in an alignment gap). Two cores are changed: 1039 in rabbit (`GCTGCC`) and chicken (`GCTGTT`).
- **Per site, never averaged.** The two strongest are the 6mer at 553 and the 8mer at 1413. The 8mer at 1079 and the 7mer-m8 at 1794 are the weakest, for a reason that is partly technical (§4).

**H8's sequence footing.** It improves from "a canonical site exists in the human reference" to "the core of four of the five sites is conserved to birds against a G/C-matched background", which is a better footing for any future functional test and nothing more; it does not change the miR-CLIP finding in E320 that the data cannot separate COL5A1 from COL5A2.

## 0. Prespecification

The species list, rule, record filter, query shape, partition rule, scanner and definition of "present" were committed in `9603f3f` **before any orthologue record was fetched**. They are unchanged here, with one correction to the stub: it says "11 species including human, 10 queried", but the list is **eleven non-human species**, all eleven queried (two primates, three Euarchontoglires, four Laurasiatheria, a marsupial and a bird). Species: chimpanzee, rhesus macaque, mouse, rat, rabbit, dog, cow, pig, horse, opossum, chicken. A species with no usable record is reported as absent, not replaced. Orthology is asserted **by gene symbol and organism only**, not by alignment, synteny or an orthology database (§5).

## 1. Sources and access

RefSeq mRNA records retrieved 2026-12-23 through NCBI E-utilities (`esearch`/`efetch`, `db=nuccore`, `rettype=gb`), query `COL5A1[gene] AND "<Organism>"[orgn] AND srcdb_refseq[prop]`; each query and each file's SHA-256 is in the JSON. Only `NM_`/`XM_` records were kept (genomic `NC_` and non-coding `XR_` dropped by the prespecified filter); curated and predicted records are both kept. A record without exactly one simple `CDS a..b` feature is reported as unparsed and never guessed; all kept records parsed. Human reference `NM_000093.5` reproduces the committed site map (positions 553, 1039, 1079, 1413, 1794; SHA-256 of the UTR matches). NCBI licences are the NLM data-use terms; nothing but derived coordinates and 6-nt cores is committed.

Closed on 2026-12-21 and not re-probed: NCBI `elink` gene-to-gene orthologs (empty for COL5A1), `api.ncbi.nlm.nih.gov` (NCBI Datasets v2 orthologs; proxy 403), UCSC, TargetScan, Ensembl, EBI, UniProt, gnomAD, ENCODE. That removes phastCons, phyloP, TargetScan conservation calls and any positional multi-species alignment from a trusted source.

## 2. Prespecified result (orthologue presence, gapless flank match)

A site is *present* if the human `GGTGCT` core occurs in the orthologue 3′ UTR where a gapless 30-nt window (15 nt each side) matches the human window at ≥80% identity; otherwise "flank not recognised". Composition-shuffle null: 0 of 500 shuffled UTR placements per record were recognised, so the criterion is specific. P = present in every kept record, p = in some, n = not found, l = flank found but core lost.

| Species | tier | 6mer@553 | 7mer-m8@1039 | 8mer@1079 | 8mer@1413 | 7mer-m8@1794 |
|---|---|---|---|---|---|---|
| Pan troglodytes | primate | P | P | n | n | n |
| Macaca mulatta | primate | P | P | n | P | P |
| Mus musculus | euarchontoglire | P | n | n | P | n |
| Rattus norvegicus | euarchontoglire | P | n | n | P | n |
| Oryctolagus cuniculus | euarchontoglire | n | n | n | n | n |
| Canis lupus familiaris | eutherian | P | n | n | n | n |
| Bos taurus | eutherian | P | n | n | P | n |
| Sus scrofa | eutherian | p | n | n | p | n |
| Equus caballus | eutherian | n | n | n | P | n |
| Monodelphis domestica | therian | P | n | n | P | n |
| Gallus gallus | amniote | n | n | n | P | n |

Present (P or p): 6mer 553 in 8 of 11; 7mer-m8 1039 in 2 (both primates); 8mer 1079 in 0; 8mer 1413 in 8 (macaque, mouse, rat, cow, pig, horse, opossum, chicken); 7mer-m8 1794 in 1 (macaque).

**This method is insensitive, and the evidence is in its own output.** It fails even in chimpanzee, whose records are 95% identical to human over aligned 6-mers, for the 8mer at 1079, plausibly because its flank window runs into the ATCT microsatellite (the repeat of rs16399, #191) and a one-base shift defeats a gapless comparison; chimpanzee's own site list has an 8mer at 1080, one base from human 1079. Its "not found" at 1413 and 1794 in chimpanzee and rabbit is because those RefSeq models have 3′ UTRs of 1,365 and 1,589 nt, which end before the site; that is annotation truncation, not loss. In mouse and rat the orthologue's own site list reads 6mer 489, 7mer-m8 988, 8mer 1018, 8mer 1334 and 7mer-m8 1706 (mouse, plus two further 6mers), the same class order as human at 553, 1039, 1079, 1413 and 1794 but shifted 51 to 88 nt by indels, which a gapless window cannot follow. The primary result is therefore a **lower bound on presence**, and the issue's "non-conservation beyond primates is decisive" cannot be concluded from it.

## 3. Post-hoc secondary: banded alignment (NOT prespecified)

Added after the primary result was seen, because the primary result was shown to be insensitive. A banded (±250 nt) affine-gap global alignment of the human 3′ UTR to each orthologue UTR (match +2, mismatch −3, gap open −8, extend −1, free trailing gaps) maps each human core base. A site is *core conserved* when the six aligned bases are contiguous and equal `GGTGCT`; *core changed* when contiguous and different; *g* when a core base falls in an alignment gap or the six are split by a gap; *—* when the orthologue UTR ends before the site (the record cannot speak to it). One record per species is shown (the longest UTR); duplicate records give identical calls except pig, where `NM_001014971.1` is a 356-nt-UTR record that ends before every site and is excluded, and chicken, where the five records agree.

The **background** is the fraction of all human 6-nt windows whose six aligned bases are contiguous and identical in the orthologue, restricted to windows with the same G/C count as the core (four of six), which answers the issue's warning that a GC-rich match is not automatically a constrained site. The last column is a one-sided binomial tail probability that this many of the five cores would be conserved by chance at that background, **counting sites in an alignment gap as not conserved**, which removes the bias from dropping the poorly conserved sites. C = conserved (✓ = site class also retained); X = changed (core shown).

| Species (record) | tier | UTR nt | 6mer@553 | 7mer-m8@1039 | 8mer@1079 | 8mer@1413 | 7mer-m8@1794 | G/C-matched background | cores conserved / evaluable | P (conservative) |
|---|---|---|---|---|---|---|---|---|---|---|
| Pan troglodytes (XM_016962040.4) | primate | 1365 | C 6mer ✓ | C 7mer-m8 ✓ | g | — | — | 0.94 | 2/3 | 0.9886 |
| Macaca mulatta (XM_028834624.2) | primate | 2240 | C 6mer ✓ | C 7mer-m8 ✓ | g | C 8mer ✓ | C 7mer-m8 ✓ | 0.73 | 4/5 | 0.6012 |
| Mus musculus (NM_015734.2) | euarchontoglire | 2512 | C 6mer ✓ | C 7mer-m8 ✓ | C 8mer ✓ | C 8mer ✓ | g | 0.19 | 4/5 | 0.0051 |
| Rattus norvegicus (NM_134452.3) | euarchontoglire | 2490 | C 6mer ✓ | C 7mer-m8 ✓ | C 8mer ✓ | C 8mer ✓ | g | 0.20 | 4/5 | 0.0065 |
| Oryctolagus cuniculus (XM_070066679.2) | euarchontoglire | 1589 | C 6mer ✓ | X GCTGCC | C 7mer-m8 | — | — | 0.14 | 2/3 | 0.0547 |
| Canis lupus familiaris (XM_038678111.2) | eutherian | 2223 | C 6mer ✓ | C 7mer-m8 ✓ | g | C 8mer ✓ | C 6mer | 0.23 | 4/5 | 0.0122 |
| Bos taurus (XM_059891908.1) | eutherian | 2144 | C 6mer ✓ | C 7mer-m8 ✓ | C 8mer ✓ | C 8mer ✓ | C 7mer-m8 ✓ | 0.22 | 5/5 | 0.0005 |
| Sus scrofa (XM_085010628.1) | eutherian | 2213 | C 6mer ✓ | C 7mer-m8 ✓ | C 8mer ✓ | C 8mer ✓ | C 7mer-m8 ✓ | 0.22 | 5/5 | 0.0006 |
| Equus caballus (XM_070251092.1) | eutherian | 2505 | C 6mer ✓ | C 7mer-m8 ✓ | g | C 8mer ✓ | C 7mer-m8 ✓ | 0.27 | 4/5 | 0.0199 |
| Monodelphis domestica (XM_007475262.4) | therian | 2582 | C 6mer ✓ | C 7mer-m8 ✓ | g | C 8mer ✓ | g | 0.08 | 3/5 | 0.0052 |
| Gallus gallus (NM_204790.4) | amniote | 2749 | C 6mer ✓ | X GCTGTT | C 8mer ✓ | C 8mer ✓ | g | 0.09 | 3/5 | 0.006 |

Reading it:
- **Primates carry no information** about constraint: G/C-matched aligned 6-mer identity is 74 to 94% there, so a conserved core is expected anywhere.
- **From mouse to chicken the background is low (8 to 27%), and three to five of the five cores are conserved in every species whose record reaches them**, with tail probabilities of 0.0005 to 0.02 (rabbit, with two sites beyond its truncated UTR, is 0.055). Opossum and chicken, the outgroups, retain the 6mer at 553 and the 8mer at 1413 with class, and chicken also retains the 8mer at 1079.
- The 8mer at 1413 is the single best-conserved site: core and class retained in all nine species whose records reach it.
- The 8mer at 1079 is in an alignment gap in chimpanzee, macaque, dog, horse and opossum. Chimpanzee's and macaque's own site lists contain an 8mer at 1080 and 1073, so the site is plausibly present there and the gap is the aligner's difficulty with the ATCT repeat; this is an observation about the orthologues' own site lists, not a conservation call, and is why the conservative test counts such sites against conservation.

## 4. Limits

- **Post hoc.** The alignment method was added after the prespecified method failed. It is a labelled secondary, not a replacement, and its significance values are descriptive.
- **The aligner is rewarded for matching the motif.** A conserved core pulls the alignment towards itself. The same aligner produced the background, which limits the bias but does not remove it.
- **The five sites are not independent** (1039 and 1079 are 40 nt apart in one repeat-rich stretch) and **the eleven species are not independent** (shared ancestry). The binomial tails assume independence and are not corrected for eleven comparisons.
- **Orthology is by symbol and organism**, and several records are RefSeq model predictions (`XM_`), not curated (`NM_` exist for human, mouse, rat, chicken and one truncated pig record). Paralogue or readthrough contamination was not tested.
- **Conservation is weak evidence of function.** The miR-29 seed is itself deeply conserved and collagen 3′ UTRs are GC-rich; a conserved match is not a constrained site, and nothing here shows miR-29 represses COL5A1 in any cell type. The #70 report and E320 stand: reference sequence and the workbook support neither direction of the COL5A2-over-COL5A1 asymmetry.
- **What would settle it:** Ensembl, UCSC or TargetScan access (positional multi-species alignment, phastCons, TargetScan conserved-site calls) and a model-free comparison of the 5′ and 3′ halves of the UTR.

## 5. Change required in the #70 report

Two edits, to apply when appropriate on that report (it is merged on `main`): in the "Not assessed" sentence, remove "conservation across species", and add after next-step 2 the clause "(done in #193: the core of four of the five sites is conserved to birds against a G/C-matched background, from a post-hoc alignment; the prespecified presence method was too insensitive to be read as non-conservation)".

## 6. Registers

Source row S563; evidence rows E321 to E323; decision D119.
