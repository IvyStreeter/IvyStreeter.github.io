---
title: "Old bookdown build settings"
tags:
  - unsorted
draft: true
---

Build settings of the old bookdown site, kept verbatim for reference. Not used by Quartz.

## index.rmd front matter and setup chunk (L1-41)

````text
---
title: 'Perpetually trying to remember what I forgot'
output: 
  bookdown::gitbook:
    number_sections: true
    split_by: section
    toc_depth: 5
    fig_width: 10         
    fig_height: 10
    fig_align: "center"
    config:
      toc:
        #collapsed: true
        collapse: section
    knitr:
          opts_chunk:
            engine: python
---
```{r setup, include=FALSE}
library(ggplot2)
library(tidyverse)
library(readr)
library(reshape2)
library(readxl)
library(formatR)
library(mosaic)
library(dplyr)
library(stringr)
library(tidyr)
library(patchwork)
library(openxlsx)
library(formatR)
library(reticulate)
use_python("/Users/ivy/miniforge3/envs/DigitalGarden/bin/python", required = TRUE)
py_config()

rm(list = ls())
gc()
knitr::opts_chunk$set(echo = TRUE, tidy.opts = list(width.cutoff = 60), tidy = TRUE)
```

````

## _bookdown.yml

````text
book_filename: "my-book"
language:
  ui:
    chapter_name: "Chapter "

rmd_files:
  - index.Rmd
  - statistical-inference.Rmd
  - bayesian-statistics.Rmd
  - assignments
  - quizzes
  
````

## preamble.tex

````text
\usepackage{bbm}
````
