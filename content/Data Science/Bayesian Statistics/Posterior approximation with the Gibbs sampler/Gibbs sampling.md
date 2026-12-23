---
title: "Gibbs sampling"
tags:
  - data-science
  - bayesian-statistics
  - posterior-approximation-with-the-gibbs-sampler
maturity: seedling
source: index.rmd L6344-6377
---


- You have data $y_1, ..., y_n$ \
- You have two unknowns: the mean $\theta$ and variance $\sigma^2$. \
- You want to sample from the joint posterior $p(\theta, \sigma^2 \mid y_1, ..., y_n)$. \
- You know how to sample from the *full conditional distributions*: \
    - $p(\theta \mid \sigma^2, y_1, ..., y_n)$
    - $p(\sigma^2 \mid \theta, y_1, ..., y_n)$

The Gibbs sampler generates samples from the joint posterior by alternating between the full conditionals: \
Given current values $\theta^{(s)}$ and $\sigma^{2(s)}$:

1. Sample $\theta$ given $\sigma^2$: \ 
$$
   \theta^{(s+1)} \sim p(\theta \mid \sigma^{2(s)}, y_1, ..., y_n)
$$
2. Sample $\sigma^2$ given new $\theta$: \
$$
   \sigma^{2(s+1)} \sim p(\sigma^2 \mid \theta^{(s+1)}, y_1, ..., y_n)
$$
3. Update your state: $(\theta^{(s+1)}, \sigma^{2(s+1)})$.

Repeat this process for many steps and the sequence of samples $\{ (\theta^{(s)}, \sigma^{2(s)}) \}$ is called a Markov chain. The samples are dependent on the latest values.

$$
\begin{align*}
n s_{n}^{2}(\theta) &= \sum_{i=1}^{n} (y_{i} - \theta)^{2} \\
&= \sum_{i=1}^{n} (y_{i} - \bar{y} + \bar{y} - \theta)^{2} \\
&= \sum_{i=1}^{n} \left[ (y_{i} - \bar{y})^{2} + 2(y_{i} - \bar{y})(\bar{y} - \theta) + (\bar{y} - \theta)^{2} \right] \\
&= \sum_{i=1}^{n} (y_{i} - \bar{y})^{2} + 0 + \sum_{i=1}^{n} (\bar{y} - \theta)^{2} \\
&= (n-1)s^{2} + n(\bar{y} - \theta)^{2}.
\end{align*}
$$
