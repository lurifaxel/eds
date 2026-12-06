#!/usr/bin/env Rscript

# Descriptive comparison of ZNF469 loss versus matched controls in GSE290035 and
# GSE266939. Uses only public processed count tables. No inferential model is fit.

suppressPackageStartupMessages(library(DESeq2))

repo <- normalizePath(file.path(dirname(sub('^--file=', '', grep('^--file=', commandArgs(), value=TRUE)[1])), '..'), mustWork=TRUE)
geo_root <- file.path(repo, 'data', 'geo')
out_dir <- file.path(repo, 'research', 'issue-144-znf469-selectivity-results')

if (as.character(getRversion()) != '4.2.2') stop('Expected R 4.2.2')
if (as.character(packageVersion('DESeq2')) != '1.38.3') stop('Expected DESeq2 1.38.3')
dir.create(out_dir, recursive=TRUE, showWarnings=FALSE)

panel <- list(
  target=c('COL5A1','COL5A2'),
  fibrillar_comparator=c('COL1A1','COL1A2','COL3A1','COL11A1'),
  ecm_context=c('FN1','DCN','LUM','POSTN','SPARC','FBN2','PLOD2','P4HA2','LOXL2','COMP','COL15A1'),
  proliferation=c('MKI67','PCNA','MCM2','TOP2A')
)
all_panel <- unlist(panel, use.names=FALSE)

sha256 <- function(path) {
  path <- normalizePath(path, mustWork=TRUE)
  if (nzchar(Sys.which('sha256sum'))) {
    out <- system2('sha256sum', path, stdout=TRUE)
  } else {
    out <- system2('shasum', c('-a','256', path), stdout=TRUE)
  }
  if (!length(out)) stop('Could not compute SHA-256 for ', path)
  strsplit(trimws(out[1]), '[[:space:]]+')[[1]][1]
}

read_soft_map <- function(path) {
  con <- gzfile(path, open='rt')
  on.exit(close(con))
  lines <- readLines(con, warn=FALSE)
  starts <- grep('^\\^SAMPLE = ', lines)
  if (!length(starts)) stop('No sample records in GEO SOFT: ', path)
  ends <- c(starts[-1]-1L, length(lines))
  out <- data.frame(accession=character(), title=character(), stringsAsFactors=FALSE)
  for (i in seq_along(starts)) {
    block <- lines[starts[i]:ends[i]]
    accession <- sub('^\\^SAMPLE = ', '', block[1])
    title_line <- grep('^!Sample_title = ', block, value=TRUE)
    if (length(title_line) != 1L) stop('Expected one GEO title for ', accession)
    title <- sub('^!Sample_title = ', '', title_line)
    out <- rbind(out, data.frame(accession=accession, title=title, stringsAsFactors=FALSE))
  }
  if (anyDuplicated(out$accession) || anyDuplicated(out$title)) stop('Duplicate GEO sample accession/title')
  out
}

validate_counts <- function(counts, label) {
  if (is.null(rownames(counts)) || anyDuplicated(rownames(counts))) stop(label, ': missing or duplicate feature IDs')
  if (is.null(colnames(counts)) || anyDuplicated(colnames(counts))) stop(label, ': missing or duplicate sample IDs')
  if (!is.numeric(counts) || anyNA(counts) || any(!is.finite(counts)) || any(counts < 0)) stop(label, ': counts must be finite and nonnegative')
  if (any(counts != floor(counts))) stop(label, ': counts must be integers')
  storage.mode(counts) <- 'integer'
  counts
}

normalize_counts <- function(counts, sample_map, label) {
  counts <- validate_counts(counts, label)
  coldata <- data.frame(group=factor(sample_map$group, levels=c('control','perturbation')),
                        row.names=sample_map$sample_id)
  counts <- counts[, sample_map$sample_id, drop=FALSE]
  dds <- DESeqDataSetFromMatrix(countData=counts, colData=coldata, design=~group)
  dds <- estimateSizeFactors(dds, type='ratio')
  norm <- counts(dds, normalized=TRUE)
  list(normalized=norm, size_factors=sizeFactors(dds))
}

