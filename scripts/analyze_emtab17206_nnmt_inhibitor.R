#!/usr/bin/env Rscript

suppressPackageStartupMessages(library(DESeq2))

args <- commandArgs(trailingOnly = TRUE)
counts_path <- if (length(args) >= 1) args[[1]] else
  "data/arrayexpress/E-MTAB-17206/rnaseq_deseq_fibroblasts_counts_raw_submit.tsv"
sdrf_path <- if (length(args) >= 2) args[[2]] else
  "data/arrayexpress/E-MTAB-17206/E-MTAB-17206.sdrf.txt"
output_dir <- if (length(args) >= 3) args[[3]] else
  "research/emtab17206-results"
dir.create(output_dir, recursive = TRUE, showWarnings = FALSE)

if (as.character(getRversion()) != "4.2.2") stop("Expected R 4.2.2")
if (as.character(packageVersion("DESeq2")) != "1.38.3") {
  stop("Expected DESeq2 1.38.3 from Bioconductor 3.16")
}
if (!requireNamespace("BiocManager", quietly = TRUE) ||
    as.character(BiocManager::version()) != "3.16") {
  stop("Expected Bioconductor 3.16")
}

sha256 <- function(path) {
  output <- system2("shasum", c("-a", "256", path), stdout = TRUE)
  if (!length(output) || !grepl("^[[:xdigit:]]{64} ", output[[1]])) {
    stop("Could not calculate SHA-256 for ", path)
  }
  sub(" .*", "", output[[1]])
}

atomic_save_rds <- function(value, path) {
  temp_path <- tempfile(pattern = paste0(basename(path), "."), tmpdir = dirname(path))
  on.exit(unlink(temp_path), add = TRUE)
  saveRDS(value, temp_path)
  if (!file.rename(temp_path, path)) stop("Could not atomically save ", path)
}

atomic_write_csv <- function(value, path) {
  temp_path <- tempfile(pattern = paste0(basename(path), "."), tmpdir = dirname(path))
  on.exit(unlink(temp_path), add = TRUE)
  write.csv(value, temp_path, row.names = FALSE, na = "")
  if (!file.rename(temp_path, path)) stop("Could not atomically write ", path)
}

expected_hashes <- c(
  counts = "af765a5ae9141171d7760d72e9541e242bab5af5d431011eb7cc94b4f8c85d84",
  sdrf = "7e039945e3a79421d426f3f8c31e74e0a0473b1d04d820c54cc05525067db93e"
)
input_hashes <- c(counts = sha256(counts_path), sdrf = sha256(sdrf_path))
if (!identical(input_hashes, expected_hashes)) stop("Input SHA-256 differs from audited BioStudies files")

sdrf <- read.delim(sdrf_path, check.names = FALSE, stringsAsFactors = FALSE,
                   na.strings = character())
count_header <- names(read.delim(counts_path, nrows = 0, check.names = FALSE,
                                stringsAsFactors = FALSE))
mapping_columns <- c("Assay Name", "Source Name", "Characteristics[individual]",
                     "Factor Value[stimulus]")
if (!all(mapping_columns %in% names(sdrf))) stop("Expected sample mapping fields are missing")
sample_map <- unique(sdrf[, mapping_columns, drop = FALSE])
sample_map <- sample_map[
  grepl("_HC$", sample_map[["Source Name"]]) &
    sample_map[["Assay Name"]] %in% count_header &
    (grepl("^Ctrl_", sample_map[["Assay Name"]]) |
       grepl("^WuXi_", sample_map[["Assay Name"]])), , drop = FALSE]
sample_map$donor_id <- sub("^(Ctrl|WuXi)_", "", sample_map[["Source Name"]])
sample_map$treatment <- ifelse(grepl("^Ctrl_", sample_map[["Assay Name"]]),
                               "vehicle_control", "NNMT_inhibitor")
