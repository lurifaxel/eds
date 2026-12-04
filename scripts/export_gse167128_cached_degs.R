args <- commandArgs(trailingOnly = TRUE)
if (length(args) != 2) stop("Usage: Rscript export_gse167128_cached_degs.R <cache-root> <output.csv>")
cache_root <- args[[1]]
output_path <- args[[2]]
files <- list.files(cache_root, pattern = "^primary-contrast-.*\\.rds$", recursive = TRUE, full.names = TRUE)
if (length(files) != 55) stop(sprintf("Expected 55 cached primary contrasts, found %d", length(files)))

rows <- lapply(files, function(path) {
  stem <- sub("\\.rds$", "", sub("^primary-contrast-", "", basename(path)))
  parts <- strsplit(stem, "-", fixed = TRUE)[[1]]
  if (length(parts) < 2) stop(sprintf("Cannot parse cached contrast name: %s", basename(path)))
  run <- parts[[1]]
  condition <- paste(parts[-1], collapse = "-")
  result <- readRDS(path)
  required <- c("log2FoldChange", "pvalue", "padj")
  if (!is.data.frame(result) || !all(required %in% names(result))) {
    stop(sprintf("Unexpected cached result format: %s", basename(path)))
  }
  selected <- which(!is.na(result$padj) & result$padj < 0.05)
  if (!length(selected)) return(NULL)
  data.frame(
    run = run,
    condition = condition,
    gene_id = rownames(result)[selected],
    log2FoldChange = result$log2FoldChange[selected],
    pvalue = result$pvalue[selected],
    padj = result$padj[selected],
    source_cache = basename(path),
    stringsAsFactors = FALSE
  )
})
rows <- Filter(Negate(is.null), rows)
if (!length(rows)) stop("No genes pass the prespecified padj < 0.05 token inclusion threshold")
output <- do.call(rbind, rows)
write.csv(output, output_path, row.names = FALSE, na = "")
cat(sprintf("cached_contrasts=%d significant_gene_condition_rows=%d unique_conditions=%d\n",
            length(files), nrow(output), length(unique(paste(output$run, output$condition)))))