# Read exact official Ensembl release 98 gene symbols for the fixed panel.
read_gtf_panel <- function(path, symbols) {
  message('Mapping prespecified symbols from Ensembl release 98 GTF...')
  con <- gzfile(path, open='rt')
  on.exit(close(con))
  found <- setNames(vector('list', length(symbols)), symbols)
  remaining <- symbols
  repeat {
    block <- readLines(con, n=50000L, warn=FALSE)
    if (!length(block)) break
    genes <- block[grepl('\\tgene\\t', block) & grepl('gene_name "', block, fixed=TRUE)]
    for (line in genes) {
      name_match <- regmatches(line, regexpr('gene_name "[^"]+"', line))
      if (!length(name_match)) next
      symbol <- sub('^gene_name "([^"]+)"$', '\\1', name_match)
      if (!(symbol %in% remaining)) next
      id_match <- regmatches(line, regexpr('gene_id "[^"]+"', line))
      if (!length(id_match)) stop('No gene_id for ', symbol)
      gene_id <- sub('^gene_id "([^"]+)"$', '\\1', id_match)
      found[[symbol]] <- c(found[[symbol]], gene_id)
    }
  }
  counts_per_symbol <- lengths(found)
  message('GTF scan complete.')
  if (any(counts_per_symbol != 1L)) {
    bad <- names(counts_per_symbol)[counts_per_symbol != 1L]
    stop('Expected exactly one Ensembl gene ID for panel symbols: ', paste(bad, collapse=', '))
  }
  setNames(vapply(found, `[[`, character(1), 1), names(found))
}

# Skin fibroblast data: GEO says three technical replicates per group. No
# inferential model; these libraries are summarized, not treated as biological n.
skin_count_path <- file.path(geo_root,'GSE290035','GSE290035_HDF_ZNF469_count.txt.gz')
skin_soft_path <- file.path(geo_root,'GSE290035','GSE290035_family.soft.gz')
skin <- read.delim(gzfile(skin_count_path), check.names=FALSE, stringsAsFactors=FALSE)
if (!all(c('gene_id','gene_name') %in% names(skin))) stop('Unexpected GSE290035 schema')
if (anyDuplicated(skin$gene_id)) stop('GSE290035 has duplicate gene IDs')
skin_samples <- c(paste0('HDF_shControl_count_',1:3), paste0('HDF_shZNF469_count_',1:3))
if (!all(skin_samples %in% names(skin))) stop('GSE290035 sample columns do not match prespecified map')
skin_counts <- as.matrix(skin[,skin_samples,drop=FALSE])
rownames(skin_counts) <- skin$gene_id
colnames(skin_counts) <- sub('_count_', '_', skin_samples)
skin_soft <- read_soft_map(skin_soft_path)
skin_title <- sub('_count_', '_', colnames(skin_counts))
skin_idx <- match(skin_title, skin_soft$title)
if (anyNA(skin_idx)) stop('Could not map GSE290035 matrix columns to GEO SOFT titles')
skin_map <- data.frame(sample_id=colnames(skin_counts), geo_title=skin_title,
                       geo_accession=skin_soft$accession[skin_idx],
                       group=ifelse(grepl('shControl',skin_title),'control','perturbation'),
                       unit='technical replicate; biological unit not identified',
                       stringsAsFactors=FALSE)
if (any(skin_map$group[1:3] != 'control') || any(skin_map$group[4:6] != 'perturbation')) stop('Unexpected skin group mapping')
skin_norm <- normalize_counts(skin_counts, skin_map, 'GSE290035')

# Hepatic stellate data: GSE provides one HSC001 source, three submitted samples
# per group. Replicate-to-donor/culture independence is unreported, so summaries
# remain descriptive and no DESeq2 inferential fit is performed.
hsc_count_path <- file.path(geo_root,'GSE266939','GSE266939_hsc_rnaseq_cnts.txt.gz')
hsc_soft_path <- file.path(geo_root,'GSE266939','GSE266939_family.soft.gz')
gtf_path <- file.path(geo_root,'GSE266939','Homo_sapiens.GRCh38.98.gtf.gz')
hsc <- read.table(gzfile(hsc_count_path), header=TRUE, row.names=1, check.names=FALSE,
                  quote='"', comment.char='', stringsAsFactors=FALSE)
