#!/usr/bin/env Rscript

suppressPackageStartupMessages(library(DESeq2))

args <- commandArgs(trailingOnly = TRUE)
data_dir <- if (length(args) >= 1) args[[1]] else "data/geo/GSE167128"
output_dir <- if (length(args) >= 2) args[[2]] else "research/gse167128-results"
dir.create(output_dir, recursive = TRUE, showWarnings = FALSE)

metadata_path <- file.path(data_dir, "GSE167128_demultiplexed_sample_data.txt.gz")
counts_path <- file.path(data_dir, "GSE167128_analysis_counts.csv.gz")
script_arg <- grep("^--file=", commandArgs(), value = TRUE)
script_path <- if (length(script_arg)) sub("^--file=", "", script_arg[[1]]) else "scripts/analyze_gse167128_pool_sensitivity.R"
cache_signature <- paste(c(unname(tools::md5sum(c(script_path, metadata_path, counts_path))),
                           as.character(packageVersion("DESeq2"))), collapse = "-")
cache_dir <- file.path(output_dir, "cache", "pool-sensitivity", cache_signature)
dir.create(cache_dir, recursive = TRUE, showWarnings = FALSE)
safe_name <- function(value) gsub("[^A-Za-z0-9._-]", "_", value)
cached_rds <- function(name, compute) {
  path <- file.path(cache_dir, paste0(name, ".rds"))
  if (file.exists(path)) return(readRDS(path))
  value <- compute()
  temporary_path <- paste0(path, ".tmp")
  saveRDS(value, temporary_path)
  if (!file.rename(temporary_path, path)) stop("Could not persist cache: ", path)
  value
}
save_checkpoint <- function(value, name) {
  path <- file.path(cache_dir, paste0(name, ".rds"))
  temporary_path <- paste0(path, ".tmp")
  saveRDS(value, temporary_path)
  if (!file.rename(temporary_path, path)) stop("Could not persist checkpoint: ", path)
}

metadata <- read.delim(metadata_path, sep = "\t", stringsAsFactors = FALSE,
                       fileEncoding = "latin1", check.names = FALSE, na.strings = c("NA", ""))
counts_table <- read.csv(gzfile(counts_path), check.names = FALSE, stringsAsFactors = FALSE)
if (!"gene_id_ENSEMBL" %in% names(counts_table)) stop("Missing gene_id_ENSEMBL column")
if (anyDuplicated(counts_table$gene_id_ENSEMBL)) stop("Duplicate Ensembl gene identifiers")
if (anyDuplicated(metadata$sampleID_demultiplexed)) stop("Duplicate sample identifiers in metadata")
if (!"poolID" %in% names(metadata)) stop("Missing poolID metadata")
if (!setequal(names(counts_table)[-1], metadata$sampleID_demultiplexed)) {
  stop("Count matrix and sample metadata identifiers do not match")
}

gene_ids <- c(
  COL5A1 = "ENSG00000130635", COL5A2 = "ENSG00000204262",
  COL1A1 = "ENSG00000108821", COL1A2 = "ENSG00000164692",
  COL3A1 = "ENSG00000168542", FN1 = "ENSG00000115414",
  ACTA2 = "ENSG00000107796", CTGF = "ENSG00000118523",
  SERPINE1 = "ENSG00000106366", TGFB1 = "ENSG00000105329",
  HSPA1A = "ENSG00000204389", HMOX1 = "ENSG00000100292",
  ATF4 = "ENSG00000128272", DDIT3 = "ENSG00000175197",
  CDKN1A = "ENSG00000124762", MKI67 = "ENSG00000148773"
)
missing_ids <- setdiff(unname(gene_ids), counts_table$gene_id_ENSEMBL)
if (length(missing_ids)) stop(paste("Missing prespecified gene IDs:", paste(missing_ids, collapse = ", ")))

sample_ids <- names(counts_table)[-1]
count_matrix <- as.matrix(counts_table[, -1, drop = FALSE])
storage.mode(count_matrix) <- "integer"
rownames(count_matrix) <- counts_table$gene_id_ENSEMBL
colnames(count_matrix) <- sample_ids
sample_index <- match(sample_ids, metadata$sampleID_demultiplexed)
if (anyNA(sample_index)) stop("Could not map count-matrix sample IDs")
col_data <- metadata[sample_index, , drop = FALSE]
rownames(col_data) <- sample_ids
fibro <- col_data$cellType == "GM00942"
qualified <- fibro & as.numeric(col_data$totalCounts) > 700000

