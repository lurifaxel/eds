#!/usr/bin/env Rscript

suppressPackageStartupMessages(library(DESeq2))
args <- commandArgs(trailingOnly = TRUE)
data_dir <- if (length(args) >= 1) args[[1]] else "data/geo/GSE246562"
output_dir <- if (length(args) >= 2) args[[2]] else "research/gse246562-results"
panel_path <- if (length(args) >= 3) args[[3]] else "research/gse246562-gene-panel.csv"

if (as.character(getRversion()) != "4.2.2") stop("Expected R 4.2.2")
if (as.character(packageVersion("DESeq2")) != "1.38.3") stop("Expected DESeq2 1.38.3")
if (!requireNamespace("BiocManager", quietly = TRUE) ||
    as.character(BiocManager::version()) != "3.16") stop("Expected Bioconductor 3.16")

dir.create(output_dir, recursive = TRUE, showWarnings = FALSE)
cache_dir <- file.path(output_dir, "cache")
dir.create(cache_dir, recursive = TRUE, showWarnings = FALSE)
sha256 <- function(path) {
  out <- system2("shasum", c("-a", "256", path), stdout = TRUE)
  if (!length(out) || !grepl("^[[:xdigit:]]{64} ", out[[1]])) stop("SHA-256 failed: ", path)
  sub(" .*", "", out[[1]])
}
atomic_save_rds <- function(value, path) {
  tmp <- tempfile(tmpdir = dirname(path))
  on.exit(unlink(tmp), add = TRUE)
  saveRDS(value, tmp)
  if (!file.rename(tmp, path)) stop("Could not save ", path)
}
atomic_write_csv <- function(value, path) {
  tmp <- tempfile(tmpdir = dirname(path), fileext = if (grepl("\\.gz$", path)) ".csv.gz" else ".csv")
  on.exit(unlink(tmp), add = TRUE)
  if (grepl("\\.gz$", path)) {
    connection <- gzfile(tmp, open = "wt")
    write.csv(value, connection, row.names = FALSE, na = "")
    close(connection)
  } else {
    write.csv(value, tmp, row.names = FALSE, na = "")
  }
  if (!file.rename(tmp, path)) stop("Could not write ", path)
}

counts_path <- file.path(data_dir, "GSE246562_All_Probes_Raw_counts.csv.gz")
soft_path <- file.path(data_dir, "GSE246562_family.soft.gz")
if (!file.exists(counts_path) || !file.exists(soft_path)) stop("Run scripts/fetch_gse246562.py first")
tab <- read.csv(gzfile(counts_path), check.names = FALSE, stringsAsFactors = FALSE)
panel <- read.csv(panel_path, stringsAsFactors = FALSE)
if (!identical(names(panel), c("symbol", "ensembl_gene_id", "category", "role")) ||
    anyDuplicated(panel$ensembl_gene_id)) stop("Invalid fixed panel")

# Explicitly map count-table columns to GEO-confirmed donor pairs.
map <- data.frame(
  sample = c("N1 8kPa", "N1 214kPa", "N2 8kPa", "N2 214kPa", "N3 8kPa", "N3 214kPa",
             "K1 8kPa", "K1 214kPa", "K2 8kPa", "K2 214kPa", "K3 8kPa", "K3 214kPa"),
  gsm = c("GSM7871595", "GSM7871596", "GSM7871597", "GSM7871598", "GSM7871599", "GSM7871600",
          "GSM7871601", "GSM7871602", "GSM7871603", "GSM7871604", "GSM7871605", "GSM7871606"),
  group = rep(c("normal", "keloid"), each = 6),
  donor = rep(c("N1", "N2", "N3", "K1", "K2", "K3"), each = 2),
  stiffness = rep(c("soft", "stiff"), 6), stringsAsFactors = FALSE)
if (!all(map$sample %in% names(tab)) || anyDuplicated(map$sample)) stop("Count columns do not match frozen sample map")
if (!all(tab$Type == "gene") || anyNA(tab$ID) || any(!nzchar(tab$ID))) stop("Expected mapped gene features")
raw <- as.matrix(tab[, map$sample, drop = FALSE])
if (!is.numeric(raw) || anyNA(raw) || any(!is.finite(raw)) || any(raw < 0) || any(raw != floor(raw))) {
  stop("Count values must be finite nonnegative integers")
}
storage.mode(raw) <- "integer"
# Keep only unambiguous one-row-per-Ensembl-ID features for gene-level inference.
id_freq <- table(tab$ID)
keep_unique <- !(tab$ID %in% names(id_freq[id_freq > 1]))
if (anyDuplicated(tab$ID[keep_unique])) stop("Unique Ensembl ID filter failed")
unique_counts <- raw[keep_unique, , drop = FALSE]
rownames(unique_counts) <- tab$ID[keep_unique]
feature_map <- data.frame(gene_id = tab$ID[keep_unique], symbol = tab$Feature[keep_unique],
                          source_row = tab$Probe[keep_unique], stringsAsFactors = FALSE)
if (any(!panel$ensembl_gene_id %in% rownames(unique_counts))) stop("Fixed panel target missing after unique-ID filter")

