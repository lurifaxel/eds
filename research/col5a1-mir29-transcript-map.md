# COL5A1 transcript architecture and candidate miR-29 sites

Issue [#75](https://github.com/lurifaxel/eds/issues/75). Analysis completed 2026-12-03. Findings remain provisional pending qualified human review.

## Question and conclusion

Do annotated COL5A1 transcripts contain canonical miR-29 seed matches, and can public skin data establish whether relevant fibroblasts use those transcript ends?

Ensembl release 108 (GENCODE 42, GRCh38) has two translated COL5A1 transcripts with identical 2,540-nucleotide 3′ UTRs. A reproducible scan finds five canonical seed matches in both transcripts: one 6mer, two 7mer-m8 sites, and two 8mer sites. Ensembl release 116 retains these long-UTR architectures and adds a translated 99-nucleotide-UTR transcript with no canonical match.

PolyASite v3.0 contains eight inferred candidate cleavage positions with positive skin mean RPM within the two release-108 long UTRs. These representative positions span the first seed match through the distal UTR. One position precedes every match. Two distal positions occur after all five matches. The other five positions preserve between one and three matches.

This establishes sequence-level opportunity in annotated long isoforms and identifies candidate skin cleavage positions. It does not establish that matching transcript isoforms use particular PASs. It does not establish fibroblast-specific use, cEDS transcript abundance, endogenous binding, allele-selective regulation, or functional collagen V rescue. Hypothesis H8 remains untested.

## Methods and provenance

The acquisition script queried Ensembl release 108 and the current Ensembl REST service. The responses identified releases 108 and 116, respectively. GENCODE release history maps release 108 to GENCODE 42. The archived and current transcript records both use GRCh38.

For translated transcripts, the script retrieved cDNA, CDS, exon coordinates, and gene strand. It located the CDS uniquely within cDNA. It defined the 3′ UTR as sequence after the CDS. It retained the CDS start offset when mapping transcript positions to genomic coordinates. Nontranslated and retained-intron models were counted but not scanned for protein-coding 3′ UTR sites.

The mature hsa-miR-29a/b/c-3p sequences share seed positions 2–8, `AGCACCA`. TargetScan's canonical definitions yield target-oriented patterns: 7mer-m8 `TGGTGCT`, 7mer-A1 `GGTGCTA`, 8mer `TGGTGCTA`, and 6mer `GGTGCT`. The scanner suppresses weaker fully overlapping sites and records 1-based UTR and GRCh38 coordinates.

The PolyASite human v3.0 tissue TSV was downloaded from the GENCODE 42 atlas. The compressed file contained 726,308,910 bytes and had SHA-256 `366dc2acb97b127c473ebafd81bd5391aecad5550a3e3145abf37d3dbfff61e6`. The script retained skin-RPM-positive entries assigned to COL5A1 or COL5A2 and mapped representative genomic cleavage positions onto release-108 translated UTRs.

The complete atlas was processed locally and was not committed. The source does not state a separate data-file license on its atlas page. The derived transcript map, source URLs, response hashes, atlas hash, and metadata checksum are committed. Confirm licensing before broader redistribution.

Run this command to reproduce the acquisition and scan:

```sh
python3 scripts/analyze_col5a1_mir29_sites.py \
  --polyasite-atlas /path/to/atlas.clusters.3.0.GRCh38.GENCODE_42.tsv.gz
```

The script writes `research/col5a1-mir29-transcript-map.json`. It records Ensembl, NCBI, and PolyASite metadata response checksums. The analysis uses Python 3.14.5 and standard-library modules only. Unit tests cover motif classification, overlap handling, GenBank parsing, transcript mapping, 5′ UTR offsets, and cleavage-position relationships.

## COL5A1 seed-site map

The following coordinates come from both translated release-108 transcripts, `ENST00000371817.8` and `ENST00000371820.4`. Genomic ranges use 1-based inclusive coordinates on chromosome 9's positive strand.

| Site type | 3′ UTR positions | GRCh38 positions | Target sequence |
| --- | ---: | ---: | --- |
| 6mer | 553–558 | 134842856–134842861 | `GGTGCT` |
| 7mer-m8 | 1039–1045 | 134843342–134843348 | `TGGTGCT` |
| 8mer | 1079–1086 | 134843382–134843389 | `TGGTGCTA` |
| 8mer | 1413–1420 | 134843716–134843723 | `TGGTGCTA` |
| 7mer-m8 | 1794–1800 | 134844097–134844103 | `TGGTGCT` |

These are sequence matches, not direct binding observations. A seed match alone does not establish target-site accessibility, repression, or functional effect.

## RefSeq crosswalk

The NCBI Gene record cross-references reviewed RefSeq transcript variant 1, `NM_000093.5`, to Ensembl `ENST00000371817.8`. It cross-references variant 2, `NM_001278074.1`, to `ENST00000371820.5`. Direct NCBI GenBank sequence retrieval and CDS-feature parsing found the same five canonical site positions in both RefSeq 3′ UTRs.

| RefSeq accession | Ensembl cross-reference | CDS coordinates, 1-based | 3′ UTR length | Site positions and types |
| --- | --- | ---: | ---: | --- |
| `NM_000093.5` | `ENST00000371817.8` | 386–5902 | 2540 | Same five release-108 sites |
| `NM_001278074.1` | `ENST00000371820.5` | 384–5900 | 2555 | Same five release-108 sites |

The second RefSeq UTR is 15 nucleotides longer than the corresponding release-108 Ensembl model, and their sequence hashes differ. NCBI notes that independently maintained RefSeq versions can differ from genome-annotation-cycle versions. This illustrates annotation-version sensitivity at transcript ends. It does not alter the five shared motif positions, but it affects precise UTR sequence, length, and PAS correspondence.

## PolyASite skin context

The eight PolyASite rows have annotation `TE` (terminal exon) and positive skin mean RPM. Values are tissue aggregates, not transcript fractions or per-cell measurements.

| Representative GRCh38 position | UTR position | Skin mean RPM | Stringency level | Complete motifs retained at cleavage |
| ---: | ---: | ---: | ---: | --- |
| 134842774 | 471 | 0.0062 | 39 | None |
| 134842873 | 570 | 0.2088 | 98 | 6mer |
| 134842908 | 605 | 0.8147 | 98 | 6mer |
| 134843356 | 1053 | 0.0414 | 47 | 6mer; first 7mer-m8 |
| 134843665 | 1362 | 0.7484 | 98 | First three sites |
| 134843708 | 1405 | 0.0146 | 69 | First three sites |
| 134844547 | 2244 | 2.3213 | 98 | All five sites |
| 134844842 | 2539 | 0.4432 | 98 | All five sites |

The release-108 transcript annotations map each position to both long COL5A1 transcripts. This positional overlap does not establish that the annotated transcripts use those PASs. The PolyASite sample metadata contain 62 skin rows and 31 unique sample labels, all associated with the AgingSkinAtlas project. The selected-cell-type field is blank in every skin row. Therefore, these records cannot show that dermal fibroblasts use any particular cleavage site.

PolyASite v3.0 is a catalog inferred from 10X single-cell RNA-sequencing data from healthy tissues. Its authors and documentation warn that 3′-end inference has technical limits. The atlas reports mean tissue RPM and motif-based stringency. The stringency value is not an individual-site probability. At a 95 stringency filter, five of these eight candidate positions remain, and none precedes all five seed matches. These measures do not establish cEDS relevance, cell-level usage, or the percentage of COL5A1 transcripts ending at each site.

COL5A2 was included as a comparator. Its annotated transcripts also contain miR-29 seed matches, and the atlas has 11 skin-supported PASs mapped to two release-108 translated UTRs. This does not validate COL5A2 target activity or imply equivalent regulation between the genes.

## Evidence reconciliation

The corrected human COL5A1 3′ UTR reporter study reported miR-29b-responsive, seed-dependent reporter activity in HEK293T cells. It supports a sequence-dependent reporter result, not endogenous fibroblast-site occupancy or cEDS rescue. The construct sequence was not independently mapped to the transcript models in this analysis. See registered source S50 and evidence E37.

The probe-dependent fibroblast CLIP study used an introduced miR-29-family probe. Its accessible article and supplement do not provide the fibroblast gene list or mapped binding regions. COL5A1 and COL5A2 membership therefore remains unresolved. The awaited data in #70 could establish whether either gene appeared in the probe-dependent target list. They could clarify enrichment relative to controls. Mapped regions could show overlaps with annotated transcripts or candidate canonical sites. The experiment cannot establish endogenous miRNA occupancy or cEDS-specific regulation. It used an introduced probe in healthy neonatal fibroblasts. Existing keratinocyte and fibroblast expression contrasts do not establish site occupancy or functional collagen rescue.

Conservation was not independently calculated in this investigation. The canonical sites reported here should not be described as conserved on the strength of this investigation; a later, post-hoc cross-species analysis is in [issue-193-mir29-site-conservation.md](issue-193-mir29-site-conservation.md) (#193, D119). TargetScan's release-8 prediction page was blocked by its bot challenge during this session, so no release-specific TargetScan prediction or conservation score is claimed.

## Uncertainty and decision criteria

The short release-116 UTR model may not be expressed. Conversely, the long UTRs and tissue PASs do not establish fibroblast isoform abundance. The 10X skin metadata do not resolve cEDS genotype, dermal fibroblast identity, or allele-specific transcript ends. Cross-species site conservation, endogenous AGO occupancy, miRNA abundance, and collagen protein measurement were not assessed here.

H8 can advance only after relevant human fibroblast transcript ends are established and endogenous site engagement is demonstrated. Any subsequent functional test must distinguish RNA abundance from assembled secreted collagen V and matrix function. Site-specific evidence should also be evaluated against broad miR-29 effects and appropriate negative controls.

Suspend the site-blocker rationale if relevant fibroblasts primarily use UTRs lacking the proposed site. Also suspend it if adequate assays fail to detect endogenous site engagement. A nonfunctional result despite verified engagement would falsify the current functional hypothesis. This requires sensitive collagen and matrix endpoints.

The next evidence step is the authorized fibroblast CLIP dataset or target list requested in blocked issue #70. This analysis does not duplicate that access request. If those data remain unavailable, prioritize a RefSeq/TargetScan crosswalk and public fibroblast 3′-end sequencing with cell and genotype metadata. Do not select or recommend an oligonucleotide from these sequence predictions alone.

## Sources

- [Ensembl release history](https://www.gencodegenes.org/human/releases.html), checked 2026-12-03. Registered as S209.
- [Ensembl REST sequence documentation](https://rest.ensembl.org/documentation/info/sequence_id), checked 2026-12-03. Registered as S210.
- [PolyASite v3.0 atlas](https://polyasite.unibas.ch/atlas_sc), checked 2026-12-03. Registered as S211.
- [PolyASite sample metadata](https://polyasite.unibas.ch/samples_sc) and its [primary publication](https://pubmed.ncbi.nlm.nih.gov/39530237/), checked 2026-12-03. Registered as S212–S213.
- [miRBase mature sequences](https://mirbase.org/download/CURRENT/mature.fa), checked 2026-12-03. Registered as S214.
- [TargetScan canonical site definitions](https://www.targetscan.org/faqs.Release_7.html), checked 2026-12-03. Registered as S215.
- [NCBI Gene COL5A1](https://www.ncbi.nlm.nih.gov/gene/1289), checked 2026-12-03. Registered as S216.
- [RefSeq variant 1](https://www.ncbi.nlm.nih.gov/nuccore/NM_000093.5) and [variant 2](https://www.ncbi.nlm.nih.gov/nuccore/NM_001278074.1). Checked 2026-12-03. Registered as S217–S218.
- Existing [COL5A1 reporter source S50](https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2022.837581/full) and [fibroblast CLIP assessment](mir29-clip-assessment.md).

## Independent critical review

The configured independent AI reviewer checked seed orientation, transcript offsets, genomic coordinates, PAS retention counts, and the evidence limits. It confirmed the six targeted tests passed. On follow-up, it independently retrieved both NCBI GenBank records and reproduced their CDS ranges, UTR lengths, and UTR sequence hashes. It could not verify NCBI Gene's Ensembl cross-references because NCBI returned a CAPTCHA. It did not rerun the PolyASite atlas, rehash the 726 MB file, refetch Ensembl sequences, inspect the reporter construct, or inspect the CLIP supplement. Its material correction was to report PolyASite stringency values and describe PASs as candidate positions requiring validation. That correction is incorporated above. Qualified human review remains outstanding before experimental or efficacy claims.
