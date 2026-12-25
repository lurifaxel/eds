#!/usr/bin/env Rscript

suppressPackageStartupMessages(library(edgeR))

args <- commandArgs(trailingOnly = TRUE)
if (length(args) < 2L || length(args) > 3L) {
  stop("Usage: analyze_gse320602_tissue_origin.R COUNTS.txt.gz OUTPUT_DIR [EXPECTED_SHA256|-]", call. = FALSE)
}

canonical_path <- function(path) {
  if (file.exists(path) || dir.exists(path)) return(normalizePath(path, mustWork = TRUE))
  parent <- dirname(path)
  if (identical(parent, path)) stop("Cannot resolve output path.", call. = FALSE)
  resolved_parent <- canonical_path(parent)
  leaf <- basename(path)
  if (leaf == ".") return(resolved_parent)
  if (leaf == "..") return(dirname(resolved_parent))
  file.path(resolved_parent, leaf)
}

input_path <- normalizePath(args[[1]], mustWork = TRUE)
output_dir <- canonical_path(args[[2]])
script_arg <- grep("^--file=", commandArgs(), value = TRUE)
script_path <- normalizePath(sub("^--file=", "", script_arg[[1]]), mustWork = TRUE)
repo_root <- normalizePath(file.path(dirname(script_path), ".."), mustWork = TRUE)
output_abs <- output_dir
data_root <- canonical_path(file.path(repo_root, "data"))
inside_repo <- identical(output_abs, repo_root) || startsWith(output_abs, paste0(repo_root, .Platform$file.sep))
inside_data <- identical(output_abs, data_root) || startsWith(output_abs, paste0(data_root, .Platform$file.sep))
if (inside_repo && !inside_data) {
  stop("Use an output directory outside the repository or under ignored data/.", call. = FALSE)
}
if (inside_data) {
  ignored <- system2(
    "git",
    c("-C", shQuote(repo_root), "check-ignore", "-q", "--no-index", "--", shQuote(output_abs)),
    stdout = FALSE,
    stderr = FALSE
  )
  if (!is.null(ignored) && ignored != 0L) {
    stop("The output directory under data/ is not ignored by Git.", call. = FALSE)
  }
}
dir.create(output_dir, recursive = TRUE, showWarnings = FALSE)
if (!identical(normalizePath(output_dir, mustWork = TRUE), output_abs)) {
  stop("Output path changed during directory creation.", call. = FALSE)
}

required <- c(
  COL5A1 = "ENSG00000130635_COL5A1",
  COL5A2 = "ENSG00000204262_COL5A2",
  COL1A1 = "ENSG00000108821_COL1A1",
  COL1A2 = "ENSG00000164692_COL1A2",
  COL3A1 = "ENSG00000168542_COL3A1",
  DCN = "ENSG00000011465_DCN",
  LUM = "ENSG00000139329_LUM",
  FN1 = "ENSG00000115414_FN1"
)
fibrillar <- c("COL1A1", "COL1A2", "COL3A1")
threshold <- log2(1.2)
frozen_sha256 <- "68506284088fa89fc23bb9bfd78dddfedd918455689f41514d409d2d95fa903b"

sha256_file <- function(path) {
  shasum <- Sys.which("shasum")
  sha256sum <- Sys.which("sha256sum")
  if (nzchar(shasum)) {
    output <- system2(shasum, c("-a", "256", shQuote(path)), stdout = TRUE, stderr = TRUE)
  } else if (nzchar(sha256sum)) {
    output <- system2(sha256sum, shQuote(path), stdout = TRUE, stderr = TRUE)
  } else {
    stop("Need shasum or sha256sum to record source provenance.", call. = FALSE)
  }
  status <- attr(output, "status")
  if (!length(output) || (!is.null(status) && status != 0L)) {
    stop("Could not calculate input SHA-256.", call. = FALSE)
  }
  strsplit(trimws(output[[1]]), "[[:space:]]+")[[1]][[1]]
}

observed_sha256 <- sha256_file(input_path)
expected_sha256 <- if (length(args) == 3L) args[[3]] else frozen_sha256
if (expected_sha256 != "-" && !identical(observed_sha256, expected_sha256)) {
  stop("Input SHA-256 does not match the expected source checksum.", call. = FALSE)
}

counts_table <- read.delim(gzfile(input_path), check.names = FALSE, stringsAsFactors = FALSE)
if (!identical(names(counts_table)[[1]], "geneID") || ncol(counts_table) != 19L) {
  stop("Expected geneID and 18 sample columns.", call. = FALSE)
}
if (anyDuplicated(counts_table$geneID)) stop("Duplicate geneID values found.", call. = FALSE)
sample_names <- names(counts_table)[-1]
sample_rx <- "^(Dermal|Oral|Lung)_FB([1-3])_replicate_([12])$"
matches <- regexec(sample_rx, sample_names)
parts <- regmatches(sample_names, matches)
if (any(lengths(parts) != 4L)) stop("Unexpected or unmapped sample label.", call. = FALSE)
sample_map <- data.frame(
  sample = sample_names,
  tissue = vapply(parts, `[[`, character(1), 2),
  line = vapply(parts, `[[`, character(1), 3),
  replicate = vapply(parts, `[[`, character(1), 4),
  stringsAsFactors = FALSE
)
if (nrow(unique(sample_map[c("tissue", "line")])) != 9L ||
    any(table(sample_map$tissue) != 6L) ||
    any(table(sample_map[c("tissue", "line", "replicate")]) != 1L)) {
  stop("Expected three lines per tissue and one library per line-replicate label.", call. = FALSE)
}

