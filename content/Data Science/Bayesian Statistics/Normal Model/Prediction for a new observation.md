---
title: "Prediction for a new observation"
tags:
  - data-science
  - bayesian-statistics
  - normal-model
maturity: seedling
source: index.rmd L5770-5793
---


Use the posterior distribution for $theta$ after seeing data

Posterior mean of $\theta$: $\mu_n$
Posterior variance of $\theta$: $\tau_n^2$
this also represents our uncertainty about the center of the population

Now, the new observation $\tilde{Y}$ is the sum of:

$\theta \sim \operatorname{Normal}(\mu_n, \tau_n^2)$
$\tilde{\epsilon} \sim \operatorname{Normal}(0, \sigma^2)$ (independent noise)

Sum of independent normals is normal:
$$
\tilde{Y} \mid y_1, ..., y_n, \sigma^2 \sim \operatorname{Normal}(\mu_n, \tau_n^2 + \sigma^2)
$$
mean $\mathrm{E}[\tilde{Y} \mid y_1, ..., y_n, \sigma^2] = \mu_n$
variance $\operatorname{Var}[\tilde{Y} \mid y_1, ..., y_n, \sigma^2] = \tau_n^2 + \sigma^2$

$\sigma^2$ is t irreducible noise that can't be predicted. The total uncertainty of $\tilde{Y}$ is at least $\sigma^2$, but bigger if uncertain about $\theta$.

uncertainty is a combination about how well you know the mean and how much natural variability is in the data.
