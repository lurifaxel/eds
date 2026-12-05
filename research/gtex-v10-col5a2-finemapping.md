# GTEx V10 COL5A2 fibroblast SuSiE fine-mapping

## Question and prespecified scope

The bounded follow-up in [issue #74](https://github.com/lurifaxel/eds/issues/74) asks whether the GTEx V10 cultured-fibroblast SuSiE summary identifies credible variants for COL5A2 and whether they overlap the previously frozen GTEx/GENCORD lead variants. The only gene queried was GENCODE `ENSG00000204262.14` (`COL5A2`) in `Cells_Cultured_fibroblasts`. This is a population association analysis, not a cEDS or treatment analysis.

## Source and reproducibility

GTEx lists `GTEx_v10_SuSiE_eQTL.tar` as a 166.4 MB fine-mapping archive generated with the TensorQTL implementation of SuSiE. The downloaded archive is 174,469,120 bytes; its MD5 (`fc34e5674b6b3026a432dc6b95693ba3`) matches the official GCS object metadata. Its SHA-256 is `294891d94fa04556963fb67434ca33bf5f92a236d4f05ea208c3d9b4b13f211f`. Only the cultured-fibroblast parquet member was extracted in memory. Raw archive files are excluded from Git.

The targeted parquet has 312,681 rows and fields `phenotype_id`, `gene_name`, `biotype`, `variant_id`, `pip`, `af`, `cs_id`, `cs_size`, `afc`, and `afc_se`. Filtering the exact versioned GENCODE ID produced 44 unique variant rows. Each row declares one `cs_id=1` and `cs_size=44`, consistent with the observed set membership. Variant identifiers use the GTEx `_b38` suffix. The `pip` values are the reported variant posterior inclusion probabilities under SuSiE; their arithmetic sum is retained in the output as a descriptive total, not interpreted as the set's coverage.

Reproduce the extraction with Python 3.13 and the pinned dependency:

```sh
uv run --python 3.13 --with-requirements requirements-gtex-susie.txt \
  python scripts/extract_gtex_v10_col5a2_finemapping.py \
  --archive data/raw/GTEx_v10_SuSiE_eQTL.tar \
  --api-response data/gtex-v10-col5a2-finemapping-api-response.json \
  --gtex-leads data/gencord-gtex-col5a2-leads.json \
  --output data/gtex-v10-col5a2-finemapping.json
```

The script validates the archive MD5, expected parquet schema, unique target variant IDs, and row count against each `cs_size`. The complete 44-row result, source hashes, API cross-check, and lead overlaps are in [`data/gtex-v10-col5a2-finemapping.json`](../data/gtex-v10-col5a2-finemapping.json). The captured API response is [`data/gtex-v10-col5a2-finemapping-api-response.json`](../data/gtex-v10-col5a2-finemapping-api-response.json).

## Results

The archive contains one reported COL5A2 cultured-fibroblast credible set with 44 variants. Its maximum reported PIP is 0.230783, tied by rs72912286 (`chr2_189299811_A_C`) and rs7564429 (`chr2_189301345_A_T`). Neither is individually dominant by PIP in this set. These are candidate regulatory variants under the fine-mapping model, not proven causal variants.

All three previously frozen exact GRCh38 REF/ALT lead variants overlap this set:

| Prior GTEx lead | PIP in the V10 fibroblast set | Interpretation |
| --- | ---: | --- |
| V8 rs62182421, `chr2_189145696_T_C` | 0.004975 | Member with low PIP; absence of high PIP does not refute its association. |
| V10 rs72912286, `chr2_189299811_A_C` | 0.230783 | Tied highest PIP in the set. |
| V11 rs7564429, `chr2_189301345_A_T` | 0.230783 | Tied highest PIP in the set. |

The exact-allele GENCORD comparison found positive nominal betas for these same ALT alleles, but GENCORD COL5A2 gene-level permutation p_beta is 0.0595 and does not meet 0.05. GTEx V10 and V11 are correlated releases sharing WGS data; their top variants may also be linked. This overlap therefore is not independent replication or colocalization.

The documented GTEx fine-mapping API request for the same gene, dataset, and tissue returned HTTP 200 with zero records, while the official V10 archive contains the 44 rows above. The raw response and exact query URL are preserved. The API response is treated as an unresolved API/archive discrepancy, not as evidence that the credible set is absent; the official bulk archive is the analysis source.

## Limits and decision

The credible set narrows the observed population cis signal but does not identify a causal enhancer, promoter, RNA-processing mechanism, allele-specific effect, or a mechanism in COL5A1-haploinsufficient cEDS. The GTEx population and cultured-fibroblast context do not model cEDS. The archive fields alone do not provide colocalization with a cEDS trait, and no cEDS GWAS/QTL data were analyzed. No track score changes and no intervention is nominated. Genotype-defined cells, allele-aware RNA, assembled/deposited collagen V, and a prespecified functional endpoint remain necessary for any restoration claim.

Independent AI critical review found no material extraction or allele-crosswalk error. It confirmed the 44 rows, declared set size, and overlap values. The reviewer specifically recommended preserving the API discrepancy and not calling the summed PIP a coverage statistic; both points are incorporated. This review is not qualified specialist review.
