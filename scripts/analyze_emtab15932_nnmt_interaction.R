#!/usr/bin/env Rscript

suppressPackageStartupMessages(library(DESeq2))

args <- commandArgs(trailingOnly = TRUE)
counts_path <- if (length(args) >= 1) args[[1]] else
  "data/arrayexpress/E-MTAB-15932/siNNMT_TGF_rawCounts.tsv"
sdrf_path <- if (length(args) >= 2) args[[2]] else
  "data/arrayexpress/E-MTAB-15932/E-MTAB-15932.sdrf.txt"
output_dir <- if (length(args) >= 3) args[[3]] else "research/emtab15932-interaction-results"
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
  counts = "34e271f0d9a5bb7ce8d698f2d4183a0f1677da7d8ef4c520e5f6d8733fc81c2e",
  sdrf = "c2af6455ba348cb1983cf7ea25e931a5d614781bc5f89b787a5bddbec61c78db"
)
input_hashes <- c(counts = sha256(counts_path), sdrf = sha256(sdrf_path))
if (!identical(input_hashes, expected_hashes)) stop("Input SHA-256 differs from reviewed BioStudies files")

sdrf <- read.delim(sdrf_path, check.names = FALSE, stringsAsFactors = FALSE,
                   na.strings = character())
count_header <- names(read.delim(counts_path, nrows = 0, check.names = FALSE,
                                stringsAsFactors = FALSE))
mapping_columns <- c("Assay Name", "Characteristics[individual]",
                     "Factor Value[stimulus]", "Factor Value[RNA interference]")
if (!all(mapping_columns %in% names(sdrf))) stop("Expected sample mapping fields are missing")
sample_map <- unique(sdrf[, mapping_columns, drop = FALSE])
sample_map <- sample_map[
  sample_map[["Factor Value[stimulus]"]] %in% c("No treatment", "TGF-beta") &
    sample_map[["Factor Value[RNA interference]"]] %in% c("siControl", "siNNMT") &
    sample_map[["Assay Name"]] %in% count_header, , drop = FALSE]
names(sample_map) <- c("sample", "donor", "stimulus_source", "treatment")
sample_map$stimulus <- ifelse(sample_map$stimulus_source == "TGF-beta", "TGFbeta", "NoTreatment")
sample_map <- sample_map[order(sample_map$donor, sample_map$stimulus, sample_map$treatment), ,
                         drop = FALSE]
if (nrow(sample_map) != 16L || length(unique(sample_map$donor)) != 4L ||
    any(table(sample_map$donor, sample_map$stimulus, sample_map$treatment) != 1L)) {
  stop("Expected four donors, each with one sample per TGF-beta by siRNA condition")
}
if (!setequal(sample_map$donor, c("rep4", "rep5", "rep6", "rep7"))) {
  stop("Unexpected donor labels in selected samples")
}

count_table <- read.delim(counts_path, check.names = FALSE, stringsAsFactors = FALSE,
                          na.strings = character())
annotation_columns <- c("source", "gene_id", "gene_type", "gene_name", "level",
                        "hgnc_id", "havana_gene", "artif_dupl", "location")
if (!all(annotation_columns %in% names(count_table))) stop("Count matrix annotation columns differ")
if (!all(sample_map$sample %in% names(count_table))) stop("SDRF names do not match count columns")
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
if (!all(target_ids %in% stable_ids) || anyDuplicated(stable_ids)) {
  stop("Expected unique direct COL5A1 and COL5A2 rows")
}
keep <- rowSums(count_matrix >= 10L) >= 2L
count_matrix <- count_matrix[keep, , drop = FALSE]
rownames(count_matrix) <- stable_ids[keep]
if (!all(unname(target_ids) %in% rownames(count_matrix))) {
  stop("A prespecified collagen target failed the count filter")
}

sample_map$donor <- factor(sample_map$donor, levels = c("rep4", "rep5", "rep6", "rep7"))
sample_map$stimulus <- factor(sample_map$stimulus, levels = c("NoTreatment", "TGFbeta"))
sample_map$treatment <- factor(sample_map$treatment, levels = c("siControl", "siNNMT"))
rownames(sample_map) <- sample_map$sample
sample_map <- sample_map[colnames(count_matrix), , drop = FALSE]
design_matrix <- model.matrix(~ donor + stimulus * treatment, data = sample_map)
if (qr(design_matrix)$rank != ncol(design_matrix)) stop("Prespecified interaction model is rank deficient")

script_arg <- grep("^--file=", commandArgs(), value = TRUE)
script_path <- if (length(script_arg)) sub("^--file=", "", script_arg[[1]]) else
  "scripts/analyze_emtab15932_nnmt_interaction.R"
signature <- paste(c(input_hashes, sha256(script_path), as.character(packageVersion("DESeq2"))),
                   collapse = "-")
cache_dir <- file.path(output_dir, "cache", signature)
dir.create(cache_dir, recursive = TRUE, showWarnings = FALSE)
model_path <- file.path(cache_dir, "factorial-model.rds")
contrast_path <- file.path(cache_dir, "interaction-contrast.rds")

