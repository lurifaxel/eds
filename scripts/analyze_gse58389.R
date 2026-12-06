#!/usr/bin/env Rscript
args <- commandArgs(trailingOnly = TRUE)
if (length(args) != 3L) stop("Usage: Rscript scripts/analyze_gse58389.R MATRIX.gz PLATFORM.gz OUTPUT_DIR")
matrix_path <- args[[1L]]
platform_path <- args[[2L]]
output_dir <- args[[3L]]
suppressPackageStartupMessages(library(limma))
dir.create(output_dir, recursive = TRUE, showWarnings = FALSE)

matrix_con <- gzfile(matrix_path)
lines <- readLines(matrix_con, warn = FALSE)
close(matrix_con)
begin <- which(lines == "!series_matrix_table_begin")
end <- which(lines == "!series_matrix_table_end")
if (length(begin) != 1L || length(end) != 1L || end <= begin + 1L) stop("Invalid matrix boundaries")
raw <- read.delim(text = lines[(begin + 1L):(end - 1L)], header = TRUE, sep = "\t",
                  quote = "\"", check.names = FALSE, stringsAsFactors = FALSE)
if (nrow(raw) != 62973L || ncol(raw) != 41L) stop("Unexpected series matrix dimensions")
sample_ids <- names(raw)[-1L]
metadata <- function(prefix) {
  ix <- which(startsWith(lines, prefix))
  if (length(ix) != 1L) stop(paste("Expected one metadata row", prefix))
  x <- read.delim(text = lines[ix], header = FALSE, sep = "\t", quote = "\"",
                  check.names = FALSE, stringsAsFactors = FALSE)
  as.character(unlist(x[1L, -1L], use.names = FALSE))
}
titles <- metadata("!Sample_title")
individual <- sub("^individual: subject ", "", metadata("!Sample_characteristics_ch1\t\"individual:"))
treatment <- sub("^treatment: ", "", metadata("!Sample_characteristics_ch1\t\"treatment:"))
cell_type <- sub("^cell type: ", "", metadata("!Sample_characteristics_ch1\t\"cell type:"))
parts <- regmatches(titles, regexec("^(co|tr)_(5|24)h_([0-9]+)$", titles))
if (any(lengths(parts) != 4L)) stop("Unexpected sample title format")
info <- data.frame(sample = sample_ids, title = titles,
  condition = ifelse(vapply(parts, `[[`, "", 2L) == "co", "static", "stretch"),
  time = as.integer(vapply(parts, `[[`, "", 3L)),
  donor = vapply(parts, `[[`, "", 4L), individual = individual,
  treatment = treatment, cell_type = cell_type, stringsAsFactors = FALSE)
if (nrow(info) != 40L || length(unique(info$donor)) != 10L ||
    any(info$cell_type != "primary dermal fibroblasts") ||
    any(!((info$condition == "static" & info$treatment == "static") |
          (info$condition == "stretch" & info$treatment == "cyclic mechanical stretching"))) ||
    any(table(info$donor, info$condition, info$time) != 1L) ||
    any(tapply(info$individual, info$donor, function(x) length(unique(x))) != 1L)) {
  stop("GEO metadata fail the complete paired design checks")
}
info$group <- factor(paste(info$condition, info$time, sep = "_"),
                     levels = c("static_5", "stretch_5", "static_24", "stretch_24"))
platform_con <- gzfile(platform_path)
platform_lines <- readLines(platform_con, warn = FALSE)
close(platform_con)
platform_text <- platform_lines[!startsWith(platform_lines, "^") & !startsWith(platform_lines, "#") & !startsWith(platform_lines, "!")]
platform <- read.delim(text = platform_text, header = TRUE, sep = "\t",
                       quote = "\"", check.names = FALSE, stringsAsFactors = FALSE, fill = TRUE)
if (!all(c("ID", "ProbeName", "GeneName") %in% names(platform))) stop("Incomplete platform annotation")
platform$ID <- as.character(platform$ID)
raw$ID_REF <- as.character(raw$ID_REF)
ann <- platform[match(raw$ID_REF, platform$ID), , drop = FALSE]
if (anyNA(ann$ID)) stop("At least one matrix feature lacks an exact platform ID")
probe <- as.character(ann$ProbeName)
missing <- is.na(probe) | !nzchar(probe)
probe[missing] <- paste0("FEATURE_ID:", raw$ID_REF[missing])
genes <- as.character(ann$GeneName)
genes[is.na(genes)] <- ""
expr <- as.matrix(raw[, -1L, drop = FALSE])
storage.mode(expr) <- "double"
if (any(!is.finite(expr))) stop("Non-finite signal values found")
rownames(expr) <- probe
# Repeated feature IDs with the same ProbeName are replicate array spots, averaged before testing.
expr <- limma::avereps(expr, ID = rownames(expr))

info$donor <- factor(info$donor)
design <- model.matrix(~ donor + group, data = info)
colnames(design)[1L] <- "Intercept"
if (qr(design)$rank != ncol(design)) stop("Donor and treatment-by-time design is not full rank")
fit <- limma::lmFit(expr, design)
cm <- limma::makeContrasts(
  stretch_vs_static_5h = groupstretch_5,
  stretch_vs_static_24h = groupstretch_24 - groupstatic_24,
  interaction_24h_minus_5h = groupstretch_24 - groupstatic_24 - groupstretch_5,
  levels = colnames(design))
