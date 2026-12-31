# COL5A1 exon 64 coverage gate

Companion audit to [#228](issue-228-coverage.md). These analyses share sources and do not constitute independent replication.

## Scope relative to E340

This local screen checks the alternative exon 64 itself. Its downstream junction skips the E340 cassette.
The four boundary coordinates in the companion script do not cover the full cassette.
Use the [main audit](issue-228-coverage.md#target-identity) for cassette entry, exit, both skipping paths and the controlling replicate threshold.
The following local threshold applied only to the alternative exon screen. Neither analysis estimated flux.

## Prespecified decision

P2, T04. Determine whether GSE289489 supports a replicate-resolved exon 64 NMD comparison.
Use GRCh38 ENST00000371820.5 exon 64, chr9:134830108-134830176, positive strand.
This is the alternative exon in #205, distinct from the MANE exon at the same ordinal position.
Confirm the versioned neighboring exon junctions before extracting counts.

Require uniquely assignable inclusion and skipping junction evidence or equivalent full-length isoform evidence.
For a descriptive share, require at least ten informative independent fragments per replicate in all three samples per condition.
For kinetics, also require a compatible labeled/unlabeled model with isoform identifiability and uncertainty.
A low count or missing format is a coverage limitation, not evidence of absent splicing.
Stop before effect estimation if the gate fails or the required alignment exceeds the bounded resource scope.
No raw-read alignment is authorized in this pass.

## Reference mapping

[Ensembl lookup](https://rest.ensembl.org/lookup/id/ENST00000371820?expand=1;content-type=application/json) returned version 5 on GRCh38.
The flanking exons span chr9:134825792-134825904 and chr9:134834971-134835204.
The target spans chr9:134830108-134830176. Coordinates are one-based and inclusive.
The inclusion boundaries connect 134825904 to 134830108 and 134830176 to 134834971.
A direct skip connects 134825904 to 134834971.
Check the alternate MANE path separately when assigning reads.

## Verified inputs and outcome

[GSE289489](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE289489) contains three labelled HEK-293 samples per condition.
It also lists one unlabeled short-read and one Iso-seq sample per condition.
The latter do not supply three independent replicates.
The GEO archive lists position tracks and raw sequencing access, not a ready target junction count matrix.
The listed archive is 18.5 GB. No raw reads were aligned.

The [final paper](https://doi.org/10.1186/s13059-026-04204-w) is CC BY 4.0.
Its [supplement](https://static-content.springer.com/esm/art%3A10.1186%2Fs13059-026-04204-w/MediaObjects/13059_2026_4204_MOESM2_ESM.xlsx) was checked locally.
The 80,104,100-byte workbook has SHA256 bad2b89cd9a722006dc4a5662b0e3231ed01be01ee79fef060386ce48963cda7.
The final paper is indexed as PMID 42458539. The issue's PMID 40161772 identifies the earlier preprint.

Table S2A reports one COL5A1 transcript row, ENST00000371817.
Table S2B reports NM_000093.5. Neither establishes the target ENST00000371820 path.
Tables S2C and S2D contain no matching COL5A1 rows.
The S6B junction-level table contains no COL5A1 row or target-boundary match within two bases.
The boundary screen covers the neighboring exon ends and starts.
These filtered tables do not establish absence of the exon in the cells.
Group-average TPM and posterior summaries cannot establish informative fragments per replicate.

The target has alternative exon usage, not simply presence versus absence of the gene.
Its inclusion junctions must be distinguished from the MANE alternative and direct skipping.
The published tables do not satisfy the prespecified replicate coverage gate.
No differential effect or degradation rate for the target was estimated.
The remaining requirement is replicate-resolved, uniquely assigned junction or isoform evidence.
Any supported estimate would concern HEK-293 only.

## Reproduction and limits

Download the linked supplement into ignored data/geo/GSE289489/.
Run python3 scripts/issue228_coverage.py INPUT OUTPUT with paths under ignored data.
The script verifies the checksum and scans the published isoform and junction sheets.
Its boundary screen is coordinate-based and deliberately broader than a junction identity test.
The output is a local audit, not a replicate-level count matrix.
No raw alignment, patient inference or fallback analysis was performed.

Sources S667, S668, S669 and S682 support E399.
Independent AI review reproduced the workbook scan and verified the versioned coordinates.
The stop decision is supported. Qualified human review remains necessary for translational use.
