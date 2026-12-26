# Issue 205 — What the terms of each source say about the scan's derived data

**Date:** 2026-12-26. **Status:** a reading of public statements by a non-lawyer, not legal advice.
It records what each source says, where it is silent, and what follows for the private dataset
`lurifaxel/eds`. It does **not** establish that redistribution is permitted.

The pages were read through a fetch tool that returns stored copies, several of them undated, so each
should be reconfirmed on the live page before anyone relies on it publicly.

## What each source says

| source | what it says (S-id) | what it does not say |
|---|---|---|
| **Ensembl** reference sequence and exon annotation | Imposes "no restrictions on access to, or use of, the data provided"; warns that some included data may carry third-party constraints the user must identify (S631). EMBL-EBI's general statement is that its terms add no restriction beyond the data owner's (S631). | Nothing on attribution or redistribution. |
| **ClinVar** records | NCBI "places no restrictions on the use or distribution" of molecular data, but **submitters may claim copyright or other rights** in data they provided, and NCBI "cannot provide comment or unrestricted permission" on their use, copying or distribution (S628). ClinVar asks for attribution as a data source and citation of a ClinVar publication (S629). A service redistributing NCBI data must make NCBI's disclaimer evident to users (S628). | Nothing on redistribution rights; nothing that settles individual submitters' claims. |
| **SpliceAI** models and scores | Trained models are CC BY NC 4.0 "for academic and non-commercial use", other use needs a commercial licence from Illumina; precomputed scores are "free for academic and not-for-profit use"; source code is PolyForm Strict 1.0.0 (S630). | Nothing on redistributing scores that a user computes with the models. The installed package's metadata says GPLv3, which conflicts with the README; the models are what matter here and the package metadata does not override the README's statement about them. |

## What follows

1. **Non-commercial use is the safe ceiling.** The SpliceAI terms are the binding constraint. Treat
   every score in the dataset as carrying academic and non-commercial use only, until Illumina says
   otherwise. That rules out any commercial use of the dataset and any licence that permits it.
2. **No source licence lets the dataset carry CC BY 4.0, or any other blanket open licence.** The
   scores are derived from models under a non-commercial licence, and ClinVar submitters may hold
   rights NCBI cannot waive. The dataset card's `license: other` with no assertion is the correct
   position.
3. **Whether the derived scores may be redistributed at all is unresolved by the sources.** The
   SpliceAI README is silent. Resolving it needs a reply from Illumina, which this project has not
   sought and should not seek without the owner's decision, since that is outreach.
4. **Attribution is owed in any case:** ClinVar as the data source with a ClinVar citation, the NCBI
   disclaimer, Ensembl as the source of the sequence and annotation, and SpliceAI with its citation.
5. **Nothing here permits publication, and nothing changes the dataset's visibility.** It stays
   private. The terms above would have to be reconfirmed on the live pages and the Illumina question
   settled before any change.

## Open

- Redistribution of locally computed SpliceAI scores: unaddressed by the README; unresolved.
- The package-metadata (GPLv3) versus README (PolyForm Strict, CC BY NC) discrepancy: unresolved.
- Individual ClinVar submitters' rights over the records in `clinvar_col5a1.jsonl`: not assessed.
