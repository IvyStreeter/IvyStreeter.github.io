---
title: "A semiconjugate prior distribution"
tags:
  - data-science
  - bayesian-statistics
  - posterior-approximation-with-the-gibbs-sampler
maturity: budding
source: index.rmd L6176-6235
---


Modeling data $Y_1, \ldots, Y_n$ i.i.d. obs. from a normal distribution with mean $\theta$ and variance $\sigma^2$: \ 
$$
Y_i \sim \text{Normal}(\theta, \sigma^2)
$$

**Conjugate Priors**\
Normal conjugate prior
$$
p(\theta \mid \sigma^2) = \text{Normal}\left(\mu_0, \frac{\sigma^2}{\kappa_0}\right)
$$
$$
1/\sigma^2 \sim \text{Gamma}\left(\nu_0/2, \nu_0 \sigma_0^2/2\right)
$$
The prior variance of $\theta$ depends on the unknown variance of $\sigma^2$ and the $\mu_0$ represents the mean from $\kappa_0$ prior pseudo-observations with variance $\sigma^2$.

- clean, easy to calculate from \ 

However, dependence of $\theta$ and $\sigma^2$ may not be desireable and you may want the mean to be independent of the uncertainty. 

A semiconjugate prior breaks dependence by specifying independent priors for $\theta$ and $\sigma^2$: \
$$
\theta \sim \text{Normal}(\mu_0, \tau_0^2)
$$

- The prior variance $\tau_0^2$ for $\theta$ is fixed and does not depend on $\sigma^2$ \
- Therefore, the joint prior is $p(\theta, \sigma^2) = p(\theta) \times p(\sigma^2)$
- This add model flexibility

Posterior calculations given $Y_1, \ldots, Y_n$ with likelihood $Y_i \sim \text{Normal}(\theta, \sigma^2)$: \ 

- conditional posterior $p(\theta \mid \sigma^2, y_1, \ldots, y_n)$ is normal: \
$$
  \theta \mid \sigma^2, y_1, \ldots, y_n \sim \text{Normal}(\mu_n, \tau_n^2)
$$
$$
  \mu_n = \frac{\mu_0/\tau_0^2 + n\bar{y}/\sigma^2}{1/\tau_0^2 + n/\sigma^2}
  \quad \text{and} \quad
  \tau_n^2 = \left(\frac{1}{\tau_0^2} + \frac{n}{\sigma^2}\right)^{-1}
$$

- The marginal posterior for $\sigma^2$ is not a standard distribution.

**Conjugate vs. Semiconjugate Posterior Sampling**
Conjugate case $\tau_0^2 \propto \sigma^2$: \

- Posterior for $\sigma^2$ is inverse-gamma.
- Posterior for $\theta \mid \sigma^2, \text{data}$ is normal.
- You can use [[Data Science/Bayesian Statistics/Posterior approximation with the Gibbs sampler/Gibbs sampling|Gibbs sampling]] directly: alternate between sampling $\sigma^2$ and $\theta$ from their standard conditional distributions.

Semiconjugate Case $\tau_0^2$ fixed: \
- Posterior for $\theta \mid \sigma^2, \text{data}$ is still normal.
= But the marginal posterior for $\sigma^2$is not a gamma or inverse-gamma—it's more complicated.
- This makes direct Gibbs sampling or analytic integration more challenging.

With semiconjugate priors you gain flexibility by being able to specify mean and variance seprately, sometimes this is also more realistic.

The computation is harder as the marginal for $\sigma^2$ is not a standard form.