hsc_counts_all <- as.matrix(hsc)
rownames(hsc_counts_all) <- rownames(hsc)
if (anyDuplicated(rownames(hsc_counts_all))) stop('GSE266939 has duplicate Ensembl gene IDs')
hsc_samples <- c(paste0('HSC001_hNTO_12day_R',1:3), paste0('HSC001_ZNF469_12day_R',1:3))
if (!all(hsc_samples %in% colnames(hsc_counts_all))) stop('GSE266939 sample columns do not match prespecified map')
hsc_soft <- read_soft_map(hsc_soft_path)
hsc_idx <- match(hsc_samples, hsc_soft$title)
if (anyNA(hsc_idx)) stop('Could not map GSE266939 matrix columns to GEO SOFT titles')
hsc_map <- data.frame(sample_id=hsc_samples, geo_title=hsc_samples,
                      geo_accession=hsc_soft$accession[hsc_idx],
                      group=c(rep('control',3),rep('perturbation',3)),
                      unit='submitted HSC001 sample; donor/independent preparation not identified',
                      stringsAsFactors=FALSE)
hsc_counts <- hsc_counts_all[,hsc_samples,drop=FALSE]
hsc_norm <- normalize_counts(hsc_counts, hsc_map, 'GSE266939')

# Verify direct symbol-to-feature coverage using source annotations.
ensg_by_symbol <- read_gtf_panel(gtf_path, all_panel)
if (!all(ensg_by_symbol %in% rownames(hsc_counts_all))) stop('A prespecified HSC gene ID is absent from count matrix')
skin_symbols <- unique(skin$gene_name)
if (!all(all_panel %in% skin_symbols)) stop('A prespecified skin gene symbol is absent from count matrix')

make_outputs <- function(dataset, raw_counts, normalized, sample_map, symbols, ids) {
  if (anyNA(match(ids, rownames(raw_counts)))) stop(dataset, ': missing panel feature IDs')
  panel_df <- do.call(rbind, lapply(seq_along(symbols), function(i) {
    symbol <- symbols[i]
    group <- panel[vapply(panel, function(gs) symbol %in% gs, logical(1))]
    data.frame(dataset=dataset, gene_symbol=symbol, gene_id=ids[i],
               panel=paste(group, collapse=';'), stringsAsFactors=FALSE)
  }))
  norm_panel <- normalized[ids,,drop=FALSE]
  rownames(norm_panel) <- symbols
  sample_rows <- do.call(rbind, lapply(seq_len(nrow(panel_df)), function(i) {
    symbol <- panel_df$gene_symbol[i]
    do.call(rbind, lapply(seq_len(nrow(sample_map)), function(j) {
      data.frame(dataset=dataset, gene_symbol=symbol, gene_id=panel_df$gene_id[i],
                 panel=panel_df$panel[i], sample_id=sample_map$sample_id[j],
                 geo_accession=sample_map$geo_accession[j], group=sample_map$group[j],
                 experimental_unit=sample_map$unit[j],
                 normalized_count=as.numeric(norm_panel[symbol, sample_map$sample_id[j]]),
                 size_factor=as.numeric(if (dataset=='GSE290035') skin_norm$size_factors[j] else hsc_norm$size_factors[j]),
                 stringsAsFactors=FALSE)
    }))
  }))
  means <- do.call(rbind, lapply(seq_len(nrow(panel_df)), function(i) {
    symbol <- panel_df$gene_symbol[i]
    vals <- norm_panel[symbol,]
    control <- vals[sample_map$group=='control']
    perturb <- vals[sample_map$group=='perturbation']
    control_mean <- mean(control)
    perturb_mean <- mean(perturb)
    lfc <- if (control_mean > 0 && perturb_mean > 0) log2(perturb_mean/control_mean) else NA_real_
    data.frame(dataset=dataset, gene_symbol=symbol, gene_id=panel_df$gene_id[i], panel=panel_df$panel[i],
               control_n_libraries=length(control), perturbation_n_libraries=length(perturb),
               control_mean_normalized=control_mean, perturbation_mean_normalized=perturb_mean,
               perturbation_vs_control_log2_ratio=lfc, zero_handling='NA if either group mean is zero; no pseudocount',
               stringsAsFactors=FALSE)
  }))
  list(samples=sample_rows, summaries=means)
}

