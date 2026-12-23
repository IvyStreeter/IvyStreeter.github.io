---
title: "Joint inference for the mean and variance"
tags:
  - data-science
  - bayesian-statistics
  - normal-model
maturity: budding
source: index.rmd L5794-5821
---


This uses a joint prior on $(\theta, \sigma^2)$. The conjugate priors make it easy to compute the posterior. The parameters of these priors can be interpretated as if they come from previous (pseudo-)data. \

Recall from axioms of probability that a joint distribution for two quantities can be expressed as the product of a conditional probability and a marginal probability:
$$
p(\theta, \sigma^2) = p(\theta | \sigma^2) \, p(\sigma^2)
$$

For a normal distribution, a convinient choice of a prior is $\tau_0^2 = \sigma^2/\kappa_0$, so the prior can be thought of as coming from $\kappa_0$ pseudo-observations with mean $\mu_0$ and variance $\sigma^2$

Prior for the variance: the variance must be positive, so we use the inverse-gamma prior ( a gamma prior for the precision$1/\sigma^2$):
$$
  1/\sigma^2 \sim \operatorname{gamma}\left(\frac{\nu_0}{2}, \frac{\nu_0}{2}\sigma_0^2\right)
$$
$\sigma_0^2$ is the prior guess for the variance,
$\nu_0$ is the "prior sample size" reflecting your confidence in $\sigma_0^2$.

$\mu_0$​: Prior mean for θ \
$\kappa_0$: Number of pseudo-observations supporting μ0​ \
$\sigma_0^2$​: Prior guess for variance \
$\nu_0$​: "Prior sample size" for the variance \

Properties of the inverse-gamma prior\
mean: $E[\sigma^2] = \sigma_0^2 \frac{\nu_0/2}{\nu_0/2-1}$\
mode: $\sigma_0^2 \frac{\nu_0/2}{\nu_0/2+1} < \sigma_0^2 < E[\sigma^2]$\
Variance decreases as $\nu_0$ increases (more prior data, more certainty).
