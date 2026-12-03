#!/usr/bin/env Rscript

suppressPackageStartupMessages(library(DESeq2))

args <- commandArgs(trailingOnly = TRUE)
data_dir <- if (length(args) >= 1) args[[1]] else "data/geo/GSE167128"
output_dir <- if (length(args) >= 2) args[[2]] else "research/gse167128-results"
dir.create(output_dir, recursive = TRUE, showWarnings = FALSE)

metadata_path <- file.path(data_dir, "GSE167128_demultiplexed_sample_data.txt.gz")
counts_path <- file.path(data_dir, "GSE167128_analysis_counts.csv.gz")
script_arg <- grep("^--file=", commandArgs(), value = TRUE)
script_path <- if (length(script_arg)) sub("^--file=", "", script_arg[[1]]) else "scripts/analyze_gse167128.R"
cache_signature <- paste(c(unname(tools::md5sum(c(script_path, metadata_path, counts_path))),
                           as.character(packageVersion("DESeq2"))), collapse = "-")
cache_dir <- file.path(output_dir, "cache", cache_signature)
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
all_fibro <- which(qualified)
if (!any(fibro)) stop("No GM00942 fibroblast samples found")

fit_deseq <- function(sample_indices) {
  meta <- col_data[sample_indices, , drop = FALSE]
  meta$condition <- droplevels(factor(meta$condition))
  dds <- DESeqDataSetFromMatrix(countData = count_matrix[, sample_indices, drop = FALSE],
                                colData = meta, design = ~ condition)
  dds <- dds[rowSums(counts(dds)) > 1, ]
  DESeq(dds, quiet = TRUE)
}

