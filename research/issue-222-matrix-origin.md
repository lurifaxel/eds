# Matrix source evidence in mouse abdominal repair

## Decision

[Issue #222](https://github.com/lurifaxel/eds/issues/222) follows D145.
The published tables identify both collagen V gene groups provisionally.
The peritoneal Mascot export contains candidate modified assignments at the original site.
This audit found no mapped tagged assignment at the distant wound for either target.
It cannot establish that either chain was transferred or absent from the wound.
Keep source-specific transfer and native assembly unresolved.

## Evidence and contrasts

| Material | Verified observation | Limitation |
| --- | --- | --- |
| [Study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8986538/) | Mouse liver, peritoneum and cecum matrix was locally labeled. Original sites and distant wounds were sampled at 24 hours. | General matrix labeling does not identify a particular chain. |
| [Supplementary Tables 2–4](https://pmc-oa-opendata.s3.amazonaws.com/PMC8986538.1/41590_2022_1166_MOESM14_ESM.xlsx) | Both gene symbols occur in all three organ tables. Peritoneal Col5a1 has one accession. Col5a2 has a grouped assignment. | Counts and abundance columns do not establish which peptides carry the source label. |
| [PRIDE design](https://www.ebi.ac.uk/pride/archive/projects/PXD031766) | The community SDRF has 27 rows. Peritoneum has six original and three distant entries. | The table has six columns per peritoneal condition. Three distant columns lack an SDRF match. Individual animal identifiers and sex are unavailable. |
| [Peritoneal Mascot export](https://ftp.pride.ebi.ac.uk/pride/data/archive/2022/05/PXD031766/FIA13057_perit_SwissMouse_perc_CAMthio_oxP_2mc_F075978.xml) | Rank-one matches marked unique by Mascot include candidate CAMthiopropanoyl assignments for both targets at the mapped original site. | No mapped distant match with this modification was found in the inspected assignments. Original search FASTA and independent spectrum review remain unavailable. |

The paper describes affinity capture of labeled matrix proteins before proteomics.
The [Unimod entry](https://www.unimod.org/modifications_view.php?editid1=293) describes CAMthiopropanoyl as compatible with reduced NHS-SS-biotin or DSP.
This makes the modification relevant to the label question, with specificity still requiring controls.
[Mascot's export documentation](https://www.matrixscience.com/help/csv_headers.html) defines uniqueness relative to its hit or family rules.
It does not establish independent sequence specificity against the complete original database.

## Peritoneal target audit

| Target | Table assignment | Mapped tagged rank-one matches | Interpretation |
| --- | --- | --- | --- |
| Col5a1 | O88207 | Five matches, four distinct sequences at the original site | Candidate source-label assignments only |
| Col5a2 | Q3U962 and Q63870 group | Eleven matches, three distinct sequences for Q3U962 at the original site | Group ambiguity remains. No tagged match for Q63870 was found. |

These are unfiltered candidate assignments, not independent animals or validated spectra.
The audit filters rank and Mascot uniqueness only.
It does not verify Percolator thresholds, subset false discovery rates or modification localization.
The candidate counts cannot inherit the publication-wide error estimate.
The Mascot export names a spiked mouse SwissProt database.
The PRIDE protocol reports an average decoy-based false discovery estimate below one percent.
That estimate does not establish the error rate of these tagged target subsets.
The supplement's q values accompany the nested ANOVA comparison.
They are not peptide identification false discovery rates.

The supplement repeats sample columns for normalized abundance, raw abundance and spectral counts.
These are different representations of the same files.
The script counts spectral columns only.
The SDRF and table disagree on coverage for peritoneum and liver.
Replicate numbers alone do not establish animal pairing.

## Stop and smallest missing evidence

The source-site assignments are compatible with labeled chain material.
That interpretation remains hypothetical pending identification and localization review.
They do not demonstrate chain-specific transfer to the wound.
A negative tagged match may reflect sensitivity, labeling coverage or incomplete mapping.
The inspected design does not establish a matched unlabeled capture control or recovery for each target.

Reopen transfer attribution only with mapped wound evidence carrying the source label on a confidently assigned chain peptide.
It also needs matched no-label controls, recovery checks and verification against the actual search FASTA.
Resolve sample mapping and independent animals before any quantitative contrast.
Label leakage and nonspecific capture remain alternative explanations.
Chain identification cannot establish intact collagen V assembly or function.
No human cEDS or treatment conclusion follows.

## Reproduction

Public article and supplement are CC BY. PRIDE lists the dataset as CC0.
The [PMC metadata](https://pmc-oa-opendata.s3.amazonaws.com/metadata/PMC8986538.1.json) identifies the supplement and its MD5.
The supplement MD5 matched that metadata.
Raw files and sample-level outputs stay under ignored `data/issue-222-matrix/`.

Download the supplement from the link above.
Download the [SDRF](https://ftp.pride.ebi.ac.uk/pride/data/archive/2022/05/PXD031766/PXD031766_community_annotated.sdrf.tsv) and the Mascot export linked in the table.
The FTP host over HTTPS was intermittently unavailable during acquisition.
The recorded SHA-256 values are:

- Supplement: `f83fa8f1db83630096639bf1e61123bef4388ffbb434b0eb266f42fb7697e543`
- SDRF: `6671889ed541c47785e68b7daf9641117c0ba4f4ece82f6305901dc6c4966a3d`
- Mascot XML: `f8c5568c5b7454f7da72f41bd7adc914f82f984a801507ac31481a419ed5af9c`

```sh
python3 scripts/audit_pxd031766.py \
  data/issue-222-matrix/supplement.xlsx \
  data/issue-222-matrix/design.tsv \
  data/issue-222-matrix/peritoneum.xml
python3 -m unittest discover -s tests -p test_audit_pxd031766.py
```

The script maps Mascot titles through unique instrument prefixes in the SDRF.
Unmatched prefixes remain unmapped.
The output contains aggregate counts and hashes, without sequences or sample values.

## Independent review

Independent AI review reproduced the hashes, candidate counts and focused tests.
The reviewer identified the missing subset confidence and localization checks.
The report retains those limitations. No biological absence or transfer is established.
