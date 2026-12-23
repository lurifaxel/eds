# COL5A1 3′ UTR miR-29 sites: presence and conservation in orthologous 3′ UTRs

Issue [#193](https://github.com/lurifaxel/eds/issues/193). Run 2026-12-23. Independent review 1 (Opus) found five material problems and review 2 reproduced every computed number from a separate implementation and asked for wording and test fixes, applied here (no value changed). Standalone companion to the #70 seed-site report ([issue-70-mir29-seed-sites.md](issue-70-mir29-seed-sites.md), D120). Machine-readable results: [issue-193-mir29-site-conservation.json](issue-193-mir29-site-conservation.json); script `scripts/analyze_issue193_mir29_conservation.py`; tests `tests/test_analyze_issue193_mir29_conservation.py` (36).

## Verdict

**In the longest-UTR record of every species that reaches a site, the GGTGCT core has a co-optimal alignment placement at the human position, from chimpanzee to chicken. That is more than the prespecified method could see, and the opposite of the issue's "decisive" negative reading. It is a post-hoc result: strong at the 6mer at 553 and the 8mer at 1413, and only "a placement exists" at the other three.**

- **Prespecified method (flank-only, gapless): few sites recognised, and it is insensitive.** Present in 7 of 11 species at the 6mer at 553, 2 at the 7mer-m8 at 1039, none at the 8mer at 1079, 6 at the 8mer at 1413 and 1 at the 7mer-m8 at 1794. This is a lower bound on presence, not a finding of non-conservation (§2).
- **Post-hoc unbanded alignment, rule "some co-optimal alignment places the core contiguously on `GGTGCT`".** Core conserved in 11 of 11 species at 553, 11 of 11 at 1039, 11 of 11 at 1079, 10 of 10 evaluable at 1413 and 10 of 10 at 1794. The site class is also kept in 11, 9, 10, 10 and 8 of those. The chimpanzee UTR is truncated (it ends before 1413 and 1794), as is pig `NM_001014971.1` (356 nt, excluded); the other records reach every site. The call is for the longest record per species: two of five chicken records call 1039 suboptimal (deficit 2). Background: 5 to 22 percent of G/C-matched human 6-mer windows have such a placement from mouse to chicken (§3).
- **Strong versus conditional (a judgement, one criterion).** With the five cores masked out of the alignment (§3), the core is still optimal at 553 in 11 of 11 species and at 1413 in 9 of 10; I call those two strong. At 1039 it holds in 8 of 11, at 1794 in 5 of 10 and at 1079 in 2 of 11; for those, conservation is **not established without the motif**. The masked pass is biased against repeat-rich sites (§3), so m > 0 is not proof that the motif drives the call. Separately, the reviewer's trials of seven alternative scoring schemes (not in the committed script) found rabbit and chicken at 1039 and opossum at 1794 failing in several, and a few other calls (rabbit 1413; 1079 in macaque, dog and horse) failing in one: treat scheme-sensitivity as likely wherever the masked deficit is non-zero.
- **Per site, never averaged.** Strongest: the 6mer at 553 and the 8mer at 1413. Weakest: the 8mer at 1079 (a repeat-rich stretch) and the 7mer-m8 at 1794.

**H8's sequence footing** improves from "a canonical site exists in the human reference" to "the GGTGCT core of the 6mer at 553 and the 8mer at 1413 has a co-optimal placement at the human position in every species whose longest record reaches it, to chicken, and stays optimal with the motif masked in 11 of 11 and 9 of 10 (dog at 1413 is the exception); at the other three sites a placement exists but is not established without the motif". A conserved match is not a constrained site (the miR-29 seed is deeply conserved and collagen 3′ UTRs are GC-rich), so this is a better footing for a future functional test and nothing more. It does not change E320: the miR-CLIP data cannot separate COL5A1 from COL5A2.

## 0. Prespecification

The species list, rule, record filter, query shape, partition rule, scanner and definition of "present" were committed in `9603f3f` **before any orthologue record was fetched**. They are unchanged here, with one correction to the stub: it says "11 species including human, 10 queried", but the list is **eleven non-human species**, all eleven queried (two primates, three Euarchontoglires, four Laurasiatheria, a marsupial and a bird). Species: chimpanzee, rhesus macaque, mouse, rat, rabbit, dog, cow, pig, horse, opossum, chicken. A species with no usable record is reported as absent, not replaced. Orthology is asserted **by gene symbol and organism only**, not by alignment, synteny or an orthology database (§4).

**Disclosure of a departure and its correction.** The prespecified window is the 30 nt flanking the site, the site itself excluded. My first run scored the flanks plus the site (36 to 38 nt), which let the motif help recognise its own flank, and produced 8 of 11 at 553 and 8 of 11 at 1413. Independent review caught this. The numbers here are the corrected flank-only run (7 and 6). The prespecified category "seed match elsewhere, flank not recognised" was also missing from that first implementation and is restored.

## 1. Sources and access

RefSeq mRNA records retrieved 2026-12-23 through NCBI E-utilities (`esearch`/`efetch`, `db=nuccore`, `rettype=gb`), query `COL5A1[gene] AND "<Organism>"[orgn] AND srcdb_refseq[prop]`; each query and each file's SHA-256 is in the JSON. 49 esearch hits; only `NM_`/`XM_` records were kept (genomic `NC_` and non-coding `XR_` dropped by the prespecified filter), giving **28 records**; curated and predicted records are both kept. A record without exactly one simple `CDS a..b` feature is reported as unparsed and never guessed; all kept records parsed. Human reference `NM_000093.5` reproduces the committed site map (positions 553, 1039, 1079, 1413, 1794; SHA-256 of the UTR matches). NCBI licences are the NLM data-use terms; nothing but derived coordinates and 6-nt cores is committed. The reviewer re-fetched all 28 records and confirmed the accessions, lengths and SHA-256s, and found no readthrough or paralogue contamination.

Closed on 2026-12-21 and not re-probed: NCBI `elink` gene-to-gene orthologs (empty for COL5A1), `api.ncbi.nlm.nih.gov` (NCBI Datasets v2 orthologs; proxy 403), UCSC, TargetScan, Ensembl, EBI, UniProt, gnomAD, ENCODE. That removes phastCons, phyloP, TargetScan conservation calls and any positional multi-species alignment from a trusted source.

## 2. Prespecified result (orthologue presence, gapless flank-only match)

A site is *present* if the human `GGTGCT` core occurs in the orthologue 3′ UTR where a gapless 30-nt window (15 nt each side, the site excluded) matches the human flanks at ≥80% identity. Categories: conserved site; flank found but core lost; **seed match elsewhere, flank not recognised** (the orthologue UTR contains `GGTGCT` somewhere, but not where the flank matches); not found. Composition-shuffle null: 0 of 500 shuffled UTR placements per record were recognised, so the criterion is specific. P = present in every kept record, p = in some, e = seed match elsewhere and flank not recognised, n = not found in any record.

| Species | tier | 6mer@553 | 7mer-m8@1039 | 8mer@1079 | 8mer@1413 | 7mer-m8@1794 |
|---|---|---|---|---|---|---|
| Pan troglodytes | primate | P | P | e | e | e |
| Macaca mulatta | primate | P | P | e | P | P |
| Mus musculus | euarchontoglire | P | e | e | P | e |
| Rattus norvegicus | euarchontoglire | P | e | e | P | e |
| Oryctolagus cuniculus | euarchontoglire | e | e | e | e | e |
| Canis lupus familiaris | eutherian | P | e | e | e | e |
| Bos taurus | eutherian | P | e | e | P | e |
| Sus scrofa | eutherian | p | e | e | p | e |
| Equus caballus | eutherian | e | e | e | P | e |
| Monodelphis domestica | therian | e | e | e | e | e |
| Gallus gallus | amniote | e | e | e | e | e |

Present (P or p): 6mer 553 in 7 of 11; 7mer-m8 1039 in 2 (both primates); 8mer 1079 in 0; 8mer 1413 in 6 (macaque, mouse, rat, cow, pig, horse); 7mer-m8 1794 in 1 (macaque). Where it fails, the best flank identity is 47 to 77 percent, so the failures are not marginal.

**This method is insensitive, and the evidence is in its own output.** It fails at 1079 in chimpanzee, whose G/C-matched 6-mer background identity with human is 94%, and whose own site list holds an 8mer at 1080, one base from human 1079. The cause is not a one-base shift: the right flank of that site runs through the ATCT microsatellite (the repeat of rs16399, #191), the chimpanzee copy differs by a 4-nt repeat unit, and the best gapless flank match is 20 of 30. In mouse and rat the orthologue's own site list contains the same class order as human (plus one or two further 6mers) at positions shifted by tens of nucleotides by indels, which a gapless window cannot follow. The chimpanzee UTR (1,365 nt) ends before 1413 and 1794 and pig `NM_001014971.1` (356 nt) before every site; that is annotation truncation, not loss. The primary result is therefore a **lower bound on presence**.

## 3. Post-hoc secondary: unbanded co-optimal alignment (NOT prespecified)

Added after the primary result was seen. A first banded (±250 nt) version of this alignment was found by independent review to be unreliable: its band excluded the true offset in rabbit (−313 to −570) and opossum (+324), and arbitrary tie-breaking produced spurious "gap" calls at repeat-unit ties. It was replaced by an **unbanded** global affine-gap alignment (match +2, mismatch −3, gap open −8, extend −1, free trailing gaps), and the call no longer depends on one traceback:

- A core is **conserved** if some *co-optimal* alignment places the six human core bases contiguously on `GGTGCT`, i.e. the best alignment forced to do so scores exactly the unconstrained optimum (deficit 0). Otherwise it is *suboptimal* (deficit > 0), or absent if the orthologue UTR has no `GGTGCT`, or *ends before the site* (not evaluable).
- The **background** applies the same rule to every human 6-nt window with the same G/C count as the core (four of six; 546 to 569 windows per species, 319 for the shorter chimpanzee UTR). The last column is a one-sided binomial tail probability for as many of the evaluable cores being conserved at that background.
- **Masked deficit (m).** The same forced-versus-optimal comparison with all five human cores replaced by wildcards that score 0. m0 means the core is still optimal when the motif cannot attract the alignment. m > 0 means the call depended on the motif.
- One record per species is shown (the longest UTR). Other records agree except pig `NM_001014971.1` (356-nt UTR, ends before every site, excluded) and two of five chicken records, which call 1039 suboptimal (consistent with the scheme sensitivity below). C = core conserved, ✓ = site class also retained, `cl` = class changed.

| Species (record) | tier | UTR nt | 6mer@553 | 7mer-m8@1039 | 8mer@1079 | 8mer@1413 | 7mer-m8@1794 | G/C-matched background | cores conserved / evaluable | P |
|---|---|---|---|---|---|---|---|---|---|---|
| Pan troglodytes (XM_016962040.4) | primate | 1365 | C ✓, m0 | C ✓, m0 | C ✓, m4 | — | — | 0.94 | 3/3 | 0.8234 |
| Macaca mulatta (XM_028834624.2) | primate | 2240 | C ✓, m0 | C ✓, m0 | C ✓, m12 | C ✓, m0 | C ✓, m0 | 0.73 | 5/5 | 0.211 |
| Mus musculus (NM_015734.2) | euarchontoglire | 2512 | C ✓, m0 | C ✓, m12 | C ✓, m11 | C ✓, m0 | C ✓, m4 | 0.13 | 5/5 | <0.0001 |
| Rattus norvegicus (NM_134452.3) | euarchontoglire | 2490 | C ✓, m0 | C ✓, m0 | C ✓, m11 | C ✓, m0 | C ✓, m5 | 0.14 | 5/5 | 0.0001 |
| Oryctolagus cuniculus (XM_070066679.2) | euarchontoglire | 1589 | C ✓, m0 | C (class lost), m2 | C (class lost), m6 | C ✓, m0 | C ✓, m0 | 0.08 | 5/5 | <0.0001 |
| Canis lupus familiaris (XM_038678111.2) | eutherian | 2223 | C ✓, m0 | C ✓, m0 | C ✓, m9 | C ✓, m2 | C (class lost), m6 | 0.17 | 5/5 | 0.0002 |
| Bos taurus (XM_059891908.1) | eutherian | 2144 | C ✓, m0 | C ✓, m0 | C ✓, m0 | C ✓, m0 | C ✓, m0 | 0.15 | 5/5 | 0.0001 |
| Sus scrofa (XM_085010628.1) | eutherian | 2213 | C ✓, m0 | C ✓, m0 | C ✓, m10 | C ✓, m0 | C ✓, m0 | 0.16 | 5/5 | 0.0001 |
| Equus caballus (XM_070251092.1) | eutherian | 2505 | C ✓, m0 | C ✓, m0 | C ✓, m12 | C ✓, m0 | C ✓, m0 | 0.22 | 5/5 | 0.0005 |
| Monodelphis domestica (XM_007475262.4) | therian | 2582 | C ✓, m0 | C ✓, m0 | C ✓, m4 | C ✓, m0 | C ✓, m7 | 0.06 | 5/5 | <0.0001 |
| Gallus gallus (NM_204790.4) | amniote | 2749 | C ✓, m0 | C (class lost), m10 | C ✓, m0 | C ✓, m0 | C (class lost), m10 | 0.05 | 5/5 | <0.0001 |

Counts of core conserved / class retained / still optimal when masked: 6mer@553 11 / 11 / 11 of 11; 7mer-m8@1039 11 / 9 / 8 of 11; 8mer@1079 11 / 10 / 2 of 11; 8mer@1413 10 / 10 / 9 of 10; 7mer-m8@1794 10 / 8 / 5 of 10.

Reading it:
- **Primates carry no information** about constraint: G/C-matched background identity is 73 to 94% there, so a conserved core is expected anywhere. Macaque and chimpanzee are shown for completeness.
- **From mouse to chicken the background is 5 to 22%** and the core is conserved at every site the record reaches. Tail probabilities: below 0.0001 in mouse, rabbit, opossum and chicken; 0.0001 in rat, cow and pig; 0.0002 in dog; 0.0005 in horse. The class is lost in five of the 45 calls from mouse to chicken, so a conserved core is not always a conserved site type: rabbit at 1039 and 1079, dog at 1794, chicken at 1039 and 1794.
- **The 6mer at 553 and the 8mer at 1413 are the cleanest**: conserved in every species that reaches them, class retained everywhere, still optimal with the motif masked in 11 of 11 and 9 of 10 (dog at 1413 is the exception, m2).
- **The 8mer at 1079 is the weakest call.** A co-optimal placement exists in 11 of 11, but masked it is optimal in cow and chicken alone. The masked pass is biased here: masked bases score 0, so a nearby repeat-unit indel is absorbed at no cost (chimpanzee, whose site is visibly intact beside a 4-nt repeat-unit deletion, scores m4). The reviewer's variant with wildcards scoring +2 raises 1079 to 6 of 11 (not in the committed script). So the right statement is "a tie-compatible placement exists in the repeat-rich stretch, not established without the motif", neither aligned nor lost. The core is in *all* optimal alignments (not only some) at 553 in every species and at 1413 in every species except dog; at 1079 only in 8 of 11 (not rabbit, cow or chicken).
- A separate check by the reviewer (not in the committed script): of 569 G/C-matched human windows, 10 are conserved in all of mouse, rat, dog, cow, pig, horse, opossum and chicken, and five of those ten are the five seed cores (four of the other five are 1 to 2 nt shifts of a core, so it is about six loci); 100,000 random draws of five windows never matched the observed total. Treated as supporting, unreproduced here.

## 4. Limits

- **Post hoc.** The alignment method was added after the prespecified method failed. It is a labelled secondary, not a replacement, and its probabilities are descriptive.
- **Co-optimality still rewards the motif.** A forced core only needs to tie the optimum, and a conserved core pulls the optimum toward itself. The masked-core pass bounds this for two sites; for the other three it is inconclusive, because it is biased against indels in repeats.
- **The five sites are not independent** (1039 and 1079 are 40 nt apart in one repeat-rich stretch) and **the eleven species are not independent** (shared ancestry). The binomial tails assume independence and are not corrected for eleven comparisons.
- **Orthology is by symbol and organism**, and several records are RefSeq model predictions (`XM_`), not curated. The reviewer found no readthrough or paralogue contamination.
- **Conservation is weak evidence of function.** The miR-29 seed is itself deeply conserved and collagen 3′ UTRs are GC-rich; a conserved match is not a constrained site, and nothing here shows miR-29 represses COL5A1 in any cell type. The #70 report and E320 stand: reference sequence and the workbook support neither direction of the COL5A2-over-COL5A1 asymmetry.
- **What would settle it:** Ensembl, UCSC or TargetScan access (positional multi-species alignment, phastCons, TargetScan conserved-site calls) and a model-free comparison of the 5′ and 3′ halves of the UTR.

## 5. Change required in the #70 report

Two edits, to apply when appropriate on that report (it is merged on `main`): in the "Not assessed" sentence, remove "conservation across species", and add after next-step 2 the clause "(done in #193: the core of the 6mer at 553 and the 8mer at 1413 has a co-optimal placement at the human position in every species' longest record that reaches it, to chicken, and stays optimal with the motif masked (11 of 11 and 9 of 10); the other three have a placement that is not established without the motif; the prespecified gapless method was too insensitive to be read as non-conservation)".

## 6. Registers

Source row S563; evidence rows E321 to E323; decision D119.
