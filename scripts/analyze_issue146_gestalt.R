args <- commandArgs(trailingOnly = TRUE)
input_file <- if (length(args) >= 1) args[[1]] else "data/issue-146-gestalt/derived/protein_panel_values.tsv"
published_file <- if (length(args) >= 2) args[[2]] else "data/issue-146-gestalt/derived/protein_published_panel.tsv"
output_file <- if (length(args) >= 3) args[[3]] else "data/issue-146-gestalt/derived/protein_refit_results.tsv"

values <- read.delim(input_file, na.strings = c("", "NA"), stringsAsFactors = FALSE)
published <- read.delim(published_file, na.strings = c("", "NA"), stringsAsFactors = FALSE)
if (length(unique(values$donor_id)) != 82L) stop("Expected exactly 82 unique proteome donors")
if (anyDuplicated(values[c("gene_symbol", "protein_id", "donor_id")])) stop("Duplicate donor-protein rows")

numeric_fields <- c("age", "sex_code", "race_code", "bmi", "log2_normalized_abundance")
for (field in numeric_fields) values[[field]] <- suppressWarnings(as.numeric(values[[field]]))
values$sex_code <- factor(values$sex_code)
values$race_code <- factor(values$race_code)

fit_one <- function(group) {
  usable <- complete.cases(group[c("age", "sex_code", "race_code", "bmi", "log2_normalized_abundance")])
  dat <- group[usable, , drop = FALSE]
  if (nrow(dat) <= 7L) stop("Too few complete donors for adjusted protein model")
  model <- lm(log2_normalized_abundance ~ age + sex_code + race_code + bmi, data = dat)
  published_model <- lm(
    log2_normalized_abundance ~ age + as.numeric(as.character(sex_code)) + as.numeric(as.character(race_code)) + bmi,
    data = dat
  )
  coef_table <- summary(model)$coefficients
  published_coef_table <- summary(published_model)$coefficients
  if (!("age" %in% rownames(coef_table))) stop("Age coefficient missing from protein model")
  interval <- confint(model, "age", level = 0.95)[1, ]
  cooks <- cooks.distance(model)
  loo <- vapply(seq_len(nrow(dat)), function(i) {
    reduced <- dat[-i, , drop = FALSE]
    coef(lm(log2_normalized_abundance ~ age + sex_code + race_code + bmi, data = reduced))["age"]
  }, numeric(1))
  age_beta <- unname(coef_table["age", "Estimate"])
  protein_id <- unique(dat$protein_id)
  gene_symbol <- unique(dat$gene_symbol)
  if (length(protein_id) != 1L || length(gene_symbol) != 1L) stop("Protein group is not uniquely identified")
  ref <- published[published$protein_id == protein_id, , drop = FALSE]
  if (nrow(ref) != 1L) stop("Published protein coefficient is missing or duplicated")
  c(
    list(
      gene_symbol = gene_symbol,
      protein_id = protein_id,
      n_donors = nrow(dat),
      missing_donors = 82L - nrow(dat),
      age_beta_log2_per_year = age_beta,
      standard_error = unname(coef_table["age", "Std. Error"]),
      ci95_low = unname(interval[[1]]),
      ci95_high = unname(interval[[2]]),
      p_value_refit = unname(coef_table["age", "Pr(>|t|)"]),
      numeric_code_reproduction_beta = unname(published_coef_table["age", "Estimate"]),
      numeric_code_reproduction_p_value = unname(published_coef_table["age", "Pr(>|t|)"]),
      published_age_beta_log2_per_year = as.numeric(ref$published_age_beta_log2_per_year),
      published_p_value = as.numeric(ref$published_p_value),
      published_bh_adjusted_p_value = as.numeric(ref$published_bh_adjusted_p_value),
      beta_difference = age_beta - as.numeric(ref$published_age_beta_log2_per_year),
      max_cooks_distance = max(cooks, na.rm = TRUE),
      max_absolute_standardized_residual = max(abs(rstandard(model)), na.rm = TRUE),
      shapiro_wilk_p_value = shapiro.test(residuals(model))$p.value,
      loo_beta_min = min(loo),
      loo_beta_max = max(loo),
      loo_sign_changes = any(sign(loo) != sign(age_beta)),
      loo_effect_ratio_min = 2^(20 * min(loo)),
      loo_effect_ratio_max = 2^(20 * max(loo)),
      ratio_20_years = 2^(20 * age_beta),
      ratio_20_years_ci_low = 2^(20 * unname(interval[[1]])),
      ratio_20_years_ci_high = 2^(20 * unname(interval[[2]]))
    )
  )
}

groups <- split(values, interaction(values$gene_symbol, values$protein_id, drop = TRUE))
results <- lapply(groups, fit_one)
out <- as.data.frame(do.call(rbind, lapply(results, as.data.frame)), stringsAsFactors = FALSE)
reproduction_error <- max(abs(
  as.numeric(out$numeric_code_reproduction_beta) -
    as.numeric(out$published_age_beta_log2_per_year)
))
if (reproduction_error > 1e-6) stop("Numeric-code refit did not reproduce published protein age betas")
write.table(out, output_file, sep = "\t", row.names = FALSE, quote = FALSE, na = "NA")
cat("Fitted", nrow(out), "protein groups from", length(unique(values$donor_id)), "paired donors.\n")
cat("Largest factor-coded difference from published age beta:", max(abs(as.numeric(out$beta_difference))), "\n")
cat("Largest numeric-code reproduction error:", reproduction_error, "\n")
cat("Wrote", output_file, "\n")
