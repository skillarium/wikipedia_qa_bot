#!/usr/bin/env Rscript
# Project 33: Wikipedia QA Bot (R twin)
args <- commandArgs(trailingOnly=FALSE)
file_arg <- grep('^--file=', args, value=TRUE)
root <- if (length(file_arg)) dirname(normalizePath(sub('^--file=', '', file_arg))) else getwd()
output_dir <- file.path(root, 'output')
labels <- c("answer")
ask <- function(prompt) {
  cat(prompt)
  line <- readLines('stdin', n=1, warn=FALSE)
  if (length(line) == 0) return('')
  trimws(line)
}
cat('Wikipedia QA Bot
')
cat('Concept: Information retrieval
')
cat('R twin demo. Either language alone works.
')
cat('1) List sample labels
2) Predict from typed label/text
3) Quit
')
choice <- ask('Choose: ')
if (choice == '1') {
  if (length(labels) == 0) cat('(no class labels)
') else for (lab in labels) cat('-', lab, '
')
} else if (choice == '2') {
  text <- tolower(ask('Type a label or description: '))
  hit <- NA
  if (length(labels) > 0) {
    for (lab in labels) if (grepl(lab, text, fixed=TRUE)) hit <- lab
    if (is.na(hit)) hit <- labels[[1]]
  } else hit <- 'ok'
  cat('Prediction:', hit, '
')
  if (!dir.exists(output_dir)) dir.create(output_dir, recursive=TRUE)
  write.csv(data.frame(source=text, label=hit), file.path(output_dir, 'last_result.csv'), row.names=FALSE)
} else cat('Bye!
')
cat('Kid meaning: Answer questions from a small local paragraph knowledge base.
')