fit_pool_model <- function(sample_indices) {
  model_meta <- col_data[sample_indices, , drop = FALSE]
  model_meta$poolID <- droplevels(factor(model_meta$poolID))
  model_meta$condition <- droplevels(factor(model_meta$condition))
  design_matrix <- model.matrix(~ poolID + condition, data = model_meta)
  if (qr(design_matrix)$rank < ncol(design_matrix)) {
    stop("Pool-adjusted model is rank deficient for ", paste(unique(model_meta$experiment), collapse = ", "))
  }
  dds <- DESeqDataSetFromMatrix(
    countData = count_matrix[, sample_indices, drop = FALSE],
    colData = model_meta,
    design = ~ poolID + condition
  )
  dds <- dds[rowSums(counts(dds)) > 1, ]
  DESeq(dds, quiet = TRUE)
}

pool_rows <- list()
replicate_rows <- list()
run_summaries <- list()
modeled_ids <- character()
for (run in sort(unique(col_data$experiment[fibro]))) {
  all_run_indices <- which(fibro & col_data$experiment == run & col_data$condition != "DMSOHeLa-HeLa")
  run_indices <- which(qualified & col_data$experiment == run & col_data$condition != "DMSOHeLa-HeLa")
  run_meta <- col_data[run_indices, , drop = FALSE]
  control_n <- sum(run_meta$condition == "DMSOonly-control")
  conditions <- sort(setdiff(unique(col_data$condition[all_run_indices]), "DMSOonly-control"))
  qualified_n <- table(run_meta$condition)
  model_conditions <- names(qualified_n[qualified_n >= 2])
  model_indices <- run_indices[run_meta$condition == "DMSOonly-control" |
                               run_meta$condition %in% model_conditions]
  dds <- NULL
  normalized <- NULL
  if (control_n >= 3 && length(model_conditions)) {
    dds <- cached_rds(paste0("pool-model-", safe_name(run)), function() fit_pool_model(model_indices))
    normalized <- counts(dds, normalized = TRUE)
    modeled_ids <- c(modeled_ids, colnames(normalized))
  }
  run_summaries[[run]] <- data.frame(
    experiment = run,
    same_run_controls = control_n,
    modeled_conditions = length(model_conditions),
    modeled_samples = length(model_indices),
    pools = paste(sort(unique(run_meta$poolID)), collapse = ";"),
    model_rank = if (length(model_indices)) qr(model.matrix(
      ~ poolID + condition,
      data = transform(col_data[model_indices, , drop = FALSE],
                       poolID = factor(poolID), condition = factor(condition))
    ))$rank else NA_integer_,
    stringsAsFactors = FALSE
  )

  for (condition in conditions) {
    treatment_ids <- rownames(run_meta)[run_meta$condition == condition]
    n_treatment <- length(treatment_ids)
    condition_metadata <- col_data[all_run_indices, , drop = FALSE]
    condition_metadata <- condition_metadata[condition_metadata$condition == condition, , drop = FALSE]
    pool_result <- if (!is.null(dds) && n_treatment >= 2) {
      cached_rds(paste0("pool-contrast-", safe_name(run), "-", safe_name(condition)), function() {
        target_dds <- dds[unname(gene_ids[c("COL5A1", "COL5A2")]), ]
        as.data.frame(results(target_dds, contrast = c("condition", condition, "DMSOonly-control"),
                              independentFiltering = FALSE, pAdjustMethod = "none"))
      })
    } else NULL

    control_ids <- rownames(run_meta)[run_meta$condition == "DMSOonly-control"]
    for (symbol in c("COL5A1", "COL5A2")) {
      gene_id <- gene_ids[[symbol]]
      gene_result <- if (!is.null(pool_result) && gene_id %in% rownames(pool_result)) {
        pool_result[gene_id, , drop = FALSE]
      } else NULL
      deltas <- numeric()
      same_pool_counts <- integer()
      if (!is.null(normalized) && gene_id %in% rownames(normalized) && n_treatment >= 2) {
        for (sample_id in treatment_ids) {
          pool <- col_data[sample_id, "poolID"]
          same_pool_controls <- control_ids[col_data[control_ids, "poolID"] == pool]
          same_pool_counts <- c(same_pool_counts, length(same_pool_controls))
          if (length(same_pool_controls)) {
            deltas <- c(deltas, log2(normalized[gene_id, sample_id] + 0.5) -
                          median(log2(normalized[gene_id, same_pool_controls] + 0.5)))
          } else {
            deltas <- c(deltas, NA_real_)
          }
        }
      }
      delta_direction_agrees_with_model <- FALSE
      if (length(deltas) == 3 && all(is.finite(deltas)) && !is.null(gene_result) &&
          is.finite(gene_result$log2FoldChange)) {
        delta_direction_agrees_with_model <-
          (all(deltas > 0) && gene_result$log2FoldChange > 0) ||
          (all(deltas < 0) && gene_result$log2FoldChange < 0)
      }
      direction_consistent <- delta_direction_agrees_with_model
      pool_rows[[length(pool_rows) + 1]] <- data.frame(
        condition = condition,
        experiment = run,
        gene = symbol,
        n_treatment = n_treatment,
        pool_distribution = paste(names(table(run_meta$poolID[run_meta$condition == condition])),
                                  as.integer(table(run_meta$poolID[run_meta$condition == condition])),
                                  sep = "=", collapse = ";"),
        minimum_same_pool_controls = if (length(same_pool_counts)) min(same_pool_counts) else NA_integer_,
        replicate_pool_matched_deltas = paste(format(deltas, digits = 5), collapse = ";"),
        replicate_delta_direction_agrees_with_model = delta_direction_agrees_with_model,
        replicate_direction_consistent_pool = direction_consistent,
        log2_fold_change_pool_adjusted = if (!is.null(gene_result)) gene_result$log2FoldChange else NA_real_,
        lfc_se_pool_adjusted = if (!is.null(gene_result)) gene_result$lfcSE else NA_real_,
        ci95_low_pool_adjusted = if (!is.null(gene_result)) gene_result$log2FoldChange - 1.96 * gene_result$lfcSE else NA_real_,
        ci95_high_pool_adjusted = if (!is.null(gene_result)) gene_result$log2FoldChange + 1.96 * gene_result$lfcSE else NA_real_,
        p_value_pool_adjusted = if (!is.null(gene_result)) gene_result$pvalue else NA_real_,
        status = if (n_treatment < 2) "fewer than two read-qualified treatment replicates" else
          if (control_n < 3) "fewer than three read-qualified same-run controls" else "analyzed",
        stringsAsFactors = FALSE
      )
    }
  }

  if (!is.null(normalized)) {
    for (gene in names(gene_ids)) {
      gene_id <- gene_ids[[gene]]
      if (gene_id %in% rownames(normalized)) {
        replicate_rows[[length(replicate_rows) + 1]] <- data.frame(
          sample_id = colnames(normalized),
          experiment = run,
          condition = col_data[colnames(normalized), "condition"],
          poolID = col_data[colnames(normalized), "poolID"],
          totalCounts = as.numeric(col_data[colnames(normalized), "totalCounts"]),
          gene = gene,
          ensembl_gene_id = gene_id,
          normalized_count = as.numeric(normalized[gene_id, ]),
          stringsAsFactors = FALSE
        )
      }
    }
  }
  save_checkpoint(list(pool_rows = pool_rows, replicate_rows = replicate_rows,
                       run_summaries = run_summaries, modeled_ids = modeled_ids),
                  "pool-sensitivity-progress")
}

