source("scripts/audit_gse289489_coverage.R")
meta <- data.frame(sample=1:8,treatment=rep(c("DMSO","11j"),each=4),tl=rep(c(2,2,2,0),2))
tab <- data.frame(sample=1:8,XF="ENSG00000130635",junction_start="134830045",
                  junction_end="134834970",n=20L)
alt <- tab[c(1,2,4,5),]
alt$junction_start <- "134830177"
alt$n <- c(0,19,100,21)
entry <- tab[6,]
entry$junction_start <- "134830177"
entry$junction_end <- "134832741"
run <- function(rows) audit(list(metadf=meta,fractions=list(fractions3=rows)))
d <- run(rbind(tab,alt,entry))
stopifnot(identical(d$reported,c(3L,2L,0L,0L,3L,1L,1L,0L)),
          identical(d$at_least_20,c(3L,0L,0L,0L,3L,1L,1L,0L)),
          all(is.na(d$mean_n[d$reported < 3L])),
          all(d$mean_n[d$reported == 3L]==20),
          inherits(try(run(rbind(tab,alt,alt)),silent=TRUE),"try-error"),
          inherits(try(run(tab[-1,]),silent=TRUE),"try-error"))
cat("Aggregate coverage checks passed\n")
