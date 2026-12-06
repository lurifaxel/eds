#!/usr/bin/env Rscript

suppressPackageStartupMessages(library(DESeq2))

args <- commandArgs(trailingOnly = TRUE)
counts_dir <- if (length(args) >= 1) args[[1]] else "data/geo/GSE182515"
output_dir <- if (length(args) >= 2) args[[2]] else "research/gse182515-results"
panel_path <- if (length(args) >= 3) args[[3]] else "research/gse182515-gene-panel.csv"

if (as.character(getRversion()) != "4.2.2") stop("Expected R 4.2.2")
if (as.character(packageVersion("DESeq2")) != "1.38.3") {
  stop("Expected DESeq2 1.38.3 from Bioconductor 3.16")
}
if (!requireNamespace("BiocManager", quietly = TRUE) ||
    as.character(BiocManager::version()) != "3.16") {
  stop("Expected Bioconductor 3.16")
}

dir.create(output_dir, recursive = TRUE, showWarnings = FALSE)
cache_dir <- file.path(output_dir, "cache")
dir.create(cache_dir, recursive = TRUE, showWarnings = FALSE)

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

find_one <- function(pattern) {
  matches <- list.files(counts_dir, pattern = pattern, full.names = TRUE)
  if (length(matches) != 1L) stop("Expected one input matching ", pattern)
  matches[[1]]
}

foxf2_path <- find_one("^GSE182515_rawcounts_FOXF2\\.csv\\..*\\.gz$")
mkx_path <- find_one("^GSE182515_rawcounts_MKX\\.csv\\..*\\.gz$")
panel <- read.csv(panel_path, stringsAsFactors = FALSE, check.names = FALSE)
if (!identical(names(panel), c("symbol", "ensembl_gene_id", "category")) ||
    anyDuplicated(panel$ensembl_gene_id)) stop("Unexpected or duplicated gene panel IDs")

read_counts <- function(path) {
  table <- read.csv(gzfile(path), check.names = FALSE, stringsAsFactors = FALSE)
  if (ncol(table) != 7L) stop("Expected one ID column and six sample columns: ", path)
  names(table)[1] <- "gene_id"
  if (anyNA(table$gene_id) || any(!nzchar(table$gene_id)) || anyDuplicated(table$gene_id)) {
    stop("Gene identifiers must be present and unique: ", path)
  }
  values <- as.matrix(table[, -1, drop = FALSE])
  if (!is.numeric(values) || anyNA(values) || any(!is.finite(values)) ||
      any(values < 0) || any(values != floor(values))) {
    stop("Counts must be finite nonnegative integers: ", path)
  }
  storage.mode(values) <- "integer"
  rownames(values) <- table$gene_id
  values
}

foxf2 <- read_counts(foxf2_path)
mkx <- read_counts(mkx_path)
if (!identical(rownames(foxf2), rownames(mkx))) stop("Count files have different gene IDs or order")
if (!identical(colnames(foxf2)[4:6], colnames(mkx)[4:6]) ||
    !identical(foxf2[, 4:6, drop = FALSE], mkx[, 4:6, drop = FALSE])) {
  stop("Shared scrambled controls differ; do not deduplicate or fit")
}

alias <- c("HaPri", "JaRho", "ToFi")
expected_foxf2 <- paste0(alias, "_F_sorted.bam")
expected_mkx <- paste0(alias, "_M_sorted.bam")
expected_control <- paste0(alias, "_S_sorted.bam")
if (!identical(colnames(foxf2), c(expected_foxf2, expected_control)) ||
    !identical(colnames(mkx), c(expected_mkx, expected_control))) {
  stop("Unexpected count-table sample aliases or ordering")
}

counts <- cbind(foxf2[, 4:6, drop = FALSE], foxf2[, 1:3, drop = FALSE],
                mkx[, 1:3, drop = FALSE])
