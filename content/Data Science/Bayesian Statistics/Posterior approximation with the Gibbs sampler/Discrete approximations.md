---
title: "Discrete approximations"
tags:
  - data-science
  - bayesian-statistics
  - posterior-approximation-with-the-gibbs-sampler
maturity: budding
source: index.rmd L6236-6293
---


We want to approximate the joint posterior distribution of our parameters $\theta$ and $\tilde{\sigma}^2$ (where $\tilde{\sigma}^2 = 1/\sigma^2$, the precision), given observed data $y_1, \ldots, y_n$.
The posterior is: \ 

$$
p(\theta, \tilde{\sigma}^2 \mid y_1, \ldots, y_n)
$$

For many models, this posterior does not have a simple, closed form from which we can sample directly or compute probabilities exactly. However, when you have a small number of parameters, the understanding of the posterior distribution is straightforward and practical. We will replace continuous and potential complicated posterior with a set of probabilities on a grid of parameters. Instead of formulas, tables of numbers that approximate the probabilities at different points are used.

From the joint distribution, we know from Bayes' theorem:
$$
p(\theta, \tilde{\sigma}^2 \mid y_1, \ldots, y_n) = \frac{p(\theta, \tilde{\sigma}^2, y_1, \ldots, y_n)}{p(y_1, \ldots, y_n)}
$$

But the denominator doesn't depend on the parameters. So, relative posterior probabilities for different parameter values can be computed directly from the joint distribution in the numerator. \

This means, for any two sets of parameter values $(\theta_1, \tilde{\sigma}_1^2)$ and $(\theta_2, \tilde{\sigma}_2^2)$: \

$$
\frac{p(\theta_1, \tilde{\sigma}_1^2 \mid y)}{p(\theta_2, \tilde{\sigma}_2^2 \mid y)} = \frac{p(\theta_1, \tilde{\sigma}_1^2, y)}{p(\theta_2, \tilde{\sigma}_2^2, y)}
$$

We can then compute the joint distribution from: \

- The prior on $\theta$: $\text{dnorm}(\theta, \mu_0, \tau_0)$ \
- The prior on $\tilde{\sigma}^2$:$\text{dgamma}(\tilde{\sigma}^2, \nu_0/2, \nu_0 \sigma_0^2/2)$ \ 
- The likelihood: $\prod_{i=1}^n \text{dnorm}(y_i, \theta, 1/\sqrt{\tilde{\sigma}^2})$ \

So: \ 
$$
p(\theta, \tilde{\sigma}^2, y_1, ..., y_n) = \text{dnorm}(\theta, \mu_0, \tau_0) \times \text{dgamma}(\tilde{\sigma}^2, \nu_0/2, \nu_0 \sigma_0^2/2) \times \prod_{i=1}^n \text{dnorm}(y_i, \theta, 1/\sqrt{\tilde{\sigma}^2})
$$

Matricies: Discrete Grid Construction \
Because the posterior is difficult to compute analytically, we approximate it discretely: \

- Choose a grid of possible values for $\theta$: $\{\theta_1, ..., \theta_G\}$ \
Choose a grid of possible values for $\tilde{\sigma}^2$: $\{\tilde{\sigma}_1^2, ..., \tilde{\sigma}_H^2\}$ \

For each combination $(\theta_k, \tilde{\sigma}_l^2)$, compute the joint probability $p(\theta_k, \tilde{\sigma}_l^2, y_1, ..., y_n)$.

Next, normalize to get posterior probabilities. To get a valid joint posterior probability at each grid point, normalize these values so they sum to 1: \
$$
p_D(\theta_k, \tilde{\sigma}_l^2 \mid y_1, ..., y_n) = \frac{p(\theta_k, \tilde{\sigma}_l^2, y_1, ..., y_n)}{\sum_{g=1}^G \sum_{h=1}^H p(\theta_g, \tilde{\sigma}_h^2, y_1, ..., y_n)}
$$
This is the discrete approximation to the true posterior.

Step 6: Marginalizing to Get Marginals
To get the marginal posterior for $\theta_k$ (across all $\tilde{\sigma}^2$):
$$
p_D(\theta_k \mid y_1, ..., y_n) = \sum_{h=1}^H p_D(\theta_k, \tilde{\sigma}_h^2 \mid y_1, ..., y_n)
$$
And similarly for $\tilde{\sigma}_l^2$. \

There are limits for discrete approximations. For two parameters, a fine grid (e.g., 100 values for each) is manageable. For more parameters, the number of grid points grows exponentially (aka the "curse of dimensionality"): for $p$ parameters, $100^p$ grid points are needed. Thus, discrete grid approximation is practical only for models with very few parameters.
