# Public Figshare article 28660403 v1 file 53217281. Base R 4.5.0.
# Emit only aggregate coverage diagnostics. Missing model rows remain missing.
audit <- function(fit) {
    meta <- as.data.frame(fit$metadf)
    meta <- meta[meta$tl == 2, c("sample", "treatment")]
    stopifnot(nrow(meta) == 6L, !anyDuplicated(meta$sample),
              setequal(unique(meta$treatment), c("DMSO", "11j")),
              all(table(meta$treatment) == 3L))
    tab <- fit$fractions$fractions3
    gene <- as.data.frame(tab[which(tab$XF == "ENSG00000130635"), ])
    gene <- merge(gene, meta, by = "sample")
    start <- as.numeric(as.character(gene$junction_start))
    end <- as.numeric(as.character(gene$junction_end))
    stopifnot(!anyNA(start), !anyNA(end), all(end >= start))
    paths <- list(reference_skip = c(134830045,134834970),
                  alternative_skip = c(134830177,134834970),
                  entry = c(134830177,134832741),
                  exit = c(134832892,134834970))
    rows <- list()
    for (arm in c("DMSO","11j")) {
        for (path in names(paths)) {
            p <- paths[[path]]
            keep <- gene$treatment == arm & start == p[1] & end == p[2]
            n <- gene$n[keep]
            stopifnot(!anyDuplicated(gene$sample[keep]), !anyNA(n), all(n >= 0))
            rows[[length(rows)+1L]] <- data.frame(
                arm, path, reported = length(n), positive = sum(n > 0),
                at_least_20 = sum(n >= 20),
                mean_n = if (length(n) == 3L) mean(n) else NA_real_,
                sd_n = if (length(n) == 3L) sd(n) else NA_real_)
        }
    }
    out <- do.call(rbind, rows)
    # A missing reference positive control invalidates interpretation of the gate.
    stopifnot(all(out$reported[out$path=="reference_skip"] == 3L))
    out
}

if (sys.nframe() == 0L) {
    args <- commandArgs(trailingOnly = TRUE)
    stopifnot(length(args) == 1L,
              unname(tools::md5sum(args[1])) == "7445b98124bf930117d00c6dc7c35e94")
    fit <- readRDS(args[1])
    print(audit(fit),row.names=FALSE)
    ids <- c("ENST00000371817","ENST00000371820","ENST00000465877")
    model <- as.data.frame(fit$kinetics$XF_transcriptid)
    model <- merge(model[model$transcript_id %in% ids, ],as.data.frame(fit$metadf),by="sample")
    model <- model[model$tl==2,]
    stopifnot(!anyDuplicated(model[c("sample","transcript_id")]))
    print(table(factor(model$transcript_id,levels=ids),model$treatment))
}