pool_results <- do.call(rbind, pool_rows)
pool_results$padj_across_150_pool_tests <- NA_real_
pool_results$padj_across_150_pool_tests <- p.adjust(
  pool_results$p_value_pool_adjusted, method = "BH", n = 150
)
pool_results$pool_adjusted_rna_signal <-
  !is.na(pool_results$padj_across_150_pool_tests) &
  pool_results$padj_across_150_pool_tests < 0.05 &
  abs(pool_results$log2_fold_change_pool_adjusted) >= log2(1.5) &
  pool_results$replicate_direction_consistent_pool

primary_path <- file.path(output_dir, "gse167128_primary_gene_results.csv")
if (file.exists(primary_path)) {
  primary_script <- "scripts/analyze_gse167128.R"
  primary_signature <- paste(c(unname(tools::md5sum(c(primary_script, metadata_path, counts_path))),
                               as.character(packageVersion("DESeq2"))), collapse = "-")
  provenance_path <- file.path(output_dir, "gse167128_primary_provenance.tsv")
  if (!file.exists(provenance_path)) stop("Missing primary-results provenance file")
  provenance_table <- read.delim(provenance_path, sep = "\t", stringsAsFactors = FALSE)
  provenance <- setNames(provenance_table$value, provenance_table$key)
  expected_values <- c(
    analysis_script_md5 = unname(tools::md5sum(primary_script)),
    metadata_md5 = unname(tools::md5sum(metadata_path)),
    counts_md5 = unname(tools::md5sum(counts_path)),
    primary_results_md5 = unname(tools::md5sum(primary_path)),
    deseq2_version = as.character(packageVersion("DESeq2")),
    cache_signature = primary_signature
  )
  if (!all(names(expected_values) %in% names(provenance)) ||
      any(provenance[names(expected_values)] != expected_values)) {
    stop("Primary results do not match their recorded provenance")
  }
  primary_cache_dir <- file.path(output_dir, "cache", primary_signature)
  primary_cache_files <- list.files(primary_cache_dir,
                                    pattern = "^primary-(model|contrast)-.*\\.rds$",
                                    full.names = TRUE)
  expected_models <- file.path(primary_cache_dir, paste0(
    "primary-model-", safe_name(c("RNAtagTest4", "RNAtagTest5", "RNAtagTest6")), ".rds"))
  if (!all(file.exists(expected_models)) || !length(primary_cache_files) ||
      file.info(primary_path)$mtime < max(file.info(primary_cache_files)$mtime)) {
    stop("Primary results do not match current inputs and fitted-model caches")
  }
  primary <- read.csv(primary_path, stringsAsFactors = FALSE, check.names = FALSE)
  original <- primary[primary$gene %in% c("COL5A1", "COL5A2"),
                      c("condition", "gene", "provisional_rna_signal", "log2_fold_change",
                        "padj_across_150_collagen_tests")]
  names(original) <- c("condition", "gene", "original_provisional_rna_signal",
                       "original_log2_fold_change", "original_padj_across_150_tests")
  pool_results <- merge(pool_results, original, by = c("condition", "gene"), all.x = TRUE, sort = FALSE)
}

