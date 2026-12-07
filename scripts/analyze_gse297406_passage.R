#!/usr/bin/env Rscript

suppressPackageStartupMessages({
  library(edgeR)
  library(limma)
})

args <- commandArgs(trailingOnly = TRUE)
if (length(args) != 2L) stop("Usage: analyze_gse297406_passage.R <counts.csv.gz> <output-directory>")
input <- args[[1L]]
out_dir <- args[[2L]]
if (!file.exists(input)) stop("Count matrix not found: ", input)
dir.create(out_dir, recursive = TRUE, showWarnings = FALSE)

dat <- read.csv(input, check.names = FALSE, stringsAsFactors = FALSE)
samples <- c(paste0("p5_", 1:4), paste0("p15_", 1:4))
required <- c("Gene ID", "Entrez ID", samples)
if (!all(required %in% names(dat))) stop("Count matrix is missing required columns")
counts <- as.matrix(dat[, samples, drop = FALSE])
storage.mode(counts) <- "numeric"
if (anyNA(counts) || any(!is.finite(counts)) || any(counts < 0) || any(counts != floor(counts))) {
  stop("Expected finite, non-negative integer raw counts")
}
if (any(colSums(counts) == 0)) stop("A sample has zero total counts")

targets <- c("COL5A1", "COL5A2")
comparators <- c("COL1A1", "COL1A2", "COL3A1", "COL11A1", "COL11A2")
cell_markers <- c("CDKN1A", "CDKN2A", "MKI67", "PCNA", "TOP2A")
panel <- c(targets, comparators, cell_markers)
rows <- lapply(panel, function(gene) which(dat[["Gene ID"]] == gene))
names(rows) <- panel
for (gene in targets) {
  if (length(rows[[gene]]) != 1L) stop(gene, " must map to exactly one direct gene row")
}

# Match the paper's stated total-count threshold, then TMM and log2-CPM.
y <- DGEList(counts = counts)
keep <- rowSums(y$counts) >= 6
y <- y[keep, , keep.lib.sizes = FALSE]
y <- calcNormFactors(y, method = "TMM")
log_cpm <- cpm(y, log = TRUE, prior.count = 2)

passage <- factor(c(rep("p5", 4), rep("p15", 4)), levels = c("p5", "p15"))
design <- model.matrix(~ passage)
fit <- eBayes(lmFit(log_cpm, design))
coef_name <- "passagep15"
if (!coef_name %in% colnames(fit$coefficients)) stop("Unexpected passage contrast")

result <- do.call(rbind, lapply(panel, function(gene) {
  idx <- rows[[gene]]
  if (length(idx) != 1L) {
    return(data.frame(gene = gene, role = if (gene %in% targets) "target" else if (gene %in% comparators) "matrix_comparator" else "cell_state_marker",
                      mapping = if (length(idx) == 0L) "not_found" else "duplicate_direct_rows",
                      log2_fold_change = NA_real_, ratio_p15_vs_p5 = NA_real_, ci95_low = NA_real_, ci95_high = NA_real_,
                      p_value = NA_real_, p_bh_fixed_panel = NA_real_, stringsAsFactors = FALSE))
  }
  row <- match(idx, which(keep))
  if (is.na(row)) stop(gene, " did not pass the prespecified total-count filter")
  estimate <- fit$coefficients[row, coef_name]
  se <- fit$stdev.unscaled[row, coef_name] * sqrt(fit$s2.post[row])
  df <- fit$df.total[row]
  half <- qt(0.975, df = df) * se
  data.frame(gene = gene, role = if (gene %in% targets) "target" else if (gene %in% comparators) "matrix_comparator" else "cell_state_marker",
             mapping = "direct_unique_symbol", log2_fold_change = estimate, ratio_p15_vs_p5 = 2^estimate,
             ci95_low = 2^(estimate - half), ci95_high = 2^(estimate + half),
             p_value = fit$p.value[row, coef_name], p_bh_fixed_panel = NA_real_, stringsAsFactors = FALSE)
}))
result$p_bh_fixed_panel <- p.adjust(result$p_value, method = "BH", n = length(panel))
write.csv(result, file.path(out_dir, "fixed_panel_summary.csv"), row.names = FALSE, na = "")

sample_summary <- data.frame(
  sample = samples,
  passage = passage,
  library_size = colSums(counts),
  tmm_norm_factor = y$samples$norm.factors,
  stringsAsFactors = FALSE
)
write.csv(sample_summary, file.path(out_dir, "normalization_summary.csv"), row.names = FALSE)
saveRDS(list(fit = fit, y = y, log_cpm = log_cpm, design = design, fixed_panel = panel),
        file.path(out_dir, "fitted_model.rds"))
