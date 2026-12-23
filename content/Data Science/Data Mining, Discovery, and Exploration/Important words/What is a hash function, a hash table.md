---
title: "What is a hash function, a hash table?"
tags:
  - data-science
  - data-mining-discovery-and-exploration
  - important-words
maturity: seedling
source: index.rmd L7865-7903
---

A hash function is a function that uses a key, value structure to calculate and return a value based on the key. This converts input data into a fixed-size numeric value called a hash code, or a hash value. This is used to store or retrieve the associated data within a hash table. 

Arrays and hash tables are different in these ways:

1. Arrays
  * Require a numeric index
  * Need the exact index to retrieve the data
  * Fixed memory
2. Hash Table
  * Index is calculated by key (string, number, etc)
  * Only need the key, not the position
  * Dynamic in size, when performance degrades, resize and retrieve at O(1)
3. What does a good hash look like?
  * Deterministic, reliably produces the same output
  * Uniform distribution to minimize collision
  * Fast and efficient
  * Minimize collisions, Different inputs produce different hash values

Examples

```r
mmh3 <- import("mmh3")
py$mmh3 <- mmh3

# Hash for 32
mmh3$hash("Hello")
mmh3$hash("Hello", seed = 5L, signed = TRUE)

# Hash for 64 128
mmh3$hash("Hello")
mmh3$hash64(key = "Hello", seed = 0L, x64arch= TRUE, signed = TRUE)
mmh3$hash64("Hello", seed = 0L, x64arch= FALSE, signed = TRUE)

py_run_string("hash128_str = str(mmh3.hash128('Hello'))")
hash128_str <- py$hash128_str
print(hash128_str)
```

Output:

```text
## [1] 316307400
## [1] -196410714
## [1] 316307400
## [[1]]
## [1] 1440007196
## 
## [[2]]
## [1] 689067332
## [[1]]
## [1] 593538630
## 
## [[2]]
## [1] -1387940876
## [1] "212681241822374483335035321234914329628"
```
