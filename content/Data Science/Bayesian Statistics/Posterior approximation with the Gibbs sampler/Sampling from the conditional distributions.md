---
title: "Sampling from the conditional distributions"
tags:
  - data-science
  - bayesian-statistics
  - posterior-approximation-with-the-gibbs-sampler
maturity: budding
source: index.rmd L6294-6343
---


Sampling from the join posterior distribution of $\theta$ and $\sigma^2$ given the data $p(\theta, \sigma^2 | y_1, \ldots, y_n)$ is difficult because in the [[Data Science/Bayesian Statistics/Posterior approximation with the Gibbs sampler/A semiconjugate prior distribution|semiconjugate prior]], the joint distribution is not in a standard form.

Based on the Gibbs sample, instead of sampling form the join distribution directly, you can sample alternately from the conditional distributions. This allows you to generate samples from the joint posterior. Overall, this also allows Bayesian inference to estimate parameters even though the direct analytical or discrete-grid methods are infeasible.

- $p(\theta | \sigma^2, y_1, \ldots, y_n)$ \
- $p(\sigma^2 | \theta, y_1, \ldots, y_n)$ \

Here's an example of deriving the conditional for precision $\tilde{\sigma}^2$. Suppose you know the value of $\theta$. Then, the conditional distribution of $\tilde{\sigma}^2$ (where $\tilde{\sigma}^2 = 1/\sigma^2$) given $\theta$ and the data is: \ 

$$
p(\tilde{\sigma}^2 | \theta, y_1, ..., y_n) \propto p(y_1, ..., y_n | \theta, \tilde{\sigma}^2) \, p(\tilde{\sigma}^2)
$$

Plug in the normal likelihood and gamma prior for $\tilde{\sigma}^2$: \

$$
\propto (\tilde{\sigma}^2)^{n/2} \exp\left(-\tilde{\sigma}^2 \sum_{i=1}^n (y_i - \theta)^2 / 2 \right) \times (\tilde{\sigma}^2)^{\nu_0/2 - 1} \exp(-\tilde{\sigma}^2 \nu_0 \sigma_0^2 / 2)
$$

Combine exponents and powers and you the kernel of a gamma distribution for $\tilde{\sigma}^2$, or equivalently, an inverse-gamma for $\sigma^2$. \
$$
\propto (\tilde{\sigma}^2)^{(\nu_0 + n)/2 - 1} \exp\left(-\tilde{\sigma}^2 [\nu_0 \sigma_0^2 + \sum_{i=1}^n (y_i - \theta)^2 ] / 2\right)
$$

For the parameters for the update posterior are: \
Let: \
- $\nu_n = \nu_0 + n$ \
- $\sigma_n^2(\theta) = \frac{1}{\nu_n} \left[ - \nu_0 \sigma_0^2 + n s_n^2(\theta) \right]$ \
- $s_n^2(\theta) = \frac{1}{n} \sum_{i=1}^n (y_i - \theta)^2$ \

Therefore: \ 

$$
\sigma^2 | \theta, y_1, ..., y_n \sim \text{Inv-Gamma}\left(\frac{\nu_n}{2}, \frac{\nu_n \sigma_n^2(\theta)}{2}\right)
$$

The Gibbs sample procedure can now use the full conitional distributions to sample from the joint posterior: \

1. Initialize with a value for $\sigma^{2(1)}$ (or $\theta^{(1)}$. You can use a random value or a value informed by the data (e.g., the sample variance or mean).
2. Repeat for many iterations: \

- Sample $\theta^{(t)}$ from $p(\theta | \sigma^{2(t-1)}, y_1, ..., y_n)$ (this is a normal distribution). \
- Sample $\sigma^{2(t)}$ from $p(\sigma^2 | \theta^{(t)}, y_1, ..., y_n)$ (this is an inverse-gamma distribution).

Each pair $(\theta^{(t)}, \sigma^{2(t)})$ after a burn-in period is (approximately) a sample from the joint posterior.

- Even though you cannot sample from the joint posterior directly, you can sample from each parameter's conditional distribution.
- By alternately sampling from these conditionals ([[Data Science/Bayesian Statistics/Posterior approximation with the Gibbs sampler/Gibbs sampling|Gibbs sampling]]), you generate a sequence whose stationary distribution is the desired joint posterior.