skin_symbol_ids <- setNames(skin$gene_id[match(all_panel, skin$gene_name)], all_panel)
if (anyNA(skin_symbol_ids)) stop('Skin symbol-to-feature mapping is incomplete or ambiguous')
if (anyDuplicated(skin_symbol_ids)) stop('Skin symbol-to-feature mapping is not one-to-one')
skin_out <- make_outputs('GSE290035', skin_counts, skin_norm$normalized, skin_map, all_panel, unname(skin_symbol_ids))
skin_out$samples$gene_symbol <- all_panel[match(skin_out$samples$gene_id, unname(skin_symbol_ids))]
skin_out$summaries$gene_symbol <- all_panel[match(skin_out$summaries$gene_id, unname(skin_symbol_ids))]
skin_out$samples$panel <- vapply(skin_out$samples$gene_symbol, function(s) paste(names(panel)[vapply(panel, function(gs) s %in% gs, logical(1))], collapse=';'), character(1))
skin_out$summaries$panel <- vapply(skin_out$summaries$gene_symbol, function(s) paste(names(panel)[vapply(panel, function(gs) s %in% gs, logical(1))], collapse=';'), character(1))

hsc_ids <- unname(ensg_by_symbol[all_panel])
hsc_out <- make_outputs('GSE266939', hsc_counts, hsc_norm$normalized, hsc_map, all_panel, hsc_ids)
hsc_out$samples$gene_symbol <- all_panel[match(hsc_out$samples$gene_id, hsc_ids)]
hsc_out$summaries$gene_symbol <- all_panel[match(hsc_out$summaries$gene_id, hsc_ids)]
hsc_out$samples$panel <- vapply(hsc_out$samples$gene_symbol, function(s) paste(names(panel)[vapply(panel, function(gs) s %in% gs, logical(1))], collapse=';'), character(1))
hsc_out$summaries$panel <- vapply(hsc_out$summaries$gene_symbol, function(s) paste(names(panel)[vapply(panel, function(gs) s %in% gs, logical(1))], collapse=';'), character(1))

sample_table <- rbind(skin_out$samples, hsc_out$samples)
summary_table <- rbind(skin_out$summaries, hsc_out$summaries)

# Prespecified effect summaries and non-inferential diagnostics.
summary_table$median_abs_fibrillar_log2ratio <- NA_real_
summary_table$rank_abs_among_six_collagen_genes <- NA_integer_
summary_table$ecm_markers_down_ge_half_log2 <- NA_integer_
summary_table$ecm_markers_measured <- NA_integer_
summary_table$ecm_broad_suppression_flag <- NA
summary_table$proliferation_markers_down_ge_half_log2 <- NA_integer_
summary_table$proliferation_markers_measured <- NA_integer_
summary_table$proliferation_suppression_flag <- NA
for (dataset in unique(summary_table$dataset)) {
  sub <- summary_table[summary_table$dataset==dataset,]
  fibrillar <- sub[sub$panel=='fibrillar_comparator',]
  collagen_panel <- sub[sub$panel %in% c('target', 'fibrillar_comparator'),]
  ecm <- sub[sub$panel=='ecm_context',]
  proliferation <- sub[sub$panel=='proliferation',]
  median_abs_fibrillar <- median(abs(fibrillar$perturbation_vs_control_log2_ratio), na.rm=TRUE)
  broad_ecm_n <- sum(ecm$perturbation_vs_control_log2_ratio <= -0.5, na.rm=TRUE)
  broad_ecm_total <- sum(!is.na(ecm$perturbation_vs_control_log2_ratio))
  broad_prolif_n <- sum(proliferation$perturbation_vs_control_log2_ratio <= -0.5, na.rm=TRUE)
  broad_prolif_total <- sum(!is.na(proliferation$perturbation_vs_control_log2_ratio))
  for (gene in panel$target) {
    i <- which(summary_table$dataset==dataset & summary_table$gene_symbol==gene)
    summary_table$median_abs_fibrillar_log2ratio[i] <- median_abs_fibrillar
    summary_table$rank_abs_among_six_collagen_genes[i] <- 1 + sum(abs(collagen_panel$perturbation_vs_control_log2_ratio) > abs(summary_table$perturbation_vs_control_log2_ratio[i]), na.rm=TRUE)
    summary_table$ecm_markers_down_ge_half_log2[i] <- broad_ecm_n
    summary_table$ecm_markers_measured[i] <- broad_ecm_total
    summary_table$ecm_broad_suppression_flag[i] <- if (broad_ecm_total) broad_ecm_n >= ceiling(broad_ecm_total/2) else NA
    summary_table$proliferation_markers_down_ge_half_log2[i] <- broad_prolif_n
    summary_table$proliferation_markers_measured[i] <- broad_prolif_total
    summary_table$proliferation_suppression_flag[i] <- if (broad_prolif_total) broad_prolif_n >= ceiling(broad_prolif_total/2) else NA
  }
}