names(sample_map)[names(sample_map) == "Assay Name"] <- "sample"
names(sample_map)[names(sample_map) == "Source Name"] <- "source_name"
names(sample_map)[names(sample_map) == "Characteristics[individual]"] <- "sdrf_individual_label"
names(sample_map)[names(sample_map) == "Factor Value[stimulus]"] <- "stimulus_annotation"
sample_map <- sample_map[order(sample_map$donor_id, sample_map$treatment), , drop = FALSE]
expected_donors <- c("DF10_72h_HC", "DF19_72h_HC", "DF1_72h_HC", "DF20_72h_HC")
if (nrow(sample_map) != 8L || !setequal(sample_map$donor_id, expected_donors) ||
    any(table(sample_map$donor_id, sample_map$treatment) != 1L)) {
  stop("Expected four healthy source-labeled pairs with one control and inhibitor each")
}
if (!all(sample_map$stimulus_annotation[sample_map$treatment == "NNMT_inhibitor"] ==
         "NNMT inhibitor") ||
    any(nzchar(sample_map$stimulus_annotation[sample_map$treatment == "vehicle_control"]))) {
  stop("Unexpected inhibitor/control SDRF annotations")
}

count_table <- read.delim(counts_path, check.names = FALSE, stringsAsFactors = FALSE,
                          na.strings = character())
if (!identical(names(count_table)[1], "gene_id")) stop("Expected gene_id as first count column")
gene_ids <- as.character(count_table$gene_id)
if (anyNA(gene_ids) || any(!nzchar(gene_ids)) || anyDuplicated(gene_ids)) {
  stop("Count matrix gene identifiers must be present and unique")
}
count_matrix <- as.matrix(count_table[, sample_map$sample, drop = FALSE])
storage.mode(count_matrix) <- "integer"
if (anyNA(count_matrix) || any(count_matrix < 0)) stop("Counts must be nonnegative integers")
rownames(count_matrix) <- gene_ids
stable_ids <- sub("\\.[0-9]+$", "", gene_ids)
target_ids <- c(COL5A1 = "ENSG00000130635", COL5A2 = "ENSG00000204262")
if (anyDuplicated(stable_ids) || !all(unname(target_ids) %in% stable_ids)) {
  stop("Expected unique directly measured COL5A1 and COL5A2 rows")
}

keep <- rowSums(count_matrix >= 10L) >= 2L
count_matrix <- count_matrix[keep, , drop = FALSE]
rownames(count_matrix) <- stable_ids[keep]
if (!all(unname(target_ids) %in% rownames(count_matrix))) {
  stop("A prespecified collagen target failed the count filter")
}

sample_map$donor_id <- factor(sample_map$donor_id, levels = expected_donors)
sample_map$treatment <- factor(sample_map$treatment,
                               levels = c("vehicle_control", "NNMT_inhibitor"))
rownames(sample_map) <- sample_map$sample
sample_map <- sample_map[colnames(count_matrix), , drop = FALSE]
design_matrix <- model.matrix(~ donor_id + treatment, data = sample_map)
if (qr(design_matrix)$rank != ncol(design_matrix)) stop("Paired model design is rank deficient")

script_arg <- grep("^--file=", commandArgs(), value = TRUE)
script_path <- if (length(script_arg)) sub("^--file=", "", script_arg[[1]]) else
  "scripts/analyze_emtab17206_nnmt_inhibitor.R"
signature <- paste(c(input_hashes, sha256(script_path), as.character(packageVersion("DESeq2"))),
                   collapse = "-")
cache_dir <- file.path(output_dir, "cache", signature)
dir.create(cache_dir, recursive = TRUE, showWarnings = FALSE)
model_path <- file.path(cache_dir, "paired-model.rds")
contrast_path <- file.path(cache_dir, "paired-contrast.rds")

if (file.exists(model_path)) {
  cached_model <- readRDS(model_path)
  if (!identical(cached_model$signature, signature)) stop("Model cache signature mismatch")
  dds <- cached_model$dds
} else {
  dds <- DESeqDataSetFromMatrix(countData = count_matrix, colData = sample_map,
                                design = ~ donor_id + treatment)
  dds <- DESeq(dds, quiet = TRUE)
  atomic_save_rds(list(signature = signature, dds = dds), model_path)
}

