# Public repurposing data assessment

**Issue:** [#63](https://github.com/lurifaxel/eds/issues/63)  
**Track:** T02  
**Access date:** 2026-12-03  
**Status:** Bounded feasibility assessment; independent critical review complete

## Question and decision

Can public Every Cure MATRIX or Open Targets data support inspectable drug-repurposing analysis for classical EDS (cEDS), especially COL5A1 haploinsufficiency?

The inspected public Every Cure releases expose disease and drug lists, plus an integrated knowledge graph. The documented release list does not expose MATRIX drug-disease prediction scores. Its disease list contains generic cEDS and COL5A1- and COL5A2-linked records. This establishes disease-term coverage, not scored treatment predictions.

Open Targets returns direct target-disease associations for COL5A1 and COL5A2 under the generic cEDS term. Its drug-and-clinical-candidate query returns zero linked candidates. These records support disease-gene context only. They do not rank treatment candidates or distinguish COL5A1 haploinsufficiency from COL5A2 or dominant-negative subtypes.

No drug shortlist or candidate ranking is justified. Further T02 analysis of these resources should wait for a public scored output or a specific, inspectable graph relationship with evidence suitable for verification.

## Every Cure MATRIX public releases

The official release documentation lists four products: `kg-nodes`, `kg-edges`, `drug-list`, and `disease-list` [S7, S144]. The public data page describes the knowledge graph as integrated from RTX-KG2 and ROBOKOP. It lists graph entities and relationships, not MATRIX drug-disease prediction scores. This is a statement about the enumerated public release products, not a claim that scores do not exist in private or other MATRIX environments.

The `everycure/disease-list` Parquet release contains 23.2 thousand rows and is tagged CC-BY-4.0. Its dataset card describes MONDO-derived terms with repurposing-related features [S144]. Retrieved dataset revision: `c302a048c4018c94c855635a14849ca4a848e95f`. Downloaded Parquet size was 6,201,198 bytes; SHA-256 was `55c20e9f411d0d78cd50800e6f38678d8baf3c63b087badf280a52908260a553`.

DuckDB 0.7.1 query:

```sql
SELECT id, name, definition, official_matrix_filter, txgnn,
       is_mondo_subtype, is_orphanet_subtype
FROM read_parquet('/tmp/eds-everycure-disease-list.parquet')
WHERE id IN ('MONDO:0007522', 'MONDO:0019567', 'MONDO:0019568')
ORDER BY id;
```

| MONDO ID | Dataset label | Definition-level interpretation | `official_matrix_filter` |
| --- | --- | --- | --- |
| MONDO:0007522 | Ehlers-Danlos syndrome, classic type | Generic cEDS | true |
| MONDO:0019567 | Ehlers-Danlos syndrome, classic type, 1 | Definition attributes cause to COL5A1 mutation | true |
| MONDO:0019568 | Ehlers-Danlos syndrome, classic type, 2 | Definition attributes cause to COL5A2 mutation | true |

The dataset exposes `official_matrix_filter`, but the public card does not define its semantics. We do not interpret `true` as evidence that prediction scores were generated or released. The gene-attributed disease labels do not establish variant mechanism or haploinsufficiency. Their dataset flags do not classify them as MONDO or Orphanet subtypes.

The `everycure/kg-edges` page describes 77,170,363 records and KGX-style relationships. Its current revision is `4b6fd25467fcb4499058024cc9da80514db8dd31`, versioned as Every Cure KG v0.15.0 plus ARPA 5.5 proteomics edges [S145]. The repository is tagged with a custom license. Every Cure documentation states CC-BY-4.0 for its integration work, while upstream source terms remain applicable [S7]. Each contributing edge would require provenance and license review before reuse.

We did not download the approximately 2 GB compressed edge dataset. The Hugging Face viewer reported its index was loading; an exact `MONDO:0007522` filter timed out. We therefore cannot report whether specific cEDS or COL5A1 edges exist in that graph. This is an access and resource limitation, not a negative biological result.

## Open Targets query

The documented GraphQL endpoint was queried on 2026-12-03 [S146, S147]. Disease search identified `MONDO_0007522`, “Ehlers-Danlos syndrome, classic type.” The following direct-only query returned 305 associated targets. The two listed target scores were the retrieved COL5A1 and COL5A2 rows.

```graphql
query {
  disease(efoId: "MONDO_0007522") {
    id
    name
    associatedTargets(
      page: {index: 0, size: 1000}
      enableIndirect: false
    ) {
      count
      rows { score target { id approvedSymbol } }
    }
    drugAndClinicalCandidates { count rows { drug { id name } } }
  }
}
```

| Target | Ensembl ID | Direct association score |
| --- | --- | ---: |
| COL5A1 | ENSG00000130635 | 0.7584286590 |
| COL5A2 | ENSG00000204262 | 0.7465896508 |

The combined `drugAndClinicalCandidates` count was zero. Open Targets describes this disease widget as a clinical-indication view of drugs with disease evidence [S149]. A zero result means no candidate was returned by this field for the queried disease term. It does not mean cEDS has no symptomatic care, experimental treatments, or drugs with indirect relevance.

Evidence queries returned 208 cEDS-linked records for COL5A1 and 61 for COL5A2. The API returns 25 evidence rows by default. In those rows, the largest represented sources were EVA, Orphanet, ClinGen, Genomics England, and Gene2Phenotype; the COL5A2 preview also included one IMPC animal-model record. The evidence counts and source previews aggregate evidence under the generic cEDS term. They do not resolve variant class or prove that each record concerns COL5A1 haploinsufficiency. Exact evidence identifiers and source-specific details should be reviewed before any mechanistic inference.

Open Targets describes association scores as heuristic summaries of aggregated evidence. It cautions that scores are not confidence scores and can include predictive sources [S148]. These values are not drug efficacy estimates or therapeutic rankings. The generic disease node also combines molecular subtypes.

## Reproducibility and provenance

- Every Cure disease-list file was downloaded from the public Hugging Face Parquet endpoint and queried locally with DuckDB 0.7.1.
- The raw Parquet is not committed. Its revision, byte size, checksum, SQL, and returned records are preserved above.
- Every Cure KG metadata were queried from its public Hugging Face dataset page and API. No KG edges were downloaded or analyzed.
- Open Targets queries used the documented GraphQL endpoint. The exact disease query is preserved above; target-specific evidence counts used `target(ensemblId: ...){ evidences(efoIds:["MONDO_0007522"]){count rows{id datasourceId datatypeId score}}}`.
- Open Targets is a live quarterly updated platform. Results may change; rerun queries before reuse.
- Source licensing and upstream provenance need rechecking before redistributing any derived graph data. This report does not include raw external data.

## Feasibility and next actions

These resources can support disease-term lookup, target context, and graph-based hypothesis generation. The accessible records do not currently provide a transparent cEDS-specific treatment score suitable for candidate prioritization. They also do not encode the distinction between COL5A1 haploinsufficiency and dominant-negative variants at the disease-node level.

Do not expand this task into a full 77-million-edge download without a specific query and a feasible source-filtered access route. Reopen if Every Cure publishes inspectable drug-disease scores, the graph viewer supports efficient exact filtering, or a candidate relationship with traceable primary evidence is identified. Any future drug hypothesis requires cEDS-relevant cell context, direct target engagement, functional matrix endpoints, contrary evidence review, and safety assessment.

No experiment, patient contact, or treatment recommendation was made. Independent critical review found no material error and prompted the clarifications recorded above. Qualified specialist review remains pending before experimental or clinical interpretation.
