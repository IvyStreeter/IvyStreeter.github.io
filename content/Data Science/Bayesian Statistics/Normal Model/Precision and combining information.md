---
title: "Precision and combining information"
tags:
  - data-science
  - bayesian-statistics
  - normal-model
maturity: seedling
source: index.rmd L5741-5769
---


posterior variance for the mean, $\tau_n^2$, is determined by combining the inverse variances (precisions) from the prior and the data:
$$
  \frac{1}{\tau_n^2} = \frac{1}{\tau_0^2} + \frac{n}{\sigma^2}
$$

$\tau_0^2$ prior variance (how uncertain you are about the prior mean)
$\sigma^2$ data variance (spread of the data)
$n$ sample size

Precision is the inverse of variance:
Prior precision: $1/\tau_0^2$
Data precision: $n/\sigma^2$ (since you have n data points, each with variance $\sigma^2$)
Posterior precision: $1/\tau_n^2$

Posterior mean is a weighted average number of "prior" and "data" observations\
$$
  \mu_n = \frac{1/\tau_0^2}{1/\tau_0^2 + n/\sigma^2} \mu_0 + \frac{n/\sigma^2}{1/\tau_0^2 + n/\sigma^2} \bar{y}
$$
Prior mean weight: $1/\tau_0^2$
Sample mean weight: $n/\sigma^2$

If you think of your prior as coming from κ0 "pseudo-observations" with variance $\sigma^2$, set $\tau_0^2 = \sigma^2 / \kappa_0$, and the formula simplifies to:
$$
  \mu_n = \frac{\kappa_0}{\kappa_0 + n} \mu_0 + \frac{n}{\kappa_0 + n} \bar{y}
$$
The final posterior belief about the mean is a compromise between prior belief and evidence from the data, weighted by reliability (precision). With more data, the posterior reliers on the sample mean more than the prior.