run_summary_table <- do.call(rbind, run_summaries)
manifest <- col_data[fibro & col_data$condition != "DMSOHeLa-HeLa", , drop = FALSE]
manifest$read_qualified <- as.numeric(manifest$totalCounts) > 700000
condition_counts <- table(col_data$experiment[qualified], col_data$condition[qualified])
manifest$qualified_condition_replicates <- mapply(
  function(run, condition) if (condition %in% colnames(condition_counts)) condition_counts[run, condition] else 0L,
  manifest$experiment, manifest$condition
)
manifest$model_included <- rownames(manifest) %in% modeled_ids
manifest$exclusion_reason <- ifelse(!manifest$read_qualified, "totalCounts <= 700000",
  ifelse(!manifest$model_included, "condition not fitted or fewer than two qualified replicates", ""))

write.csv(pool_results, file.path(output_dir, "gse167128_pool_adjusted_sensitivity.csv"),
          row.names = FALSE, na = "")
write.csv(do.call(rbind, replicate_rows),
          file.path(output_dir, "gse167128_normalized_replicates.csv"), row.names = FALSE, na = "")
write.csv(manifest, file.path(output_dir, "gse167128_sample_manifest.csv"), row.names = FALSE, na = "")
write.csv(run_summary_table, file.path(output_dir, "gse167128_pool_model_summary.csv"),
          row.names = FALSE, na = "")
writeLines(capture.output(sessionInfo()), file.path(output_dir, "pool_sensitivity_sessionInfo.txt"))
cat("Pool sensitivity calls:", sum(pool_results$pool_adjusted_rna_signal), "of",
    sum(pool_results$status == "analyzed"), "analyzed gene-condition rows.\n")