count_frame <- counts_table[-1]
counts <- as.matrix(count_frame)
suppressWarnings(storage.mode(counts) <- "numeric")
if (anyNA(counts) || any(!is.finite(counts)) || any(counts < 0) || any(counts != floor(counts))) {
  stop("Counts must be finite, non-negative integers.", call. = FALSE)
}
storage.mode(counts) <- "integer"
rownames(counts) <- counts_table$geneID
if (anyDuplicated(names(required))) stop("Duplicate panel symbols.", call. = FALSE)
missing <- setdiff(unname(required), rownames(counts))
if (length(missing)) stop(paste("Missing directly mapped panel genes:", paste(missing, collapse = ", ")), call. = FALSE)

dge <- DGEList(counts = counts)
dge <- calcNormFactors(dge, method = "TMM")
log_cpm <- cpm(dge, log = TRUE, prior.count = 2, normalized.lib.sizes = TRUE)
line_keys <- unique(sample_map[c("tissue", "line")])
line_values <- do.call(rbind, lapply(seq_len(nrow(line_keys)), function(i) {
  key <- line_keys[i, ]
  indexes <- which(sample_map$tissue == key$tissue & sample_map$line == key$line)
  if (length(indexes) != 2L) stop("Each cell line must map to two libraries.", call. = FALSE)
  data.frame(
    tissue = key$tissue,
    cell_line = paste0(key$tissue, "_FB", key$line),
    gene = names(required),
    mean_log2_cpm = rowMeans(log_cpm[unname(required), indexes, drop = FALSE]),
    stringsAsFactors = FALSE
  )
}))

contrasts <- list(c("Dermal", "Oral"), c("Dermal", "Lung"))
summary_rows <- list()
for (gene in names(required)) {
  values <- line_values[line_values$gene == gene, ]
  for (contrast in contrasts) {
    left <- values$mean_log2_cpm[values$tissue == contrast[[1]]]
    right <- values$mean_log2_cpm[values$tissue == contrast[[2]]]
    if (length(left) != 3L || length(right) != 3L) stop("Unexpected number of independent cell lines.", call. = FALSE)
    ci <- t.test(left, right, var.equal = FALSE)$conf.int
    effect <- mean(left) - mean(right)
    pairwise_differences <- outer(left, right, "-")
    pairwise_direction_count <- sum(sign(pairwise_differences) == sign(effect))
    comparator_effects <- vapply(fibrillar, function(other) {
      other_values <- line_values[line_values$gene == other, ]
      mean(other_values$mean_log2_cpm[other_values$tissue == contrast[[1]]]) -
        mean(other_values$mean_log2_cpm[other_values$tissue == contrast[[2]]])
    }, numeric(1))
    summary_rows[[length(summary_rows) + 1L]] <- data.frame(
      contrast = paste(contrast[[1]], "minus", contrast[[2]]),
      gene = gene,
      n_lines_left = length(left),
      n_lines_right = length(right),
      mean_log2_cpm_left = mean(left),
      mean_log2_cpm_right = mean(right),
      log2_difference = effect,
      fold_change = 2^effect,
      welch_ci_lower = ci[[1]],
      welch_ci_upper = ci[[2]],
      pairwise_line_directions_aligned = pairwise_direction_count,
      pairwise_line_comparisons = length(pairwise_differences),
      fully_separated_line_directions = pairwise_direction_count == length(pairwise_differences),
      crosses_20pct_threshold = abs(effect) >= threshold,
      median_abs_fibrillar_comparator_effect = median(abs(comparator_effects)),
      target_abs_effect_minus_comparator_median = abs(effect) - median(abs(comparator_effects)),
      stringsAsFactors = FALSE
    )
  }
}
summary_table <- do.call(rbind, summary_rows)

write.csv(summary_table, file.path(output_dir, "contrast_summary.csv"), row.names = FALSE)
write.csv(line_values, file.path(output_dir, "line_values_local.csv"), row.names = FALSE)
write.csv(data.frame(
  sample = sample_map$sample,
  tissue = sample_map$tissue,
  cell_line = paste0(sample_map$tissue, "_FB", sample_map$line),
  replicate_label = sample_map$replicate,
  library_size = colSums(counts),
  tmm_factor = dge$samples$norm.factors,
  stringsAsFactors = FALSE
), file.path(output_dir, "library_metadata_local.csv"), row.names = FALSE)
writeLines(c(
  paste("Input file:", basename(input_path)),
  paste("Input SHA-256:", observed_sha256),
  paste("Expected SHA-256:", if (expected_sha256 == "-") "explicitly skipped for synthetic input" else expected_sha256),
  paste("Matrix rows:", nrow(counts)),
  paste("Matrix libraries:", ncol(counts)),
  paste("edgeR:", as.character(packageVersion("edgeR"))),
  paste("Normalization: TMM; expression: log2 CPM, prior count 2"),
  paste("Analysis units: three named cell lines per tissue; replicate libraries averaged within line"),
  paste("Threshold: absolute log2 fold change >=", format(threshold, digits = 8)),
  "Line-level and library-level files are local-only; do not commit them."
), file.path(output_dir, "provenance_local.txt"))
