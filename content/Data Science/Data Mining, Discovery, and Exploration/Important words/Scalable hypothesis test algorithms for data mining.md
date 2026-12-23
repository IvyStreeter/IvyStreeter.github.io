---
title: "Scalable hypothesis test algorithms for data mining"
tags:
  - data-science
  - data-mining-discovery-and-exploration
  - important-words
maturity: budding
source: index.rmd L7910-8057
---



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
Suppose hash-keys are drawn from the population of all nonnegative integers that are multiples of some constant $c$, and [[Data Science/Data Mining, Discovery, and Exploration/Important words/What is a hash function, a hash table|hash function]] $h(x)$ is $x \bmod 15$. For what values of $c$ will $h$ be a suitable hash function, i.e., a large random choice of hash-keys will be divided roughly equally into buckets?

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
