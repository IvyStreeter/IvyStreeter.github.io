---
title: "Conjugate analysis"
tags:
  - data-science
  - bayesian-statistics
  - normal-model
maturity: budding
source: index.rmd L5686-5740
---

Useful and most utilixed for data analysis because of the central limit theorem and due to simple model with separate parameters for mean and variance.
$$
p(y \mid \theta, \sigma^2) = \frac{1}{\sqrt{2\pi\sigma^2}} \exp\left(-\frac{1}{2}\left(\frac{y-\theta}{\sigma}\right)^2\right), \quad -\infty < y < \infty
$$
- the distribution is symmetric about θ, and the mode, median and mean are all equal to $\theta$
- Mean, median, and more are all equal to $\theta$.
- about 95% of the population lies within two standard deviations ($\pm 2\sigma$) of the mean (more precisely, 1.96 standard deviations ($\pm 1.96\sigma$))
- if $X \sim \operatorname{Normal}(\mu, \tau^2)$, $Y \sim \operatorname{Normal}(\theta, \sigma^2)$ and $X$ and $Y$ are independent, then for constants $a, b$:\
$$
  aX + bY \sim \operatorname{Normal}(a\mu + b\theta, a^2\tau^2 + b^2\sigma^2)
$$
- the dnorm, rnorm, pnorm, and qnorm commands in R take the standard deviation $\sigma$ as their argument, not the variance $\sigma^2$. Be very careful about this when using R - confusing as these can drastically change your results.

**Inference for the mean, condinitional on the variance:**\
Suppose you observe $Y_1, Y_2, \ldots, Y_n$ and assume iid.
$$
Y_i \sim \operatorname{Normal}(\theta, \sigma^2)
$$

The joing probability (likelihood) of seeing you data given $\theta, \sigma^2$ is:

$$
p(y_1, \ldots, y_n | \theta, \sigma^2) = \prod_{i=1}^n \frac{1}{\sqrt{2\pi\sigma^2}} \exp\left( -\frac{1}{2} \left( \frac{y_i - \theta}{\sigma} \right)^2 \right )
$$

$$
= (2\pi\sigma^2)^{-n/2} \exp\left( -\frac{1}{2} \sum_{i=1}^n \left( \frac{y_i - \theta}{\sigma} \right)^2 \right )
$$

which we can expand on the quadratic term in the exponent to get : \
$$
\sum_{i=1}^n \left( \frac{y_i - \theta}{\sigma} \right)^2 = \frac{1}{\sigma^2} \sum y_i^2 - 2\frac{\theta}{\sigma^2} \sum y_i + n\frac{\theta^2}{\sigma^2}
$$
therefore, the likelihood depends on $\sum y_i$ the sample mean and $\sum y_i^2$. These are the sufficent statistics.

**Updating based on prior belief**

If you started with a normal prior, the posterior is also normal.
$$
\theta \sim \operatorname{Normal}(\mu_0, \tau_0^2)
$$
$$
p(\theta | y_1, \ldots, y_n, \sigma^2) \sim \operatorname{Normal}(\mu_n, \tau_n^2)
$$
$$
\tau_n^2 = \frac{1}{ \frac{1}{\tau_0^2} + \frac{n}{\sigma^2} }
$$
$$
\mu_n = \frac{ \frac{1}{\tau_0^2} \mu_0 + \frac{n}{\sigma^2} \bar{y} }{ \frac{1}{\tau_0^2} + \frac{n}{\sigma^2} }
$$

$\mu_0, \tau_0^2$ are the prior mean and variance
$\bar{y}$ is sample mean
