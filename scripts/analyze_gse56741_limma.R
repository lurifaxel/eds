#!/usr/bin/env Rscript
args <- commandArgs(trailingOnly = TRUE)
if (length(args) != 3L) stop("Usage: Rscript scripts/analyze_gse56741_limma.R MATRIX.gz SAMPLE_MAP.csv OUTPUT_DIR")
suppressPackageStartupMessages(library(limma))
dir.create(args[[3]], recursive=TRUE, showWarnings=FALSE)
matrix_con <- gzfile(args[[1]])
lines <- readLines(matrix_con, warn=FALSE)
close(matrix_con)
begin <- which(lines == "!series_matrix_table_begin"); end <- which(lines == "!series_matrix_table_end")
if (length(begin)!=1L || length(end)!=1L) stop("Invalid GEO matrix boundaries")
raw <- read.delim(text=lines[(begin+1L):(end-1L)], header=TRUE, sep="\t", quote="\"", check.names=FALSE, stringsAsFactors=FALSE)
info <- read.csv(args[[2]], stringsAsFactors=FALSE, check.names=FALSE)
info$publication_flagged <- info$publication_flagged == "True"
if (nrow(raw)!=49386L || ncol(raw)!=24L || nrow(info)!=23L) stop("Unexpected GEO matrix or sample dimensions")
if (!identical(names(raw)[-1L], info$gsm)) stop("Sample map order does not match matrix columns")
expr <- as.matrix(raw[,-1L,drop=FALSE]); storage.mode(expr) <- "double"; rownames(expr) <- raw[[1L]]
if (any(!is.finite(expr))) stop("Non-finite expression values")
fit_one <- function(keep, prefix) {
  z <- info[keep & info$treatment %in% c("control", "ascorbate"),,drop=FALSE]
  paired_ids <- names(which(table(z$pair_id) == 2L))
  z <- z[z$pair_id %in% paired_ids,,drop=FALSE]
  if (length(unique(z$pair_id)) != 11L && prefix == "all_pairs") stop("Expected 11 complete pairs")
  z$pair_id <- factor(z$pair_id)
  z$ascorbate <- as.integer(z$treatment == "ascorbate")
  z$ucmd_ascorbate <- as.integer(z$disease == "UCMD" & z$ascorbate == 1L)
  design <- model.matrix(~ 0 + pair_id + ascorbate + ucmd_ascorbate, data=z)
  if (qr(design)$rank != ncol(design)) stop("Paired model is not full rank")
  if (!all(c("ascorbate", "ucmd_ascorbate") %in% colnames(design))) stop("Unexpected design columns")
  em <- expr[,match(z$gsm, names(raw)[-1L]),drop=FALSE]
  fit <- lmFit(em, design)
  cm <- makeContrasts(healthy_AA_minus_control=ascorbate,
    UCMD_AA_minus_control=ascorbate+ucmd_ascorbate,
    interaction_UCMD_minus_healthy=ucmd_ascorbate, levels=design)
  fit <- eBayes(contrasts.fit(fit,cm), robust=TRUE)
  res <- do.call(rbind,lapply(seq_len(ncol(cm)),function(i) {
    tt <- topTable(fit,coef=i,number=Inf,sort.by="none")
    se <- fit$stdev.unscaled[,i]*sqrt(fit$s2.post)
    half <- qt(.975,df=fit$df.total)*se
    data.frame(probe=rownames(tt),contrast=colnames(cm)[i],logFC=tt$logFC,
      lower_95=tt$logFC-half,P.Value=tt$P.Value,upper_95=tt$logFC+half,
      adj.P.Val=tt$adj.P.Val,t=tt$t,df=fit$df.total,stringsAsFactors=FALSE)
  }))
  res
}
allres <- fit_one(rep(TRUE,nrow(info)),"all_pairs")
cleanres <- fit_one(!info$publication_flagged,"unflagged_pairs")
map <- read.csv(file.path(args[[3]],"probe_map.csv"),stringsAsFactors=FALSE)
for (nm in c("all_pairs","unflagged_pairs")) {
  x <- if(nm=="all_pairs") allres else cleanres
  target <- merge(map,x,by="probe",all=FALSE,sort=FALSE)
  write.table(target,file.path(args[[3]],paste0(nm,"_target_contrasts.tsv")),sep="\t",row.names=FALSE,quote=FALSE)
}
writeLines(c(paste0("R_version\t",as.character(getRversion())),
  paste0("limma_version\t",as.character(packageVersion("limma"))),
  "model\t~ 0 + pair_id + ascorbate + UCMD_by_ascorbate",
  "primary_pairs\t5 healthy + 6 UCMD; complete pairs only",
  "sensitivity_pairs\t5 healthy + 5 UCMD; excludes GEO-flagged P4",
  "unmatched_C7\texcluded from paired model; retained in descriptive summaries",
  "moderation\tlimma robust empirical Bayes",
  "multiplicity\tBenjamini-Hochberg across 49,386 matrix probes, separately per contrast",
  "confidence_intervals\t95% moderated t intervals"),
  file.path(args[[3]],"limma_manifest.tsv"))
cat("limma",as.character(packageVersion("limma")),"; all complete pairs and flagged-pair sensitivity completed\n")