primary_rows <- list()
run_summaries <- list()
run_dds <- list()
for (run in sort(unique(col_data$experiment[qualified]))) {
  all_run_indices <- which(fibro & col_data$experiment == run &
                           col_data$condition != "DMSOHeLa-HeLa")
  run_indices <- which(qualified & col_data$experiment == run &
                       col_data$condition != "DMSOHeLa-HeLa")
  run_meta <- col_data[run_indices, , drop = FALSE]
  all_run_meta <- col_data[all_run_indices, , drop = FALSE]
  control_n <- sum(run_meta$condition == "DMSOonly-control")
  control_n_input <- sum(all_run_meta$condition == "DMSOonly-control")
  conditions <- sort(setdiff(unique(all_run_meta$condition), "DMSOonly-control"))
  run_summaries[[run]] <- data.frame(
    experiment = run,
    input_fibroblast_samples = length(all_run_indices),
    qualified_fibroblast_samples = length(run_indices),
    input_DMSO_controls = control_n_input,
    same_run_DMSO_controls = control_n,
    treatment_conditions = length(conditions),
    stringsAsFactors = FALSE
  )
  dds <- NULL
  normalized <- NULL
  if (control_n >= 3 && length(conditions)) {
    qualified_n <- table(run_meta$condition)
    model_conditions <- names(qualified_n[qualified_n >= 2])
    model_indices <- run_indices[run_meta$condition == "DMSOonly-control" |
                                 run_meta$condition %in% model_conditions]
    dds <- cached_rds(paste0("primary-model-", safe_name(run)), function() fit_deseq(model_indices))
    run_dds[[run]] <- dds
    normalized <- counts(dds, normalized = TRUE)
  }
  for (condition in conditions) {
    treatment_ids <- rownames(run_meta)[run_meta$condition == condition]
    control_ids <- rownames(run_meta)[run_meta$condition == "DMSOonly-control"]
    n_treatment <- length(treatment_ids)
    all_treatment_ids <- rownames(all_run_meta)[all_run_meta$condition == condition]
    n_input <- length(all_treatment_ids)
    condition_metadata <- all_run_meta[all_run_meta$condition == condition, , drop = FALSE]
    condition_row <- condition_metadata[1, , drop = FALSE]
    condition_type <- if (grepl("^pair_", condition)) "combination" else "single drug"
    result <- if (!is.null(dds) && n_treatment >= 2 && control_n >= 3) {
      cached_rds(paste0("primary-contrast-", safe_name(run), "-", safe_name(condition)), function() {
        as.data.frame(results(dds, contrast = c("condition", condition, "DMSOonly-control"),
                              independentFiltering = TRUE))
      })
    } else NULL

    for (symbol in names(gene_ids)) {
      gene_id <- gene_ids[[symbol]]
      status <- if (n_treatment == 0) "no treatment replicate passed 700k read filter" else
        if (n_treatment < 2) "fewer than two read-qualified treatment replicates" else
          if (control_n < 3) "fewer than three read-qualified same-run controls" else "analyzed"
      gene_result <- if (!is.null(result) && gene_id %in% rownames(result)) result[gene_id, , drop = FALSE] else NULL
      treatment_norm <- if (!is.null(normalized) && gene_id %in% rownames(normalized) && n_treatment > 0) {
        eligible_treatment_ids <- intersect(treatment_ids, colnames(normalized))
        normalized[gene_id, eligible_treatment_ids]
      } else numeric()
      control_norm <- if (!is.null(normalized) && gene_id %in% rownames(normalized) && control_n > 0) {
        normalized[gene_id, control_ids]
      } else numeric()
      deltas <- if (length(treatment_norm) && length(control_norm)) {
        log2(treatment_norm + 0.5) - median(log2(control_norm + 0.5))
      } else numeric()
      direction_consistent <- length(deltas) == n_treatment && n_treatment == 3 &&
        (all(deltas > 0) || all(deltas < 0))
      mean_include <- suppressWarnings(as.numeric(condition_metadata$manualInclude_ManualFileTitle))
      mean_include <- mean_include[is.finite(mean_include)]
      product_name <- condition_row$Product.Name
      drug1_name <- condition_row$Product.Name_drug1
      drug2_name <- condition_row$Product.Name_drug2
      primary_rows[[length(primary_rows) + 1]] <- data.frame(
        condition = condition,
        condition_type = condition_type,
        experiment = run,
        drug = if (condition_type == "single drug") product_name else NA_character_,
        drug1 = if (condition_type == "combination") drug1_name else NA_character_,
        drug2 = if (condition_type == "combination") drug2_name else NA_character_,
        dose_factor = condition_row$foldMedianIC50,
        dose_nM = suppressWarnings(as.numeric(condition_row$finalDrugConcentration.nM)),
        drug1_dose_nM = suppressWarnings(as.numeric(condition_row$finalDrugConcentration.nM_drug1)),
        drug2_dose_nM = suppressWarnings(as.numeric(condition_row$finalDrugConcentration.nM_drug2)),
        exposure_hours = suppressWarnings(as.numeric(condition_row$treatmentDuration.hours)),
        gene = symbol,
        ensembl_gene_id = gene_id,
        n_input = n_input,
        n_treatment = n_treatment,
        n_same_run_control = control_n,
        mean_manual_include = if (length(mean_include)) mean(mean_include) else NA_real_,
        rated_samples = length(mean_include),
        log2_fold_change = if (!is.null(gene_result)) gene_result$log2FoldChange else NA_real_,
        lfc_se = if (!is.null(gene_result)) gene_result$lfcSE else NA_real_,
        ci95_low = if (!is.null(gene_result)) gene_result$log2FoldChange - 1.96 * gene_result$lfcSE else NA_real_,
        ci95_high = if (!is.null(gene_result)) gene_result$log2FoldChange + 1.96 * gene_result$lfcSE else NA_real_,
        p_value = if (!is.null(gene_result)) gene_result$pvalue else NA_real_,
        padj_within_contrast = if (!is.null(gene_result)) gene_result$padj else NA_real_,
        replicate_log2_deltas = paste(format(deltas, digits = 5), collapse = ";"),
        replicate_direction_consistent = direction_consistent,
        status = status,
        stringsAsFactors = FALSE
      )
    }
  }
  save_checkpoint(list(primary_rows = primary_rows, run_summaries = run_summaries),
                  "primary-progress")
}

results_table <- do.call(rbind, primary_rows)
target <- results_table$gene %in% c("COL5A1", "COL5A2")
results_table$padj_across_150_collagen_tests <- NA_real_
results_table$padj_across_150_collagen_tests[target] <- p.adjust(
  results_table$p_value[target], method = "BH", n = 150
)
results_table$provisional_rna_signal <- FALSE
results_table$provisional_rna_signal[target] <-
  !is.na(results_table$padj_across_150_collagen_tests[target]) &
  results_table$padj_across_150_collagen_tests[target] < 0.05 &
  abs(results_table$log2_fold_change[target]) >= log2(1.5) &
  results_table$replicate_direction_consistent[target]

