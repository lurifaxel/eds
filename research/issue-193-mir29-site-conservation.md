# COL5A1 3′ UTR miR-29 sites: presence in orthologous mammalian 3′ UTRs

Issue [#193](https://github.com/lurifaxel/eds/issues/193). Started 2026-12-21. **Provisional, unreviewed.** Standalone companion to the unmerged #70 seed-site report (branch `research/issue-70-mir29-seed-sites`, not touched).

## 0. Prespecification (written and committed before any search or fetch of an orthologue record)

Recorded 2026-12-21 04:5x UTC, before any `esearch` for a non-human organism was run in this task.

**Species list (11 species including human, 10 queried):** *Pan troglodytes* (chimpanzee), *Macaca mulatta* (rhesus macaque), *Mus musculus* (mouse), *Rattus norvegicus* (rat), *Oryctolagus cuniculus* (rabbit), *Canis lupus familiaris* (dog), *Bos taurus* (cow), *Sus scrofa* (pig), *Equus caballus* (horse), *Monodelphis domestica* (opossum, outgroup), *Gallus gallus* (chicken, outgroup).

**Rule:** one or more species per major tier of divergence from human, taking well-annotated reference genomes with RefSeq annotation: (1) other primates (two, ape and Old World monkey); (2) other Euarchontoglires (mouse, rat, rabbit); (3) Laurasiatheria (dog, cow, pig, horse); (4) a marsupial (opossum) as the therian outgroup; (5) a bird (chicken) as the amniote outgroup. Depth tiers used in reporting: *primate*, *euarchontoglire*, *eutherian* (any Laurasiatheria), *therian* (opossum), *amniote* (chicken). The list is fixed; a species with no usable RefSeq mRNA is reported as absent, not replaced.

**Query shape:** `<symbol>[gene] AND "<Organism>"[orgn] AND srcdb_refseq[prop]`, `db=nuccore`, symbol `COL5A1` (Entrez gene field is case-insensitive, so this also matches mouse and rat `Col5a1`). **Record filter, fixed in advance:** keep only accessions beginning `NM_` or `XM_` (RefSeq mRNA, curated or model); drop genomic (`NC_`, `NG_`), `NR_`/`XR_` non-coding and anything else. Both curated and predicted records are kept but labelled separately. **Partition:** by the record's own simple `CDS a..b` feature; 3′ UTR = sequence after `b`. **Scanner:** `scan_seed_sites` from `scripts/analyze_col5a1_mir29_sites.py` (8mer, 7mer-m8, 7mer-A1, 6mer), reused unchanged. A record without a simple CDS feature is reported as unparsed, never guessed.

**Pre-set definition of "present":** a site is *present* in an orthologous record if the human site's seed core (`GGTGCT`, 6 nt, the shared core of every class) occurs in that record's 3′ UTR within the pre-set window below and the record's scanner class is reported alongside; *class retained* if the class equals the human class. Presence is **not positional alignment**: it is a count of seed matches in the whole orthologous UTR. To pair a human site to an orthologue match I use local sequence context (the 30 nt flanking the human site, 15 each side, matched with ≤ 20% mismatches by a gapless sliding comparison over the orthologue UTR); a seed match without matching flank is reported as *seed match elsewhere, flank not recognised*. These definitions were fixed before any orthologue UTR was looked at.

**Orthology** is asserted by gene symbol and organism only. It is **not** established by sequence alignment, synteny or an orthology database, because both such sources were closed on 2026-12-21 (see §5).
