---
title: "Important words"
tags:
  - data-science
  - data-mining-discovery-and-exploration
source: index.rmd L7850-8057
---


In the concept of TF.IDF, term frequency times inverse document frequency, our goal is to classify documents based on words presented. It is computed as follows:

$f_{ij}$ = number of occurances 
$i$ = word
$\$j$ = document

$$
TF_{ij} = \frac{f_{ij}}{\max_k f_{kj}}
$$

normalized by dividing by the maximum number of occurance of any terms, maybe excluding stop terms



## What is a hash function, a hash table?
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


## Hashing for managing massive data sets

MapReduce is a system implement large scale calculations on computing clusters. Efficient algorithms stem from communication costs which can be traded with parallelism.




## Scalable hypothesis test algorithms for data mining


Exercise 1.3.1**  
Suppose there is a repository of ten million documents. What (to the nearest integer) is the IDF for a word that appears in (a) 40 documents (b) 10,000 documents?

$$
\text{IDF} = \log \left(\frac{N}{df}\right)
$$

$N$ = total number of documents
$df$ = number of documents containing the word

```r
N <- 10000000
df <- 40

IDF <- round(log(N/df))
print(IDF)

df <- 10000
IDF <- round(log(N/df))
print(IDF)
```

Output:

```text
## [1] 12
## [1] 7
```

**Exercise 1.3.2**  
Suppose there is a repository of ten million documents, and word $w$ appears in 320 of them. In a particular document $d$, the maximum number of occurrences of a word is 15. Approximately what is the TF.IDF score for $w$ if that word appears (a) once (b) five times?

$$
TF = \frac{f_{w,d}}{\max_k f_{k,d}}
$$

and

$$
IDF = \log \left(\frac{N}{df}\right)
$$

$$
TF \times IDF
$$

```r
N <- 10000000
df <- 320
d <- 15

IDF <- round(log(N/df))
print(IDF)

w  <- 1
TF <- w / d
TFIDF <- TF * IDF
print(TFIDF)

w <- 5
TF <- w / d
TFIDF <- TF * IDF
print(TFIDF)
```

Output:

```text
## [1] 10
## [1] 0.6666667
## [1] 3.333333
```

**Exercise 1.3.3**  
Suppose hash-keys are drawn from the population of all nonnegative integers that are multiples of some constant $c$, and hash function $h(x)$ is $x \bmod 15$. For what values of $c$ will $h$ be a suitable hash function, i.e., a large random choice of hash-keys will be divided roughly equally into buckets?

Hash function: $h(x) = x \bmod 15$

```r
# gcd (greatest common divisor)
gcd <- function(a, b) {
  if (b == 0) return(a)
  else return(gcd(b, a %% b))
}

# Check values of c from 1 to 15
c_values <- 1:15

# Compute gcd with 15 for each c
gcd_values <- sapply(c_values, function(c) gcd(c, 15))

# Find values of c where gcd == 1 
coprime_c <- c_values[gcd_values == 1]

print(coprime_c)
```

Output:

```text
## [1]  1  2  4  7  8 11 13 14
```

Values not divisable by 15, 3 or 5.

**Exercise 1.3.4**  
In terms of $e$, give approximations to  
(a) $(1.01)^{500}$  
(b) $(1.05)^{1000}$  
(c) $(0.9)^{40}$  

```r
a <- 0.01
b <- 500

1.01^500
exp(0.01*500)

a <- 0.05
b <- 1000

1.05^1000
exp(0.05*1000)

0.9^40
(1-0.1)^40
exp(-0.1*40)

```

Output:

```text
## [1] 144.7728
## [1] 148.4132
## [1] 1.546319e+21
## [1] 5.184706e+21
## [1] 0.01478088
## [1] 0.01478088
## [1] 0.01831564
```

**Exercise 1.3.5**  
Use the Taylor expansion of $e^{x}$ to compute, to three decimal places:  
(a) $e^{1/10}$  
(b) $e^{-1/10}$  
(c) $e^{2}$

Taylor's expansion

$$
e^{x} = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \frac{x^4}{4!} + \cdots
$$


```r

# Taylor's function
exp_taylor <- function(x,n=10){
  sum <- 0
  for (i in 0:(n-1)){
    sum <- sum+(x^i)/factorial(i)
  }
  return(sum)
}

#a
e_x1 <- exp_taylor(1/10,10)

#b
e_x2 <- exp_taylor(-1/10,10)

#c
e_x3 <- exp_taylor(2,10)
print(c(e_x1, e_x2, e_x3))
```

Output:

```text
## [1] 1.1051709 0.9048374 7.3887125
```