# Persist source and sample provenance, but never source count matrices.
source_files <- c(skin_count_path, skin_soft_path, hsc_count_path, hsc_soft_path, gtf_path)
source_names <- c('GSE290035 processed count/TPM table','GSE290035 GEO family SOFT','GSE266939 processed gene count table','GSE266939 GEO family SOFT','Ensembl GRCh38 release 98 GTF')
source_urls <- c(
  'https://ftp.ncbi.nlm.nih.gov/geo/series/GSE290nnn/GSE290035/suppl/GSE290035_HDF_ZNF469_count.txt.gz',
  'https://ftp.ncbi.nlm.nih.gov/geo/series/GSE290nnn/GSE290035/soft/GSE290035_family.soft.gz',
  'https://ftp.ncbi.nlm.nih.gov/geo/series/GSE266nnn/GSE266939/suppl/GSE266939_hsc_rnaseq_cnts.txt.gz',
  'https://ftp.ncbi.nlm.nih.gov/geo/series/GSE266nnn/GSE266939/soft/GSE266939_family.soft.gz',
  'https://ftp.ensembl.org/pub/release-98/gtf/homo_sapiens/Homo_sapiens.GRCh38.98.gtf.gz'
)
expected_hashes <- c(
  '843c8dd6e99b36373722912901e2ef83213ba53df5108eab6b0444c4d5a92e4d',
  '6d82f526da924281d8e296591592d159e1b4b541575198b459b28a53481c33ad',
  'cb97f0bd09c4e4e6d3f21eb05c1f0311c85ebbced8a1a1fbbe5bbc62d600b2a7',
  'bf9851cf234ff71850d3c9589836a0d26a927f8d1e29f36286df689a1b094a41',
  '7966e412a6c5864f232ebcb40d67f9ab873064af090dac28a8cab013aaea18b7'
)
observed_hashes <- vapply(source_files, sha256, character(1))
if (!identical(unname(observed_hashes), expected_hashes)) stop('An input hash differs from the verified source snapshot')
source_manifest <- data.frame(source=source_names, url=source_urls, access_date='2026-12-06',
                              path=substring(source_files, nchar(repo)+2),
                              bytes=file.info(source_files)$size, sha256=observed_hashes,
                              stringsAsFactors=FALSE)

write.table(sample_table, file.path(out_dir,'sample-normalized-counts.tsv'), sep='\t', quote=FALSE, row.names=FALSE, na='NA')
write.table(summary_table, file.path(out_dir,'gene-summary.tsv'), sep='\t', quote=FALSE, row.names=FALSE, na='NA')
write.table(skin_map, file.path(out_dir,'GSE290035-sample-map.tsv'), sep='\t', quote=FALSE, row.names=FALSE)
write.table(hsc_map, file.path(out_dir,'GSE266939-sample-map.tsv'), sep='\t', quote=FALSE, row.names=FALSE)
write.table(data.frame(symbol=all_panel, GSE290035_gene_id=unname(skin_symbol_ids), GSE266939_gene_id=unname(ensg_by_symbol[all_panel]), stringsAsFactors=FALSE),
            file.path(out_dir,'panel-gene-mapping.tsv'), sep='\t', quote=FALSE, row.names=FALSE)
write.table(source_manifest, file.path(out_dir,'source-manifest.tsv'), sep='\t', quote=FALSE, row.names=FALSE)

# Create a concise report from the machine-readable output.
fmt <- function(x) ifelse(is.na(x), 'NA', sprintf('%.3f', x))
script_path <- normalizePath(sub('^--file=', '', grep('^--file=', commandArgs(), value=TRUE)[1]), mustWork=TRUE)
script_hash <- sha256(script_path)
md <- c('# ZNF469 perturbation and collagen V selectivity', '',
        paste0('Generated ', format(Sys.time(), tz='UTC', usetz=TRUE), '. R ', getRversion(), '; DESeq2 ', packageVersion('DESeq2'), '.'),
        paste0('Analysis script SHA-256: `', script_hash, '`. Input hashes are in [source-manifest.tsv](source-manifest.tsv).'),
        'Analysis is descriptive. No differential-expression model or p-value was calculated.', '',
        '## Sample design', '',
        'GSE290035 has three technical libraries per group in CCD-1064Sk dermal fibroblasts. Its RNA-seq comparison is sh1-ZNF469 after doxycycline induction versus corresponding cells without induction. The dataset does not identify a doxycycline-treated scramble RNA-seq control, so knockdown and doxycycline are confounded. These values are descriptive only.', '',
        'GSE266939 has three hNTO and three ZNF469 CRISPR libraries, all labeled HSC001 and collected 12 days after RNP electroporation. Donor and replicate-unit mapping are not provided. We report within-source normalized summaries, not donor-generalizable or inferential conclusions.', '',
        '## Selectivity results', '',
        '| Dataset | Gene | Control mean | ZNF469-loss mean | Log2 ratio | Median absolute fibrillar-comparator change | Rank among six collagen genes (1=largest) | ECM broad flag | Proliferation flag |',
        '|---|---|---|---|---:|---:|---:|---|---|')