sample_map <- data.frame(
  sample = colnames(counts), donor_alias = c(alias, alias, alias),
  condition = c(rep("Scrambled", 3), rep("FOXF2", 3), rep("MKX", 3)),
  source = c(rep("shared control, retained from FOXF2 table", 3),
             rep("FOXF2 count table", 3), rep("MKX count table", 3)),
  stringsAsFactors = FALSE
)
sample_map$donor <- factor(sample_map$donor_alias, levels = alias)
sample_map$condition <- factor(sample_map$condition,
                               levels = c("Scrambled", "FOXF2", "MKX"))
if (nrow(sample_map) != 9L || any(table(sample_map$donor, sample_map$condition) != 1L)) {
  stop("Expected one sample per donor alias and condition")
}
if (qr(model.matrix(~ donor + condition, sample_map))$rank != 5L) {
  stop("Donor-blocked design is rank deficient")
}
targets <- c(COL5A1 = "ENSG00000130635", COL5A2 = "ENSG00000204262")
perturbation_targets <- c(FOXF2 = "ENSG00000137273", MKX = "ENSG00000150051")
if (!all(c(unname(targets), unname(perturbation_targets)) %in% rownames(counts))) {
  stop("A prespecified collagen or knockdown check row is absent")
}
raw_counts <- counts
raw_library_totals <- colSums(raw_counts)
keep <- rowSums(counts >= 10L) >= 2L
counts <- counts[keep, , drop = FALSE]
if (!all(unname(targets) %in% rownames(counts))) stop("A target failed the fixed count filter")

atomic_write_csv(sample_map, file.path(output_dir, "sample-map.csv"))
input_hashes <- c(foxf2 = sha256(foxf2_path), mkx = sha256(mkx_path),
                  panel = sha256(panel_path))
script_path <- sub("^--file=", "", grep("^--file=", commandArgs(), value = TRUE)[1])
if (is.na(script_path) || !file.exists(script_path)) stop("Cannot identify analysis script path")
signature_payload <- paste(c(input_hashes, script = sha256(script_path),
                             R = as.character(getRversion()),
                             DESeq2 = as.character(packageVersion("DESeq2"))),
                           collapse = "\n")
signature_file <- tempfile(tmpdir = cache_dir)
writeChar(signature_payload, signature_file, eos = NULL)
signature <- sha256(signature_file)
unlink(signature_file)
fit_path <- file.path(cache_dir, paste0("model-", signature, ".rds"))

if (file.exists(fit_path)) {
  fit <- readRDS(fit_path)
  if (!identical(fit$signature, signature)) stop("Cached model signature mismatch")
} else {
  dds <- DESeqDataSetFromMatrix(countData = counts, colData = sample_map,
                                design = ~ donor + condition)
  dds <- DESeq(dds, quiet = TRUE)
  fit <- list(signature = signature, dds = dds, input_hashes = input_hashes)
  atomic_save_rds(fit, fit_path)
}
dds <- fit$dds

contrasts <- list(foxf2 = c("condition", "FOXF2", "Scrambled"),
                  mkx = c("condition", "MKX", "Scrambled"))
all_results <- list()
for (label in names(contrasts)) {
  contrast_path <- file.path(cache_dir, paste0("contrast-", label, "-", signature, ".rds"))
  if (file.exists(contrast_path)) {
    result <- readRDS(contrast_path)
  } else {
    result <- results(dds, contrast = contrasts[[label]])
    atomic_save_rds(result, contrast_path)
  }
  all_results[[label]] <- result
  table <- as.data.frame(result)
  table$gene_id <- rownames(table)
  table$log2fc_ci_low <- table$log2FoldChange - 1.96 * table$lfcSE
  table$log2fc_ci_high <- table$log2FoldChange + 1.96 * table$lfcSE
  table$panel_symbol <- panel$symbol[match(table$gene_id, panel$ensembl_gene_id)]
  table$panel_category <- panel$category[match(table$gene_id, panel$ensembl_gene_id)]
  atomic_write_csv(table, file.path(output_dir, paste0(label, "-all-genes.csv")))
}

