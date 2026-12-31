# Local sensitivity check for the four documented human hashtags.
# This is not a reproduction of the authors' full Seurat object.
args <- commandArgs(trailingOnly = TRUE)
if (length(args) != 1L) stop("Supply the local metadata directory")
directory <- args[[1]]
path <- function(name) file.path(directory, name)
mapping <- read.table(path("hto-mapping.tsv"), col.names = c("donor", "technical"))
n <- scan(path("hto-columns.txt"), quiet = TRUE)
entries <- read.table(path("hto-counts.tsv"), col.names = c("tag", "cell", "count"))
counts <- matrix(0, nrow = nrow(mapping), ncol = n)
counts[cbind(entries$tag, entries$cell)] <- entries$count

# Seurat 3.1.1 uses feature-wise CLR and a negative background model.
scale <- exp(rowSums(log1p(counts)) / ncol(counts))
normalized <- log1p(counts / scale)
set.seed(42)
clusters <- cluster::clara(t(normalized), k = 5, samples = 100, rngR = TRUE)$clustering
average <- sapply(sort(unique(clusters)), function(k) {
  rowMeans(expm1(normalized[, clusters == k, drop = FALSE]))
})
cutoffs <- numeric(nrow(counts))
log_likelihood <- numeric(nrow(counts))
for (tag in seq_len(nrow(counts))) {
  background_cluster <- which.min(average[tag, ])
  background <- counts[tag, clusters == background_cluster]
  fit <- MASS::fitdistr(background, "negative binomial")
  if (any(!is.finite(fit$estimate)) || any(fit$estimate <= 0) || !is.finite(fit$loglik)) {
    stop("Invalid background fit")
  }
  log_likelihood[tag] <- fit$loglik
  cutoffs[tag] <- qnbinom(0.99, mu = fit$estimate[["mu"]], size = fit$estimate[["size"]])
}
write.table(
  data.frame(tag = seq_len(nrow(counts)), cutoff = cutoffs, log_likelihood = log_likelihood),
  path("hto-fit-summary.tsv"), sep = "\t", row.names = FALSE, quote = FALSE
)
positive <- counts > cutoffs
number_positive <- colSums(positive)
single <- which(number_positive == 1)
donor_counts <- integer(3)
if (length(single)) {
  calls <- max.col(t(positive[, single, drop = FALSE]), ties.method = "first")
  donor_counts <- tabulate(mapping$donor[calls], nbins = 3)
}
same_donor_multiple <- sum(number_positive > 1 & colSums(positive[mapping$donor == 3, , drop = FALSE]) == number_positive)
summary <- data.frame(
  metric = c("barcodes", "negative", "singlet", "multiple_tags", "multiple_tags_only_donor3",
             paste0("singlet_donor", 1:3)),
  count = c(n, sum(number_positive == 0), length(single), sum(number_positive > 1),
            same_donor_multiple, donor_counts)
)
write.table(summary, path("hto-summary.tsv"), sep = "\t", row.names = FALSE, quote = FALSE)
