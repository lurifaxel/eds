# Does GSE289489 resolve the COL5A1 cassette pathway?

[T04 #228](https://github.com/lurifaxel/eds/issues/228), 2026-12-30. Provisional audit pending further model checks and independent review.

## Decision boundary

After #226 the independent Codex research lead prioritized the E340 measurement gap. [Prespecified gate](https://github.com/lurifaxel/eds/issues/228#issuecomment-8230832214): require compatible coordinates and units, at least 20 informative spliced reads in each of at least two replicates per arm for a direct junction contrast, and evidence distinguishing cassette entry from completed inclusion. A measured change could motivate a separate fibroblast evidence question. Missing coverage cannot resolve flux. A detectable gene or an annotated alternative transcript alone is insufficient.

## Target identity

GRCh38, chr9, plus strand. The [Ensembl alternative transcript](https://rest.ensembl.org/lookup/id/ENST00000371820?expand=1;content-type=application/json) ENST00000371820.5 exon 64 ends at 134830176 and its next exon begins at 134834971. That path skips the E340 cassette. [ENST00000371817.8](https://rest.ensembl.org/lookup/id/ENST00000371817?expand=1;content-type=application/json) instead ends exon 64 at 134830044. [ENST00000465877.1](https://rest.ensembl.org/lookup/id/ENST00000465877?expand=1;content-type=application/json) shares the entry boundary but ends within the region. Thus assigning all alternative transcript abundance or all entry reads to completed inclusion would misclassify the event.

Use the [existing E340 conventions](../scripts/measure_col5a1_cassette_inclusion.py) for intron bases, inclusive. Entry 134830177–134832741, exit 134832892–134834970 and skips 134830177–134834970 or 134830045–134834970. Current annotations check coordinates, not equality across annotation releases.

## Public deposit and publication

- [GSE289489](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE289489), updated 2026-05-18, lists three TimeLapse replicates per arm plus one unlabeled short-read and one Iso-seq library per arm in HEK-293. These are not independent sets of six biological replicates per arm. GEO lists PMID 40161772. The final [Genome Biology article](https://doi.org/10.1186/s13059-026-04204-w) is indexed as [PMID 42458539](https://europepmc.org/article/MED/42458539) and names this accession. Use the DOI for the final paper.
- [GEO archive](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE289nnn/GSE289489/suppl/GSE289489_RAW.tar): all 96 member names match the sample manifest. These are TDF coverage tracks by strand and conversion bin across eight short-read libraries, despite the bedgraph wording. Neither direct junction counts nor replicate isoform tables are in the TAR. No long-read supplementary file was listed per GSM. Coverage across a region does not establish read pairing across a splice. No full archive download.
- [Mabin et al. Additional file 2](https://static-content.springer.com/esm/art%3A10.1186%2Fs13059-026-04204-w/MediaObjects/13059_2026_4204_MOESM2_ESM.xlsx) contains processed estimates outside GEO. Table S2A reports ENST00000371817 (mean 1.14 versus 1.0475 TPM in DMSO versus SMG1i), S2B reports NM_000093.5. Neither provides the requested event. No COL5A1 rows identified by symbol or ENSG00000130635 in S2C/D. S6B has 252,555 data rows. Neither identifier nor any target boundary within two bases appeared in its worksheet scan. Filtered table absence cannot establish biological absence or lack of raw reads.
