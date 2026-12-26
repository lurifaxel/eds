# GSE130888 peritoneal tissue comparison

## Scope and provenance

[D139](decisions.md#d139-prioritize-tissue-source-verification-for-the-remaining-214-question-2026-12-26) limits this work to the remaining peritoneal question in #214.
The [GEO series](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE130888) describes three hernia surgery tissue donors.
HC rep1 to rep3 are GSM3755693 to GSM3755695.
Short and long term dialysis effluent libraries are separate and excluded.
The study describes three tissue donors and GEO lists three tissue libraries.
No independent donor crosswalk beyond the reported replicate labels was identified.
The tissue source is surgical and cannot establish a healthy population or cEDS reference.
A [published reanalysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC7908046/) labels clusters from this series.
GEO provides matrices, features and barcodes without a verified barcode to published cluster mapping.
Use conservative marker proxies if the checks below pass.
These proxies are exploratory and cannot reproduce the published cell labels.

## Rules before target inspection

Compare detection of COL5A1 and COL5A2 separately in fibroblast and mesothelial proxy cells within each tissue library.
The hypothesis is that both compartments contain detectable transcripts.
A competing explanation is ambient RNA or overlapping cell states.
Failure of positive controls, mapping or sufficient cells makes a library inconclusive.
A zero does not establish biological absence.

Read only the three tissue libraries.
Check matrix dimensions, unique barcodes and gene identifiers, nonnegative integer counts and gene symbols.
Retain cells with at least 200 detected genes and at most 30% mitochondrial counts.
These filters follow the GEO processing description but cannot recreate all original filtering.
Use at least two detected markers from DCN, LUM, COL1A1 and COL1A2 for the fibroblast proxy.
Use at least two detected markers from WT1, MSLN and UPK3B for the mesothelial proxy.
Exclude cells meeting both rules or detecting PTPRC or PECAM1.
These markers are imperfect and the rules may select particular cell states.
The [mesothelial marker study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12667144/) uses WT1, MSLN and UPK3B.
The [fibroblast marker precedent](https://pmc.ncbi.nlm.nih.gov/articles/PMC10460848/) uses DCN, LUM and collagen I genes in another tissue context.

Require at least 20 retained proxy cells per class in each of the three libraries.
Require both targets and RPLP0 and PPIA to be present in the feature list.
Require at least one of RPLP0 or PPIA to be detected in half of each proxy group.
If any requirement fails, report the failure and stop target interpretation.
Report the fraction of cells with a positive count for each target by class and library locally.
Publish only the median and range of library fractions across the three libraries.
Do not treat cells as independent donors or apply a significance test.
A positive median in all three libraries can nominate a compartment for measurement only.
No skin threshold transfers from GTEx across these platforms.
No expression result establishes protein assembly, tissue mechanics, disease or clinical relevance.

## Data handling

The [GEO disclaimer](https://www.ncbi.nlm.nih.gov/geo/info/disclaimer.html) permits public access but gives no blanket rights to redistribute submissions.
No specific restriction was shown in the series or sample metadata.
Keep input files and library-level outputs in ignored local storage.
Publish only the analysis code and nonidentifying summaries.
Record checksums and software versions for reproduction.
