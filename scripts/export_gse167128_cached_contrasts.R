#!/usr/bin/env Rscript

args <- commandArgs(trailingOnly = TRUE)
if (length(args) != 3) stop("Usage: export_gse167128_cached_contrasts.R CACHE_DIR GENE_IDS OUTPUT_GZ")
cache_dir <- args[[1]]
gene_ids <- readLines(args[[2]], warn = FALSE)
output_path <- args[[3]]
files <- sort(list.files(cache_dir, pattern = "^primary-contrast-.*\\.rds$", full.names = TRUE, recursive = TRUE))
if (length(files) != 55) stop("Expected exactly 55 cached primary contrasts, found ", length(files))
if (anyDuplicated(gene_ids)) stop("Gene ID list contains duplicates")
rows <- vector("list", length(files))
for (i in seq_along(files)) {
  name <- basename(files[[i]])
  key <- sub("^primary-contrast-(.*)\\.rds$", "\\1", name)
  split_at <- regexpr("-", key, fixed = TRUE)[[1]]
  if (split_at < 1) stop("Cannot parse run and condition from cache name: ", name)
  run <- substr(key, 1, split_at - 1)
  condition <- substr(key, split_at + 1, nchar(key))
  result <- readRDS(files[[i]])
  if (!is.data.frame(result) || !all(c("log2FoldChange", "padj") %in% names(result))) {
    stop("Unexpected cached result format: ", name)
  }
  selected <- intersect(gene_ids, rownames(result))
  rows[[i]] <- data.frame(
    run = run,
    condition = condition,
    gene_id = selected,
    log2FoldChange = result[selected, "log2FoldChange"],
    padj = result[selected, "padj"],
    stringsAsFactors = FALSE
  )
}
output <- do.call(rbind, rows)
dir.create(dirname(output_path), recursive = TRUE, showWarnings = FALSE)
con <- gzfile(output_path, open = "wt")
write.csv(output, con, row.names = FALSE, na = "")
close(con)
cat("Exported", nrow(output), "cached gene-condition rows from", length(files), "contrasts. No models or contrasts were fitted.\n")