if (file.exists(contrast_path)) {
  cached_contrast <- readRDS(contrast_path)
  if (!identical(cached_contrast$signature, signature)) stop("Contrast cache signature mismatch")
  all_results <- cached_contrast$results
} else {
  raw_results <- as.data.frame(results(dds,
    contrast = c("treatment", "NNMT_inhibitor", "vehicle_control"),
    independentFiltering = FALSE))
  raw_results$gene_id <- rownames(raw_results)
  raw_results$padj_all_retained <- p.adjust(raw_results$pvalue, method = "BH")
  all_results <- raw_results
  atomic_save_rds(list(signature = signature, results = all_results), contrast_path)
}

target_results <- all_results[all_results$gene_id %in% unname(target_ids), , drop = FALSE]
target_results$padj_two_targets <- p.adjust(target_results$pvalue, method = "BH")
target_results$gene <- names(target_ids)[match(target_results$gene_id, target_ids)]
target_results$ci95_low <- target_results$log2FoldChange - 1.96 * target_results$lfcSE
target_results$ci95_high <- target_results$log2FoldChange + 1.96 * target_results$lfcSE

normalized <- counts(dds, normalized = TRUE)[unname(target_ids), , drop = FALSE]
normalized_table <- data.frame(gene_id = rownames(normalized), gene = names(target_ids),
                               normalized, check.names = FALSE)
donor_effects <- do.call(rbind, lapply(names(target_ids), function(gene) {
  do.call(rbind, lapply(expected_donors, function(donor) {
    donor_rows <- sample_map$donor_id == donor
    control_sample <- rownames(sample_map)[donor_rows & sample_map$treatment == "vehicle_control"]
    treated_sample <- rownames(sample_map)[donor_rows & sample_map$treatment == "NNMT_inhibitor"]
    control_value <- normalized[target_ids[[gene]], control_sample]
    treated_value <- normalized[target_ids[[gene]], treated_sample]
    data.frame(gene = gene, donor_source_id = donor,
               normalized_control = as.numeric(control_value),
               normalized_inhibitor = as.numeric(treated_value),
               log2_ratio_inhibitor_to_control = log2((treated_value + 0.5) /
                                                        (control_value + 0.5)))
  }))
}))

atomic_write_csv(sample_map, file.path(output_dir, "sample-mapping.csv"))
atomic_write_csv(target_results[, c("gene", "gene_id", "baseMean", "log2FoldChange", "lfcSE",
                                    "ci95_low", "ci95_high", "pvalue", "padj_all_retained",
                                    "padj_two_targets")],
                  file.path(output_dir, "target-results.csv"))
atomic_write_csv(normalized_table, file.path(output_dir, "normalized-target-counts.csv"))
atomic_write_csv(donor_effects, file.path(output_dir, "paired-donor-effects.csv"))
atomic_write_csv(data.frame(sample = colnames(count_matrix),
                            donor_source_id = sample_map$donor_id,
                            treatment = sample_map$treatment,
                            filtered_feature_count_sum = colSums(count_matrix),
                            size_factor = sizeFactors(dds)),
                  file.path(output_dir, "library-qc.csv"))
writeLines(c(paste("R", getRversion()), paste("Bioconductor", BiocManager::version()),
             paste("DESeq2", packageVersion("DESeq2")), paste("signature", signature),
             paste("counts_sha256", input_hashes[["counts"]]),
             paste("sdrf_sha256", input_hashes[["sdrf"]]),
             paste("model_cache", file.path("cache", signature, basename(model_path))),
             paste("contrast_cache", file.path("cache", signature, basename(contrast_path)))),
           file.path(output_dir, "run-info.txt"))
cat("Completed paired DESeq2 inhibitor contrast; cache signature:", signature, "\n")