if (file.exists(model_path)) {
  cached_model <- readRDS(model_path)
  if (!identical(cached_model$signature, signature)) stop("Model cache signature mismatch")
  dds <- cached_model$dds
} else {
  dds <- DESeqDataSetFromMatrix(countData = count_matrix, colData = sample_map,
                                design = ~ donor + stimulus + treatment + stimulus:treatment)
  dds <- DESeq(dds, quiet = TRUE)
  atomic_save_rds(list(signature = signature, dds = dds), model_path)
}

if (file.exists(contrast_path)) {
  cached_contrast <- readRDS(contrast_path)
  if (!identical(cached_contrast$signature, signature)) stop("Contrast cache signature mismatch")
  target_results <- cached_contrast$results
} else {
  interaction_names <- grep("stimulus.*treatment", resultsNames(dds), value = TRUE)
  if (length(interaction_names) != 1L) stop("Could not uniquely identify the interaction coefficient")
  all_results <- results(dds, name = interaction_names, independentFiltering = FALSE)
  result_table <- as.data.frame(all_results)
  result_table$gene_id <- rownames(result_table)
  target_results <- result_table[result_table$gene_id %in% unname(target_ids), , drop = FALSE]
  target_results$padj_two_targets <- p.adjust(target_results$pvalue, method = "BH")
  target_results$gene <- names(target_ids)[match(target_results$gene_id, target_ids)]
  target_results$ci95_low <- target_results$log2FoldChange - 1.96 * target_results$lfcSE
  target_results$ci95_high <- target_results$log2FoldChange + 1.96 * target_results$lfcSE
  atomic_save_rds(list(signature = signature, results = target_results,
                       coefficient_name = interaction_names), contrast_path)
}
interaction_names <- grep("stimulus.*treatment", resultsNames(dds), value = TRUE)
if (length(interaction_names) != 1L) stop("Could not uniquely identify the interaction coefficient")

normalized <- counts(dds, normalized = TRUE)[unname(target_ids), , drop = FALSE]
normalized_table <- data.frame(gene_id = rownames(normalized), gene = names(target_ids),
                               normalized, check.names = FALSE)
donor_effects <- do.call(rbind, lapply(names(target_ids), function(gene) {
  do.call(rbind, lapply(levels(sample_map$donor), function(donor) {
    donor_rows <- sample_map$donor == donor
    select_sample <- function(stimulus, treatment) {
      rownames(sample_map)[donor_rows & sample_map$stimulus == stimulus &
                             sample_map$treatment == treatment]
    }
    tgf_ratio <- log2((normalized[target_ids[[gene]], select_sample("TGFbeta", "siNNMT")] + 0.5) /
                        (normalized[target_ids[[gene]], select_sample("TGFbeta", "siControl")] + 0.5))
    baseline_ratio <- log2((normalized[target_ids[[gene]], select_sample("NoTreatment", "siNNMT")] + 0.5) /
                             (normalized[target_ids[[gene]], select_sample("NoTreatment", "siControl")] + 0.5))
    data.frame(gene = gene, donor = donor,
               log2_ratio_tgf_siNNMT_to_control = as.numeric(tgf_ratio),
               log2_ratio_baseline_siNNMT_to_control = as.numeric(baseline_ratio),
               difference_in_differences = as.numeric(tgf_ratio - baseline_ratio))
  }))
}))

atomic_write_csv(sample_map, file.path(output_dir, "sample-mapping.csv"))
atomic_write_csv(target_results[, c("gene", "gene_id", "baseMean", "log2FoldChange", "lfcSE",
                                    "ci95_low", "ci95_high", "pvalue", "padj",
                                    "padj_two_targets")],
                  file.path(output_dir, "interaction-results.csv"))
atomic_write_csv(normalized_table, file.path(output_dir, "normalized-target-counts.csv"))
atomic_write_csv(donor_effects, file.path(output_dir, "paired-donor-interactions.csv"))
atomic_write_csv(data.frame(sample = colnames(count_matrix), donor = sample_map$donor,
                            stimulus = sample_map$stimulus, treatment = sample_map$treatment,
                            filtered_feature_count_sum = colSums(count_matrix),
                            size_factor = sizeFactors(dds)),
                  file.path(output_dir, "library-qc.csv"))
writeLines(c(paste("R", getRversion()), paste("Bioconductor", BiocManager::version()),
             paste("DESeq2", packageVersion("DESeq2")), paste("signature", signature),
             paste("interaction_coefficient", interaction_names),
             paste("counts_sha256", input_hashes[["counts"]]),
             paste("sdrf_sha256", input_hashes[["sdrf"]]),
             paste("model_cache", normalizePath(model_path)),
             paste("contrast_cache", normalizePath(contrast_path))),
           file.path(output_dir, "run-info.txt"))
cat("Completed one donor-blocked TGF-beta by siRNA interaction contrast; cache signature:",
    signature, "\n")
