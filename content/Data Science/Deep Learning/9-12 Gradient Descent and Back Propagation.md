---
title: "9/12 Gradient Descent and Back Propagation"
tags:
  - data-science
  - deep-learning
maturity: seedling
source: index.rmd L7648-7663
---

We introduce the gradient descent, auto-differentiation, and backpropagation the algorithms which make large scale NNs feasible.

Derivatives

```r
library(Deriv)
f <- quote(w)
J <- expression(w^2)

# Wrt w
dJ <- Deriv(J,"w")

print(dJ)
```

Output:

```text
## expression(2 * w)
```
