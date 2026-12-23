---
title: "Monte Carlo sampling"
tags:
  - data-science
  - bayesian-statistics
  - normal-model
maturity: budding
source: index.rmd L5878-5922
---

It is common to want to analyse population mean, standard deviation, quantiles, probabilities, and credible intervals, however, the posterior for parameted $\theta$ depends on the unknown variance of $\sigma^2$ and the joint posterior is not a simple normal distribution.

for the posterior structure, the conditional posterior mean given variance is normal is
$$
  \theta | \sigma^2, y \sim \operatorname{Normal}(\mu_n, \sigma^2 / \kappa_n)
$$
the marginal posterior for the variance is the inverse-gamma:
$$
  \sigma^2 | y \sim \text{Inverse-Gamma}(\nu_n/2, \nu_n \sigma_n^2 / 2)
$$
but you want to discuss about $\theta$ **marginally**, not just conditionally. We can perform [[Data Science/Bayesian Statistics/Monte Carlo Approximation/index|Monte Carlo Sampling]] to generate samples from the join posterior:
$p(\theta, \sigma^2 | y_1, ..., y_n)$

1. Sample $\sigma^{2(s)}$ from its marginal posterior:\
$$
   \sigma^{2(s)} \sim \text{Inverse-Gamma}(\nu_n / 2, \nu_n \sigma_n^2 / 2)
$$

2. Sample $\theta^{(s)}$ from its conditional posterior given $\sigma^{2(s)}$\
$$
   \theta^{(s)} \sim \operatorname{Normal}(\mu_n, \sigma^{2(s)} / \kappa_n)
$$
This is repeated $S$ times to get $S$ pairs $(\theta^{(s)}, \sigma^{2(s)})$.

This works because each $\theta^{(s)}$ is a conditional on a different sampled value of $\sigma^{2(s)}$ ie conditional posterior $p(\theta | \sigma^{2(s)}, y)$.

The set of $\{\theta^{(1)}, ..., \theta^{(S)}\}$ are samples from the marginal posterior of $\theta$ and represent the fun uncertainty about $\theta$ after accounting for both mean and variance. These can be used to compute anything about the posterior of $\theta$ like:\

- Posterior mean: average of samples
- Posterior sd: standard deviation of samples
- Credible intervals: quantiles of samples
- Probabilities: proportion of samples with desired property


the marginal posterior of $\theta$ is a t-distribution:\

$$
t(\theta) = \frac{\theta - \mu_n}{\sigma_n / \sqrt{\kappa_n}}
$$

with $\nu_0 + n$ degrees of freedom (if the prior is small
then close to classical $t_{n-1}$ distribution).

This is useful because it allows you to work through complex posteriors that may not be writable. It also lets you estimate expectations, std, quantiles, and probabilities even if the formula is not simple.