normalized <- counts(dds, normalized = TRUE)
normalized_table <- data.frame(gene_id = rownames(normalized), normalized,
                               check.names = FALSE)
atomic_write_csv(normalized_table, file.path(output_dir, "normalized-counts.csv"))
panel_counts <- normalized[intersect(panel$ensembl_gene_id, rownames(normalized)), , drop = FALSE]
panel_table <- data.frame(gene_id = rownames(panel_counts), panel_counts,
                          check.names = FALSE)
panel_table$symbol <- panel$symbol[match(panel_table$gene_id, panel$ensembl_gene_id)]
panel_table$category <- panel$category[match(panel_table$gene_id, panel$ensembl_gene_id)]
atomic_write_csv(panel_table, file.path(output_dir, "panel-normalized-counts.csv"))

panel_contrasts <- do.call(rbind, lapply(names(all_results), function(label) {
  result <- as.data.frame(all_results[[label]])
  result$gene_id <- rownames(result)
  result <- result[result$gene_id %in% panel$ensembl_gene_id, , drop = FALSE]
  result$contrast <- label
  result$symbol <- panel$symbol[match(result$gene_id, panel$ensembl_gene_id)]
  result$category <- panel$category[match(result$gene_id, panel$ensembl_gene_id)]
  result$ci_low <- result$log2FoldChange - 1.96 * result$lfcSE
  result$ci_high <- result$log2FoldChange + 1.96 * result$lfcSE
  result[, c("contrast", "symbol", "gene_id", "category", "baseMean",
             "log2FoldChange", "lfcSE", "ci_low", "ci_high", "pvalue", "padj")]
}))
atomic_write_csv(panel_contrasts, file.path(output_dir, "panel-contrasts.csv"))

donor_ratios <- do.call(rbind, lapply(names(targets), function(symbol) {
  do.call(rbind, lapply(c("FOXF2", "MKX"), function(condition) {
    do.call(rbind, lapply(alias, function(donor) {
      treated <- sample_map$sample[sample_map$donor_alias == donor &
                                     sample_map$condition == condition]
      control <- sample_map$sample[sample_map$donor_alias == donor &
                                     sample_map$condition == "Scrambled"]
      data.frame(symbol = symbol, gene_id = targets[[symbol]], condition = condition,
                 donor_alias = donor, treated_normalized_count = normalized[targets[[symbol]], treated],
                 control_normalized_count = normalized[targets[[symbol]], control],
                 log2_normalized_ratio = log2(normalized[targets[[symbol]], treated] /
                                                normalized[targets[[symbol]], control]))
    }))
  }))
}))
atomic_write_csv(donor_ratios, file.path(output_dir, "collagen-v-donor-ratios.csv"))

panel_donor_ratios <- do.call(rbind, lapply(intersect(panel$ensembl_gene_id, rownames(normalized)), function(gene_id) {
  do.call(rbind, lapply(c("FOXF2", "MKX"), function(condition) {
    do.call(rbind, lapply(alias, function(donor) {
      treated <- sample_map$sample[sample_map$donor_alias == donor &
                                     sample_map$condition == condition]
      control <- sample_map$sample[sample_map$donor_alias == donor &
                                     sample_map$condition == "Scrambled"]
      data.frame(gene_id = gene_id,
                 symbol = panel$symbol[match(gene_id, panel$ensembl_gene_id)],
                 category = panel$category[match(gene_id, panel$ensembl_gene_id)],
                 condition = condition, donor_alias = donor,
                 deseq2_log2_ratio = log2(normalized[gene_id, treated] /
                                            normalized[gene_id, control]),
                 library_size_cpm_log2_ratio = log2(
                   (raw_counts[gene_id, treated] / raw_library_totals[[treated]]) /
                     (raw_counts[gene_id, control] / raw_library_totals[[control]])))
    }))
  }))
}))
atomic_write_csv(panel_donor_ratios, file.path(output_dir, "panel-donor-ratios.csv"))
panel_filter <- data.frame(symbol = panel$symbol, gene_id = panel$ensembl_gene_id,
                           category = panel$category,
                           retained = panel$ensembl_gene_id %in% rownames(normalized),
                           total_raw_count = vapply(panel$ensembl_gene_id, function(gene_id) {
                             if (gene_id %in% rownames(raw_counts)) sum(raw_counts[gene_id, ]) else NA_real_
                           }, numeric(1)))