grid <- expand.grid(dataset=unique(summary_table$dataset), gene=panel$target, stringsAsFactors=FALSE)
for (j in seq_len(nrow(grid))) {
  d <- grid$dataset[j]
  g <- grid$gene[j]
  i <- which(summary_table$dataset==d & summary_table$gene_symbol==g)
  x <- summary_table[i,]
  md <- c(md, sprintf('| %s | %s | %s | %s | %s | %s | %s | %s | %s |', d, g,
                      fmt(x$control_mean_normalized), fmt(x$perturbation_mean_normalized),
                      fmt(x$perturbation_vs_control_log2_ratio), fmt(x$median_abs_fibrillar_log2ratio),
                      x$rank_abs_among_six_collagen_genes, x$ecm_broad_suppression_flag, x$proliferation_suppression_flag))
}
md <- c(md, '',
        '## Interpretation gate', '',
        'In both contexts, COL5A1 and COL5A2 decrease, but each changes less than the median absolute fibrillar-collagen comparator response. In the hepatic samples, COL1A1, COL1A2, and COL3A1 decrease more strongly than either collagen V chain. The skin group also shows the prespecified proliferation/cell-cycle suppression flag, which complicates transcript-specific interpretation.', '',
        'The skin dataset fails the matched-control and independent-replicate gates. The HSC data are one cell source with unresolved replicate provenance. Therefore, the cross-context hypothesis is not established, even though both targets move downward descriptively. A decrease after ZNF469 loss would not show that increasing ZNF469 restores functional collagen V. Neither dataset measures assembled or deposited collagen V or cEDS function.', '',
        'Complete fixed-panel estimates are in [gene-summary.tsv](gene-summary.tsv), and per-sample normalized values are in [sample-normalized-counts.tsv](sample-normalized-counts.tsv). The verified sample crosswalks are in [GSE290035-sample-map.tsv](GSE290035-sample-map.tsv) and [GSE266939-sample-map.tsv](GSE266939-sample-map.tsv).', '',
        'Broad suppression flags are descriptive: at least half of measured ECM/collagen-processing markers or proliferation markers have log2 ratios ≤ −0.5. They are not statistical tests.', '',
        '## Sources and limitations', '',
        '- [GSE290035 GEO record](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE290035). Processed counts were used locally; no raw reads were downloaded.',
        '- [GSE266939 GEO record](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE266939). Ensembl IDs were mapped using official GRCh38 release 98 annotation.',
        '- [NCBI GEO data-use disclaimer](https://www.ncbi.nlm.nih.gov/geo/info/disclaimer.html): NCBI places no restrictions, but submitters may claim rights. Source count files and GTF remain ignored and are not redistributed.',
        '- Primary sources: [Charoenthanakitkul et al. 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12457930/) and [Steinhauser et al. 2025](https://insight.jci.org/articles/view/182232/version/3) (CC BY 4.0).',
        '- Input hashes, sizes, sample maps, gene IDs, and normalized values are in adjacent TSVs. No raw count matrix is included.', '')
while (length(md) && !nzchar(tail(md,1))) md <- head(md,-1L)
writeLines(md, file.path(out_dir,'report.md'))

cat('Wrote descriptive summaries to ', out_dir, '\n', sep='')
cat('Skin sample map: ', nrow(skin_map), ' libraries; HSC sample map: ', nrow(hsc_map), ' libraries.\n', sep='')
cat('Panel genes directly mapped: ', length(all_panel), ' per dataset.\n', sep='')
cat('No raw counts copied to output; no model fit.\n')