# Preserve the primary results before the exploratory pooled-control fit.
write.csv(results_table, file.path(output_dir, "gse167128_primary_gene_results.csv"),
          row.names = FALSE, na = "")
write.csv(do.call(rbind, run_summaries), file.path(output_dir, "gse167128_run_summary.csv"),
          row.names = FALSE)

global_meta <- col_data[all_fibro, , drop = FALSE]
global_n <- table(global_meta$condition)
global_model_conditions <- names(global_n[global_n >= 2])
global_indices <- all_fibro[global_meta$condition == "DMSOonly-control" |
                             global_meta$condition %in% global_model_conditions]
global_dds <- cached_rds("pooled-model", function() fit_deseq(global_indices))
global_target_dds <- global_dds[unname(gene_ids[c("COL5A1", "COL5A2")]), ]
global_rows <- list()
for (condition in setdiff(unique(col_data$condition[all_fibro]), "DMSOonly-control")) {
  global_result <- if (condition %in% global_model_conditions) {
    cached_rds(paste0("pooled-contrast-", safe_name(condition)), function() {
      as.data.frame(results(global_target_dds, contrast = c("condition", condition, "DMSOonly-control"),
                            independentFiltering = FALSE, pAdjustMethod = "none"))
    })
  } else NULL
  for (symbol in c("COL5A1", "COL5A2")) {
    gene_id <- gene_ids[[symbol]]
    global_rows[[length(global_rows) + 1]] <- data.frame(
      condition = condition, gene = symbol,
      pooled_control_log2_fold_change = if (!is.null(global_result)) global_result[gene_id, "log2FoldChange"] else NA_real_,
      pooled_control_p_value = if (!is.null(global_result)) global_result[gene_id, "pvalue"] else NA_real_,
      stringsAsFactors = FALSE
    )
  }
}
global_table <- do.call(rbind, global_rows)
global_target <- global_table$gene %in% c("COL5A1", "COL5A2")
global_table$pooled_control_padj_across_150_collagen_tests <- NA_real_
global_table$pooled_control_padj_across_150_collagen_tests[global_target] <- p.adjust(
  global_table$pooled_control_p_value[global_target], method = "BH", n = 150
)
results_table <- merge(results_table, global_table, by = c("condition", "gene"), all.x = TRUE, sort = FALSE)

write.csv(results_table, file.path(output_dir, "gse167128_gene_results.csv"), row.names = FALSE, na = "")
write.csv(do.call(rbind, run_summaries), file.path(output_dir, "gse167128_run_summary.csv"), row.names = FALSE)
writeLines(capture.output(sessionInfo()), file.path(output_dir, "sessionInfo.txt"))
provenance_values <- c(
  analysis_script_md5 = unname(tools::md5sum(script_path)),
  metadata_md5 = unname(tools::md5sum(metadata_path)),
  counts_md5 = unname(tools::md5sum(counts_path)),
  primary_results_md5 = unname(tools::md5sum(file.path(output_dir, "gse167128_primary_gene_results.csv"))),
  combined_results_md5 = unname(tools::md5sum(file.path(output_dir, "gse167128_gene_results.csv"))),
  run_summary_md5 = unname(tools::md5sum(file.path(output_dir, "gse167128_run_summary.csv"))),
  session_info_md5 = unname(tools::md5sum(file.path(output_dir, "sessionInfo.txt"))),
  deseq2_version = as.character(packageVersion("DESeq2")),
  cache_signature = cache_signature
)
write.table(data.frame(key = names(provenance_values), value = unname(provenance_values)),
            file.path(output_dir, "gse167128_primary_provenance.tsv"), sep = "\t",
            row.names = FALSE, col.names = TRUE, quote = FALSE)
cat("Analyzed", length(unique(results_table$condition)), "conditions across",
    nrow(do.call(rbind, run_summaries)), "fibroblast runs.\n")
cat("Read-qualified fibroblast samples:", length(all_fibro), "of", sum(fibro), "\n")
cat("Provisional collagen transcript signals:", sum(results_table$provisional_rna_signal), "\n")
