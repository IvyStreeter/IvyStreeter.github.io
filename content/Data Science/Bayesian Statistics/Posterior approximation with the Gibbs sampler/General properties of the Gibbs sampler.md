---
title: "General properties of the Gibbs sampler"
tags:
  - data-science
  - bayesian-statistics
  - posterior-approximation-with-the-gibbs-sampler
maturity: budding
source: index.rmd L6378-6439
---


Vector of parameters
$$
\boldsymbol{\phi} = \{\phi_1, \phi_2, \ldots, \phi_p\}
$$
 where you are interested in sampling from their joint posterior distribution (e.g. $p(\theta, \sigma^2 \mid y_1, \ldots, y_n)$ in the [[Data Science/Bayesian Statistics/Normal Model/index|normal model]])

The Gibbs sample generates this algorithm: \
Given the starting point $\phi^{(0)} = \{\phi_1^{(0)}, \ldots, \phi_p^{(0)}\}$, for each iteration $s = 1, 2, ..., S$ each parameter using the full conditional distribution: \

1. Sample the first parameter \ 
$$
   \phi_1^{(s)} \sim p\left(\phi_1 \mid \phi_2^{(s-1)}, \phi_3^{(s-1)}, \ldots, \phi_p^{(s-1)}\right)
$$
  using the most recent values for all parameters
2. Sample the second parameter \
$$
   \phi_2^{(s)} \sim p\left(\phi_2 \mid \phi_1^{(s)}, \phi_3^{(s-1)}, \ldots, \phi_p^{(s-1)}\right)
$$
  update only the parameter you just sampled, $\phi_1$, use the most recent value for the rest. \
3. Continue for all parameters \
$$
   \phi_p^{(s)} \sim p\left(\phi_p \mid \phi_1^{(s)}, \ldots, \phi_{p-1}^{(s)}\right)
$$

New vector generated: \
$\phi^{(s)} = \{\phi_1^{(s)}, ..., \phi_p^{(s)}\}$ \

- The next state depending on the previous state is called a **Markov property** and the sequence is called a **Markov chain**
- Under certain mild conditions, the distribution of $\phi^{(s)}$ will converge to the target posterior $p(\phi)$, regardless of where you started.

According to the [[Data Science/Bayesian Statistics/Monte Carlo Approximation/index|Monte Carlo Approximation]], as $s \to \infty$ the distribution of the samples approaches the target distribution for any region A. 
$$
\text{Pr}(\phi^{(s)} \in A) \to \int_A p(\phi) d\phi
$$

For a function of the parameter $g(\phi)$, the sample mean converges on the posterior mean as $S \to \infty$: \

$$
\frac{1}{S} \sum_{s=1}^S g(\phi^{(s)}) \to \mathbb{E}[g(\phi)] = \int g(\phi) p(\phi) d\phi
$$

Once there are a large collection of samples $\{\phi^{(1)}, \ldots, \phi^{(S)}\}$ you can: \
- Estimate posterior means, medians, quantiles, credible intervals, etc.
- Approximate posterior probabilities, e.g. $\Pr(\phi \leq c \mid y)$.
$$
\frac{1}{S} \sum_{s=1}^S \phi^{(s)} \approx \mathbb{E}[\phi|y]
$$

$$
\frac{1}{S} \sum_{s=1}^S 1(\phi^{(s)} \leq c) \approx \Pr(\phi \leq c | y)
$$

**Distinguishing model from approximation:**
- Model specification: Define your likelihood $p(y|\phi)$ and prior $p(\phi)$: \
$$
p(\phi \mid \mathbf{y}) = \frac{p(\phi)\,p(\mathbf{y} \mid \phi)}{p(\mathbf{y})} = \frac{p(\phi)\,p(\mathbf{y} \mid \phi)}{\int p(\phi)\,p(\mathbf{y} \mid \phi)\, d\phi}
$$
After this, there is no more modeling or estimation, all that is left is the posterior summary which is a description of the posterior distribution $p(\phi|y)$. This information may be posterior means, medians, modes, predictive probabilities and confidence regions.

- Monte Carlo and [[Data Science/Bayesian Statistics/Posterior approximation with the Gibbs sampler/Introduction to MCMC diagnostics|MCMC]] sampling algorithms are not models. They do not generate more information and are simply approximation computational tools used to explore and and summarize a given posterior of $p(y|\phi)$. 