all_results <- list()
all_qc <- list()
all_donor <- list()
for (group_name in c("normal", "keloid")) {
  sm <- map[map$group == group_name, , drop = FALSE]
  sm$donor <- factor(sm$donor)
  sm$stiffness <- factor(sm$stiffness, levels = c("soft", "stiff"))
  if (any(table(sm$donor, sm$stiffness) != 1L)) stop("Expected one soft and one stiff sample per donor")
  if (qr(model.matrix(~ donor + stiffness, sm))$rank != 4L) stop("Donor-blocked design is not full rank")
  counts <- unique_counts[, sm$sample, drop = FALSE]
  library_totals <- colSums(counts)
  keep <- rowSums(counts >= 10L) >= 2L
  counts <- counts[keep, , drop = FALSE]
  if (!all(panel$ensembl_gene_id %in% rownames(counts))) stop("Fixed panel gene failed count filter")
  input_hashes <- c(counts = sha256(counts_path), metadata = sha256(soft_path), panel = sha256(panel_path))
  script <- sub("^--file=", "", grep("^--file=", commandArgs(), value = TRUE)[1])
  if (is.na(script) || !file.exists(script)) stop("Cannot identify analysis script")
  payload <- paste(c(input_hashes, script = sha256(script), group = group_name,
                     R = as.character(getRversion()), DESeq2 = as.character(packageVersion("DESeq2"))),
                   collapse = "\n")
  tmp <- tempfile(tmpdir = cache_dir); writeChar(payload, tmp, eos = NULL)
  signature <- sha256(tmp); unlink(tmp)
  fit_path <- file.path(cache_dir, paste0("model-", group_name, "-", signature, ".rds"))
  if (file.exists(fit_path)) {
    fit <- readRDS(fit_path)
    if (!identical(fit$signature, signature)) stop("Cached model signature mismatch")
  } else {
    dds <- DESeqDataSetFromMatrix(countData = counts, colData = sm, design = ~ donor + stiffness)
    dds <- DESeq(dds, quiet = TRUE)
    fit <- list(signature = signature, dds = dds, input_hashes = input_hashes,
                group = group_name, keep = keep, excluded_ambiguous_ids = sum(!keep_unique))
    atomic_save_rds(fit, fit_path)
  }
  dds <- fit$dds
  contrast_path <- file.path(cache_dir, paste0("contrast-", group_name, "-", signature, ".rds"))
  if (file.exists(contrast_path)) result <- readRDS(contrast_path) else {
    result <- results(dds, contrast = c("stiffness", "stiff", "soft"))
    atomic_save_rds(result, contrast_path)
  }
  res <- as.data.frame(result)
  res$gene_id <- rownames(res)
  res$symbol <- feature_map$symbol[match(res$gene_id, feature_map$gene_id)]
  res$ci_low <- res$log2FoldChange - 1.96 * res$lfcSE
  res$ci_high <- res$log2FoldChange + 1.96 * res$lfcSE
  res$group <- group_name
  atomic_write_csv(res, file.path(output_dir, paste0(group_name, "-all-genes.csv.gz")))
  panel_res <- res[match(panel$ensembl_gene_id, res$gene_id), , drop = FALSE]
  panel_res$panel_symbol <- panel$symbol
  panel_res$category <- panel$category
  panel_res$role <- panel$role
  atomic_write_csv(panel_res[, c("group", "panel_symbol", "gene_id", "category", "role", "baseMean",
                                 "log2FoldChange", "lfcSE", "ci_low", "ci_high", "pvalue", "padj")],
                   file.path(output_dir, paste0(group_name, "-panel-results.csv")))
  norm <- counts(dds, normalized = TRUE)
  norm_panel <- norm[panel$ensembl_gene_id, , drop = FALSE]
  donor_rows <- do.call(rbind, lapply(seq_len(nrow(panel)), function(i) {
    do.call(rbind, lapply(levels(sm$donor), function(donor_name) {
      soft_sample <- sm$sample[sm$donor == donor_name & sm$stiffness == "soft"]
      stiff_sample <- sm$sample[sm$donor == donor_name & sm$stiffness == "stiff"]
      a <- norm_panel[i, soft_sample]; b <- norm_panel[i, stiff_sample]
      data.frame(group = group_name, symbol = panel$symbol[i], gene_id = panel$ensembl_gene_id[i],
                 category = panel$category[i], donor = donor_name,
                 soft_normalized = a, stiff_normalized = b,
                 log2_stiff_vs_soft = log2(b / a), stringsAsFactors = FALSE)
    }))
  }))
  atomic_write_csv(donor_rows, file.path(output_dir, paste0(group_name, "-donor-effects.csv")))
  all_results[[group_name]] <- res
  all_donor[[group_name]] <- donor_rows
  all_qc[[group_name]] <- data.frame(group = group_name, sample = sm$sample, gsm = sm$gsm,
                                     donor = sm$donor, stiffness = sm$stiffness,
                                     raw_library_total = library_totals, size_factor = sizeFactors(dds),
                                     retained_unique_genes = nrow(counts),
                                     excluded_duplicate_id_rows = sum(!keep_unique),
                                     stringsAsFactors = FALSE)
}
atomic_write_csv(do.call(rbind, all_qc), file.path(output_dir, "library-qc.csv"))
atomic_write_csv(do.call(rbind, all_donor), file.path(output_dir, "panel-donor-effects.csv"))
atomic_write_csv(map, file.path(output_dir, "sample-map.csv"))
writeLines(c("GSE246562 paired donor analysis", "R 4.2.2", "Bioconductor 3.16", "DESeq2 1.38.3",
             "Separate models: normal and keloid; design ~ donor + stiffness",
             "Contrasts: stiff 214 kPa vs soft 8 kPa, 24 h",
             "Primary: normal donors; secondary: keloid donors",
             "Unique Ensembl gene IDs only; rows with duplicated IDs excluded, not summed",
             "Filter: at least 10 counts in at least two libraries per group",
             "DESeq2 default Wald test, independent filtering, BH adjustment",
             paste("Input SHA256 counts:", sha256(counts_path)),
             paste("Input SHA256 metadata:", sha256(soft_path)),
             paste("Input SHA256 panel:", sha256(panel_path))),
           file.path(output_dir, "run-info.txt"))
cat("Completed two donor-blocked fits; cached models and contrasts.\n")