atomic_write_csv(panel_filter, file.path(output_dir, "panel-filter-status.csv"))

qc <- data.frame(sample = colnames(counts), donor_alias = sample_map$donor_alias,
                 condition = as.character(sample_map$condition),
                 raw_library_total = raw_library_totals,
                 size_factor = sizeFactors(dds), check.names = FALSE)
all_targets <- c(targets, perturbation_targets)
for (target_name in names(all_targets)) {
  qc[[paste0(target_name, "_normalized_count")]] <- normalized[all_targets[[target_name]], ]
}
atomic_write_csv(qc, file.path(output_dir, "sample-qc.csv"))

pca <- prcomp(t(assay(vst(dds, blind = FALSE))), scale. = FALSE)
pca_table <- data.frame(sample = rownames(pca$x), PC1 = pca$x[, 1], PC2 = pca$x[, 2],
                        donor_alias = sample_map$donor_alias,
                        condition = as.character(sample_map$condition))
atomic_write_csv(pca_table, file.path(output_dir, "pca-scores.csv"))

target_rows <- do.call(rbind, lapply(names(contrasts), function(label) {
  result <- all_results[[label]]
  data.frame(contrast = label, symbol = names(targets), gene_id = unname(targets),
             baseMean = result[unname(targets), "baseMean"],
             log2FoldChange = result[unname(targets), "log2FoldChange"],
             lfcSE = result[unname(targets), "lfcSE"],
             ci_low = result[unname(targets), "log2FoldChange"] - 1.96 * result[unname(targets), "lfcSE"],
             ci_high = result[unname(targets), "log2FoldChange"] + 1.96 * result[unname(targets), "lfcSE"],
             pvalue = result[unname(targets), "pvalue"],
             padj = result[unname(targets), "padj"], row.names = NULL)
}))
atomic_write_csv(target_rows, file.path(output_dir, "collagen-v-targets.csv"))

knockdown_rows <- do.call(rbind, lapply(names(contrasts), function(label) {
  result <- all_results[[label]]
  data.frame(contrast = label, symbol = names(perturbation_targets),
             gene_id = unname(perturbation_targets),
             baseMean = result[unname(perturbation_targets), "baseMean"],
             log2FoldChange = result[unname(perturbation_targets), "log2FoldChange"],
             lfcSE = result[unname(perturbation_targets), "lfcSE"],
             ci_low = result[unname(perturbation_targets), "log2FoldChange"] - 1.96 * result[unname(perturbation_targets), "lfcSE"],
             ci_high = result[unname(perturbation_targets), "log2FoldChange"] + 1.96 * result[unname(perturbation_targets), "lfcSE"],
             pvalue = result[unname(perturbation_targets), "pvalue"],
             padj = result[unname(perturbation_targets), "padj"], row.names = NULL)
}))
atomic_write_csv(knockdown_rows, file.path(output_dir, "knockdown-targets.csv"))

writeLines(c(paste("R", getRversion()), paste("Bioconductor", BiocManager::version()),
             paste("DESeq2", packageVersion("DESeq2")), paste("signature", signature),
             paste("retained_features", nrow(counts)), paste("samples", ncol(counts)),
             paste("model", "~ donor + condition"),
             paste("contrasts", "FOXF2 vs Scrambled; MKX vs Scrambled"),
             paste("input_hashes", paste(names(input_hashes), input_hashes, collapse = ";"))),
           file.path(output_dir, "run-info.txt"))
writeLines(trimws(capture.output(sessionInfo()), which = "right"),
           file.path(output_dir, "sessionInfo.txt"))
cat("Completed two contrasts from one donor-blocked DESeq2 model.\n")
cat("Signature:", signature, "\n")
