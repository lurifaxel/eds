#!/usr/bin/env Rscript

suppressPackageStartupMessages({
  library(DESeq2)
  library(jsonlite)
})

args <- commandArgs(trailingOnly = TRUE)
counts_path <- if (length(args) >= 1) args[[1]] else
  "data/geo/GSE264169-mapping/GSE264169_cil_rnaseq2.txt.gz"
mapping_path <- if (length(args) >= 2) args[[2]] else
  "research/gse264169-cilengitide-target-cpm.json"
output_dir <- if (length(args) >= 3) args[[3]] else
  "research/gse264169-results"
dir.create(output_dir, recursive = TRUE, showWarnings = FALSE)

if (as.character(packageVersion("DESeq2")) != "1.38.3") {
  stop("Expected DESeq2 1.38.3 from Bioconductor 3.16")
}
if (as.character(getRversion()) != "4.2.2") {
  stop("Expected R 4.2.2 for this recorded analysis environment")
}
if (as.character(BiocManager::version()) != "3.16") {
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

atomic_write_json <- function(value, path) {
  temp_path <- tempfile(pattern = paste0(basename(path), "."), tmpdir = dirname(path))
  on.exit(unlink(temp_path), add = TRUE)
  write_json(value, temp_path, auto_unbox = TRUE, pretty = TRUE, digits = NA)
  if (!file.rename(temp_path, path)) stop("Could not atomically write ", path)
}

mapping_artifact <- fromJSON(mapping_path, simplifyVector = TRUE)
mapping <- mapping_artifact$sample_mapping
if (nrow(mapping) != 12 || anyDuplicated(mapping$count_column) || anyDuplicated(mapping$gsm)) {
  stop("Expected 12 unique count columns with one-to-one GEO sample mappings")
}
if (sha256(counts_path) != mapping_artifact$count_file_sha256) {
  stop("Count-file SHA-256 differs from mapping artifact")
}

expected_groups <- c("WT vehicle", "Col5a1 CKO vehicle", "Col5a1 CKO cilengitide")
if (!setequal(unique(mapping$group), expected_groups)) stop("Unexpected treatment group labels")
sample_order <- mapping$count_column
counts_table <- read.delim(gzfile(counts_path), check.names = FALSE,
                           stringsAsFactors = FALSE, na.strings = character())
if (!identical(names(counts_table)[-1], sample_order)) {
  stop("Count-column order differs from the verified mapping artifact")
}
if (anyDuplicated(counts_table[[1]]) || nrow(counts_table) != 22831) {
  stop("Unexpected or duplicated gene-symbol rows")
}
rownames_counts <- counts_table[[1]]
if (anyNA(rownames_counts) || any(!nzchar(rownames_counts))) {
  stop("Count table contains missing gene symbols")
}
count_matrix <- as.matrix(counts_table[, -1, drop = FALSE])
storage.mode(count_matrix) <- "integer"
rownames(count_matrix) <- rownames_counts
if (anyNA(count_matrix) || any(count_matrix < 0)) stop("Counts must be nonnegative integers")
if (!all(c("Col5a1", "Col5a2") %in% rownames(count_matrix))) {
  stop("Direct mouse collagen V targets are missing")
}

group <- factor(mapping$group, levels = expected_groups)
names(group) <- mapping$count_column
model_matrix <- model.matrix(~ group)
if (qr(model_matrix)$rank != ncol(model_matrix)) stop("Prespecified group model is rank deficient")
group_sizes <- table(group)
if (any(group_sizes != 4L)) stop("Expected four samples per verified group")

script_arg <- grep("^--file=", commandArgs(), value = TRUE)
script_path <- if (length(script_arg)) sub("^--file=", "", script_arg[[1]]) else
  "scripts/analyze_gse264169_cilengitide.R"
cache_key <- paste(
  sha256(counts_path), sha256(mapping_path), sha256(script_path),
  as.character(packageVersion("DESeq2")), as.character(packageVersion("jsonlite")),
  as.character(getRversion()),
  sep = "-"
)
cache_dir <- file.path(output_dir, "cache", cache_key)
dir.create(cache_dir, recursive = TRUE, showWarnings = FALSE)

cached_rds <- function(name, compute) {
  path <- file.path(cache_dir, paste0(name, ".rds"))
  if (file.exists(path)) return(readRDS(path))
  value <- compute()
  atomic_save_rds(value, path)
  value
}

model_path <- file.path(cache_dir, "deseq2-model.rds")
dds <- cached_rds("deseq2-model", function() {
  col_data <- data.frame(group = group, row.names = names(group))
  dds <- DESeqDataSetFromMatrix(
    countData = count_matrix,
    colData = col_data,
    design = ~ group
  )
  dds <- dds[rowSums(counts(dds)) > 1, ]
  DESeq(dds, quiet = TRUE)
})
atomic_save_rds(list(stage = "model fitted", cache_key = cache_key,
                     model_path = model_path), file.path(cache_dir, "progress.rds"))

contrast <- cached_rds("cilengitide-vs-vehicle", function() {
  results(
    dds,
    contrast = c("group", "Col5a1 CKO cilengitide", "Col5a1 CKO vehicle"),
    alpha = 0.05,
    independentFiltering = TRUE,
    pAdjustMethod = "BH"
  )
})
atomic_save_rds(list(stage = "single prespecified contrast completed",
                     cache_key = cache_key), file.path(cache_dir, "progress.rds"))

target_rows <- match(c("Col5a1", "Col5a2"), rownames(contrast))
if (anyNA(target_rows)) stop("A prespecified collagen V gene was filtered or absent")
normalized <- counts(dds, normalized = TRUE)
target_results <- lapply(seq_along(target_rows), function(i) {
  gene <- c("Col5a1", "Col5a2")[[i]]
  row <- contrast[target_rows[[i]], , drop = FALSE]
  list(
    gene = gene,
    base_mean = unname(row$baseMean),
    log2_fold_change = unname(row$log2FoldChange),
    standard_error = unname(row$lfcSE),
    statistic = unname(row$stat),
    p_value = unname(row$pvalue),
    padj_bh = unname(row$padj),
    normalized_counts = as.list(setNames(
      as.numeric(normalized[gene, mapping$count_column]), mapping$count_column
    ))
  )
})

provenance <- list(
  accession = "GSE264169",
  contrast = "Col5a1 CKO cilengitide versus Col5a1 CKO vehicle",
  design = "~ group across WT vehicle, CKO vehicle, and CKO cilengitide",
  biological_unit_n = as.list(setNames(as.integer(group_sizes), names(group_sizes))),
  genes_tested = nrow(contrast),
  count_file_sha256 = sha256(counts_path),
  mapping_artifact_sha256 = sha256(mapping_path),
  analysis_script_sha256 = sha256(script_path),
  r_version = as.character(getRversion()),
  bioconductor_version = "3.16",
  deseq2_version = as.character(packageVersion("DESeq2")),
  jsonlite_version = as.character(packageVersion("jsonlite")),
  gene_filter = "rowSums(raw integer counts) > 1",
  multiple_testing = "DESeq2 default independent filtering; Benjamini-Hochberg adjustment",
  target_results = target_results,
  interpretation = paste(
    "Mouse day-14 bulk wound RNA association only; not human cEDS,",
    "protein, fibril, functional, or causal treatment evidence."
  )
)
atomic_write_json(provenance, file.path(output_dir, "cilengitide-collagen-v-deseq2.json"))
writeLines(capture.output(sessionInfo()), file.path(output_dir, "sessionInfo.txt"))
cat("Completed one prespecified contrast; cache:", cache_dir, "\n")