fit <- limma::eBayes(limma::contrasts.fit(fit, cm), robust = TRUE)
feature_map <- split(raw$ID_REF, probe)
gene_map <- split(genes, probe)
probe_ann <- data.frame(probe = names(feature_map),
  feature_ids = vapply(feature_map, function(x) paste(x, collapse = ";"), ""),
  feature_count = lengths(feature_map),
  genes = vapply(gene_map, function(x) paste(sort(unique(unlist(strsplit(x[nzchar(x)], " /// ", fixed = TRUE)))), collapse = ";"), ""),
  stringsAsFactors = FALSE)
res <- do.call(rbind, lapply(seq_len(ncol(cm)), function(i) {
  x <- limma::topTable(fit, coef = i, number = Inf, sort.by = "none")
  se <- fit$stdev.unscaled[, i] * sqrt(fit$s2.post)
  half <- qt(0.975, df = fit$df.total) * se
  x$lower_95 <- x$logFC - half[match(rownames(x), rownames(fit$coefficients))]
  x$upper_95 <- x$logFC + half[match(rownames(x), rownames(fit$coefficients))]
  x$probe <- rownames(x); x$contrast <- colnames(cm)[i]; x
}))
res <- merge(res, probe_ann, by = "probe", all.x = TRUE, sort = FALSE)
res <- res[, c("probe", "feature_ids", "feature_count", "genes", "contrast", "logFC", "lower_95", "upper_95", "AveExpr", "t", "P.Value", "adj.P.Val", "B")]
write.table(res, gzfile(file.path(output_dir, "probe_results.tsv.gz")), sep = "\t", row.names = FALSE, quote = FALSE)
targets <- c("COL5A1", "COL5A2", "COL1A1", "COL1A2", "COL3A1")
hit <- vapply(res$genes, function(x) any(strsplit(x, ";", fixed = TRUE)[[1L]] %in% targets), logical(1))
target_res <- res[hit, , drop = FALSE]
target_res$gene <- vapply(target_res$genes, function(x) paste(intersect(strsplit(x, ";", fixed = TRUE)[[1L]], targets), collapse = ";"), "")
write.table(target_res, file.path(output_dir, "target_probe_results.tsv"), sep = "\t", row.names = FALSE, quote = FALSE)

donor_out <- list()
for (p in unique(target_res$probe)) {
  signal <- expr[p, ]; names(signal) <- info$sample
  for (d in unique(info$donor)) {
    z <- info[info$donor == d, ]; v <- signal[z$sample]
    delta <- function(cond, tm) unname(v[z$condition == cond & z$time == tm])
    d5 <- delta("stretch", 5) - delta("static", 5)
    d24 <- delta("stretch", 24) - delta("static", 24)
    donor_out[[length(donor_out) + 1L]] <- data.frame(probe = p, donor = d,
      subject = unique(z$individual), stretch_vs_static_5h = d5,
      stretch_vs_static_24h = d24, interaction_24h_minus_5h = d24 - d5)
  }
}
write.table(do.call(rbind, donor_out), file.path(output_dir, "target_donor_effects.tsv"),
            sep = "\t", row.names = FALSE, quote = FALSE)
sha256 <- function(path) {
  exe <- Sys.which("sha256sum")
  args <- path
  if (!nzchar(exe)) {
    exe <- Sys.which("shasum")
    args <- c("-a", "256", path)
  }
  if (!nzchar(exe)) stop("A SHA-256 utility is required for input provenance")
  fields <- strsplit(system2(exe, args, stdout = TRUE), " +")[[1L]]
  fields[[1L]]
}
manifest <- list(dataset = "GSE58389", platform = "GPL13607",
  input_sha256 = list(matrix = sha256(matrix_path), platform = sha256(platform_path)),
  matrix_dimensions = c(features = nrow(raw), samples = length(sample_ids)),
  donors = length(unique(info$donor)), mapped_features = nrow(raw),
  unique_probes_after_replicate_spot_averaging = nrow(expr),
  design_rank = qr(design)$rank, design_columns = ncol(design),
  residual_degrees_of_freedom = unique(fit$df.residual),
  R_version = as.character(getRversion()), limma_version = as.character(packageVersion("limma")),
  statmod_version = as.character(packageVersion("statmod")), jsonlite_version = as.character(packageVersion("jsonlite")),
  model = "~ donor + group (static_5 reference); limma fixed donor effects; robust eBayes",
  contrasts = colnames(cm),
  expression_scale = "GEO processed log2 quantile-normalized signals; no re-normalization",
  caveat = "Normal primary dermal fibroblasts; not a cEDS genotype or intervention model")
jsonlite::write_json(manifest, file.path(output_dir, "manifest.json"), auto_unbox = TRUE, pretty = TRUE)
cat(sprintf("Analyzed %d features, %d samples, %d donors, and %d unique probes.\n",
            nrow(raw), length(sample_ids), length(unique(info$donor)), nrow(expr)))
