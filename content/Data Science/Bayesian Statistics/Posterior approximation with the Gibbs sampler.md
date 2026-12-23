---
title: "Posterior approximation with the Gibbs sampler."
tags:
  - data-science
  - bayesian-statistics
source: index.rmd L6155-6655
---


In single parameter or two-parameter models, there is some standard or well-known form of the posterior distribution that makes it possible to sample directly. However, this is not the case for multiparameter models. This is because with many coefficients or hierarchial models, the joint posterior distributino can become complex and hard to sample from because:\
- it may not have a closed-form expression\
- it might not be from a standard distribution\
- it may involve complicated dependencies between parameters \ 

Its is possible to sample from the full conditional distribution of each parameter, when this is the case we can use the Gibbs sampler. The Gibbs sampler is a type of Markov Chain Monte Carlo algorithm, interative algorithm that constructs a dependent sequence of the parameter values who distribution convergest to the target join posterior distribution.

The algorithm works as such:
1. Start with initial guesses for all parameters.
2. Update each parameter in turn by sampling from its full conditional distribution, using the current values of all the other parameters.
3. Repeat this process many times.

Through the iterations, the sequence of parameter values forms a Markov chain. Under certain conditions, the distribution of these parameter values will converge to the joint posterior distribution of interest.

This algorithm works because the Markov chain has the correct stationary distribution (the target posterior).
Even though each step only samples from one parameter's conditional distribution, the process as a whole explores the joint space correctly.

Classic cases are the normal models with conjugate of semiconjugate priors


## A semiconjugate prior distribution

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
- You can use Gibbs sampling directly: alternate between sampling $\sigma^2$ and $\theta$ from their standard conditional distributions.

Semiconjugate Case $\tau_0^2$ fixed: \
- Posterior for $\theta \mid \sigma^2, \text{data}$ is still normal.
= But the marginal posterior for $\sigma^2$is not a gamma or inverse-gamma—it's more complicated.
- This makes direct Gibbs sampling or analytic integration more challenging.

With semiconjugate priors you gain flexibility by being able to specify mean and variance seprately, sometimes this is also more realistic.

The computation is harder as the marginal for $\sigma^2$ is not a standard form.


## Discrete approximations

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


## Sampling from the conditional distributions

Sampling from the join posterior distribution of $\theta$ and $\sigma^2$ given the data $p(\theta, \sigma^2 | y_1, \ldots, y_n)$ is difficult because in the semiconjugate prior, the joint distribution is not in a standard form.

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
- By alternately sampling from these conditionals (Gibbs sampling), you generate a sequence whose stationary distribution is the desired joint posterior.


## Gibbs sampling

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


## General properties of the Gibbs sampler

Vector of parameters
$$
\boldsymbol{\phi} = \{\phi_1, \phi_2, \ldots, \phi_p\}
$$
 where you are interested in sampling from their joint posterior distribution (e.g. $p(\theta, \sigma^2 \mid y_1, \ldots, y_n)$ in the normal model)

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

According to the Monte Carlo Approximation, as $s \to \infty$ the distribution of the samples approaches the target distribution for any region A. 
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

- Monte Carlo and MCMC sampling algorithms are not models. They do not generate more information and are simply approximation computational tools used to explore and and summarize a given posterior of $p(y|\phi)$. 



## Introduction to MCMC diagnostics

The goal of Monte Carlo (MC) or Markov chain Monte Carlo (MCMC) approximation is to estimate expectations with respect to a target probability distribution $p(\phi)$.
Suppose you want to compute the expected value of some function $g(\phi)$ under $p(\phi)$:
$$
\int g(\phi)p(\phi) d\phi
$$
However, this integral is often analytically intractable because $p(\phi)$ may have a complicated form or the parameter space may be high-dimensional.
Instead of direct calculation, you obtain a sequence of samples $\{\phi^{(1)}, \ldots, \phi^{(S)}\}$ and approximate the expectation with the empirical average:
$$
\frac{1}{S} \sum_{s=1}^{S} g(\phi^{(s)}) \approx \int g(\phi) p(\phi) d\phi
$$
This means: for any function $g$ of interest, you can approximate its expected value under $p(\phi)$ by averaging $g$ over the samples.

What is Required for an Accurate Approximation? \

For this method to be effective for many different functions $g$, the empirical distribution of the samples $\{\phi^{(1)}, \ldots, \phi^{(S)}\}$ must be a good approximation to the target distribution $p(\phi)$. That is, the histogram (or kernel density estimate, or empirical CDF, etc.) of the simulated values should closely resemble the true shape of $p(\phi)$.

Generating a Sequence: Monte Carlo vs. Markov Chain Monte Carlo
Monte Carlo (MC) simulation and Markov chain Monte Carlo (MCMC) simulation are two different ways to generate a sequence of samples.

Monte Carlo Simulation

In "ordinary" MC, each sample $\phi^{(s)}$ is drawn independently from the target distribution $p(\phi)$. This means: \

- Each sample is uncorrelated with the others.\
- For any subset $A$ of the parameter space, the probability that $\phi^{(s)}$ falls in $A$ is exactly $\int_A p(\phi) d\phi$ for every $s$. \
- The set of samples, collectively, automatically represents the distribution $p(\phi)$ perfectly in a probabilistic sense. \
- This is considered the "gold standard" of sampling. \ 

Markov Chain Monte Carlo (MCMC) Simulation \

In MCMC, the samples $\{\phi^{(1)}, \ldots, \phi^{(S)}\}$ are not independent; rather, they are generated by a Markov process, where each sample depends on the previous one. \
- For MCMC, the limiting distribution of the chain is $p(\phi)$, meaning that as $s \rightarrow \infty$, the distribution of $\phi^{(s)}$ approaches $p(\phi)$.
- This is expressed mathematically: \ 
$$
    \lim_{s \to \infty} \operatorname{Pr}(\phi^{(s)} \in A) = \int_A p(\phi) d\phi
$$
- For any finite $s$, the sample distribution may not yet match $p(\phi)$ exactly, especially early in the chain.


Example: Mixture Model with Discrete and Continuous Variables
Let's consider the example provided, which helps illustrate the differences between MC and MCMC. 

Target Distribution: \
Two variables: $\phi = (\delta, \theta)$

- $\delta$ is a discrete variable: $\delta \in \{1,2,3\}$
- $\theta$ is a continuous variable: $\theta \in \mathbb{R}$

The joint distribution is specified as: \
- $\Pr(\delta = 1) = 0.45$ \
- $\Pr(\delta = 2) = 0.10$ \
- $\Pr(\delta = 3) = 0.45$ \
- $p(\theta|\delta) = \text{Normal}(\mu_\delta, \sigma_\delta)$ with $\mu_1 = -3, \mu_2 = 0, \mu_3 = 3$ and $\sigma_1^2 = \sigma_2^2 = \sigma_3^2 = 1/3$ 

This is a mixture of three normal distributions with means at -3, 0, and +3.
The marginal distribution for $\theta$ is: \ 
$$
p(\theta) = \sum_{\delta=1}^3 p(\theta|\delta)p(\delta)
$$
which is a mixture with three "bumps" at the group means.

Monte Carlo Sampling (Independent Samples)
To generate independent Monte Carlo samples from the joint distribution $p(\delta, \theta)$: \

1. Sample $\delta$ from its marginal distribution. \
2. Given $\delta$, sample $\theta$ from $p(\theta|\delta)$. \
3. The pair $(\delta, \theta)$ is a sample from $p(\delta, \theta)$.

If you repeat this process 1,000 times, you get 1,000 independent samples. Plotting a histogram of the $\theta$ values gives a good approximation to the true marginal $p(\theta)$, as shown in Figure 6.4.

Gibbs Sampling (Dependent Samples, MCMC)\

In contrast, to sample from the same distribution using a Gibbs sampler:\

- Alternately sample $\theta$ and $\delta$ from their full conditional distributions: \
    - Sample $\theta$ from $p(\theta | \delta)$ (already specified as normal).
    - Sample $\delta$ from $p(\delta | \theta)$, which can be computed by Bayes' Rule:

$$
    \operatorname{Pr}(\delta = d | \theta) = \frac{\operatorname{Pr}(\delta = d) \times \operatorname{dnorm}(\theta, \mu_d, \sigma_d)}{\sum_{d=1}^3 \operatorname{Pr}(\delta = d) \times \operatorname{dnorm}(\theta, \mu_d, \sigma_d)}
$$


The sequence of pairs $(\delta^{(s)}, \theta^{(s)})$ forms a Markov chain.

Problems with MCMC: Autocorrelation and "Stickiness" \
When you run the Gibbs sampler, you might notice problems: \
- The histogram of $\theta$ values after 1,000 MCMC samples (Figure 6.5) does not match $p(\theta)$ well.
    - Some regions (e.g., around -3) are underrepresented.
    - Other regions (e.g., around 0 or +3) are overrepresented.

The traceplot (plot of $\theta$ vs iteration) shows that the chain gets "stuck" in certain regions, not moving freely between the three modes. \ 
- This is called autocorrelation: values of θ are highly correlated with their previous values in the sequence.
- If $\theta$ is near 0, it is likely to stay near 0 for many steps because the chain keeps sampling $\delta = 2$ (which has mean 0), and so on.
- The Markov chain does not mix well; it does not move rapidly between different modes.

Is MCMC Guaranteed to Work? \ 
Yes, in theory, the Gibbs sampler is guaranteed to eventually provide samples from the true distribution p(θ), but "eventually" can mean a very long time in practice, especially if the chain moves slowly (poor mixing, high autocorrelation). \  
- Figure 6.6 shows that after 10,000 iterations, the empirical distribution is much closer to the true marginal, but may still not be perfect.
- The traceplot with 10,000 samples shows better movement between regions, but “stickiness” can still be present.


Interpreting the MCMC Chain as a Particle Trajectory \
- You can think of the sequence $\{\phi^{(1)}, ..., \phi^{(S)}\}$ as a particle moving around the parameter space. \
- In terms of MCMC integration, the amount of time the particle spends in any set A is proportional to the target probability $\int_A p(\phi) d\phi$.

Suppose the parameter space has three regions of interest, $A_1, A_2, A_3$: \
- If $\Pr(A_2) < \Pr(A_1) \approx \Pr(A_3)$, we want the chain to spend less time in A2​ and roughly equal time in $A_1$​ and $A_3$​.
- If the chain starts in $A_2$, it might take a long time to "escape" to the higher probability regions. This is why burn-in and sufficient iterations are important.

Stationarity and Convergence \
- Stationarity (or convergence): The chain has “forgotten” its starting value and samples from the stationary distribution. In essence, the chaing does not change as you move along the chain and matches the target distribution $p(\phi)$. \
- If the chain starts in a high probability region, stationarity is achieved quickly. \
- If not, it may take a long time, and you may not be able to tell if your chain has converged unless you use diagnostics. \ 
- Assessing convergence is difficult because you do not know $p(\phi)$ exactly. You can check for stationarity by comparing samples from different parts of the chain. \
- For simple models (like the normal model with semiconjugate priors), stationarity is quickly achieved. For complex, highly parameterized models, autocorrelation can be high, and mixing can be poor, so stationarity takes longer and is more difficult to diagnose. \
- Thus, it is often necessary to run the MCMC sampler for many iterations to ensure the samples you collect are representative of $p(\phi)$

Mixing and Speed of Movement in Parameter Space \
- Mixing is a term used to describe how quickly the MCMC chain explores the parameter space. It is closely related to autocorrelation. \
- Perfect mixing occurs when each new sample is completely independent of the previous sample (as in independent Monte Carlo sampling); there is zero autocorrelation. \
- In MCMC, samples are correlated, and if the chain moves slowly between regions, autocorrelation is high and mixing is poor. \
- Poor mixing means the chain may take a long time to move between areas of high probability, reducing the efficiency of the MCMC estimation. \

Variance of the Sample Mean: Monte Carlo vs. MCMC \ 
Monte Carlo (Independent Sampling) \ 
Suppose you want to approximate the expectation: \
$$
\mathrm{E}[\phi] = \int \phi p(\phi) d\phi = \phi_0
$$
using the empirical mean: \ 
$$
\bar{\phi} = \frac{1}{S} \sum_{s=1}^S \phi^{(s)}
$$
where the $\phi^{(s)}$ are independent samples from $p(\phi)$.
The variance of $\bar{\phi}$​, denoted$\mathrm{Var}_{\mathrm{MC}}[\bar{\phi}]$, measures how much $\bar{\phi}$ fluctuates around the true value $\phi_0$ if you repeated the MC approximation many times:
$$
\mathrm{Var}_{\mathrm{MC}}[\bar{\phi}] = \mathrm{E}[(\bar{\phi} - \phi_0)^2] = \frac{\mathrm{Var}[\phi]}{S}
$$
where \ 
$$
\mathrm{Var}[\phi] = \int \phi^2 p(\phi) d\phi - \phi_0^2
$$

The square root of $\mathrm{Var}_{\mathrm{MC}}[\bar{\phi}]$ is the Monte Carlo standard error.
This tells you how close $\bar{\phi}$​ is expected to be to $\phi_0$​.
If you repeat the MC procedure many times, about 95% of the time the true value $\phi_0$​ will be within the interval $\bar{\phi} \pm 2\sqrt{\mathrm{Var}_{\mathrm{MC}}[\bar{\phi}]}$​.
You can make this interval as narrow as you want by increasing S (the number of samples), because variance decreases as $1/S$.

Markov Chain Monte Carlo (MCMC, Dependent Sampling) \ 
In MCMC, the samples $\phi^{(s)}$ are not independent; they are correlated, especially for nearby $s$. \
- This correlation (autocorrelation) increases the variance of the empirical mean compared to independent MC. \
- Assuming the chain has reached stationarity, the variance of the MCMC estimate is:
$$
\mathrm{Var}_{\mathrm{MCMC}}[\bar{\phi}] = \mathrm{E}[(\bar{\phi} - \phi_0)^2]
$$
Let's expand the algebra: \ 
$$
\bar{\phi} = \frac{1}{S} \sum_{s=1}^{S} \phi^{(s)}
$$
$$
\mathrm{Var}_{\mathrm{MCMC}}[\bar{\phi}] = \mathrm{E}\left[ \left( \bar{\phi} - \phi_0 \right)^2 \right]
= \mathrm{E}\left[ \left( \frac{1}{S} \sum_{s=1}^{S} (\phi^{(s)} - \phi_0) \right)^2 \right]
$$
Expanding the square: \ 
$$
= \frac{1}{S^2} \mathrm{E} \left[ \sum_{s=1}^S (\phi^{(s)} - \phi_0)^2 + \sum_{s \neq t} (\phi^{(s)} - \phi_0)(\phi^{(t)} - \phi_0) \right]
$$
$$
= \frac{1}{S^2} \sum_{s=1}^S \mathrm{E}\left[ (\phi^{(s)} - \phi_0)^2 \right] + \frac{1}{S^2} \sum_{s \neq t} \mathrm{E}\left[ (\phi^{(s)} - \phi_0)(\phi^{(t)} - \phi_0) \right]
$$
The first term is the same as the MC variance: \ 
$$
\mathrm{Var}_{\mathrm{MC}}[\bar{\phi}] = \frac{1}{S} \mathrm{Var}[\phi]
$$
The second term is new: it involves the correlation between different samples in the chain.
$$
\mathrm{Var}_{\mathrm{MCMC}}[\bar{\phi}] = \mathrm{Var}_{\mathrm{MC}}[\bar{\phi}] + \frac{1}{S^2} \sum_{s \neq t} \mathrm{E}[ (\phi^{(s)} - \phi_0)(\phi^{(t)} - \phi_0) ]
$$

- This second sum is zero if the samples are independent (as in MC), but is positive if there is autocorrelation. \ 
- The greater the autocorrelation (the more similar nearby samples are), the larger this term will be, and the less efficient the sampler becomes.


Effective Sample Size and Practical Implications \ 
- In practice, we often calculate the effective sample size: the number of independent samples that would give the same variance as our correlated MCMC samples. \ 
- For instance, in the normal model example, the autocorrelation for $\{\theta^{(1)}, ..., \theta^{(1000)}\}$ is essentially zero, so the effective sample size is 1,000, matching the number of actual samples.
- For $\sigma^2$, the lag-1 autocorrelation is 0.147, corresponding to an effective sample size of 742. This means that 1,000 MCMC samples with this autocorrelation are about as informative as 742 independent samples.


Summary of the Variance Formulas \ 
MC (Independent): \ 
$$
  \mathrm{Var}_{\mathrm{MC}}[\bar{\phi}] = \frac{\mathrm{Var}[\phi]}{S}
$$
MCMC (Correlated): \
$$
  \mathrm{Var}_{\mathrm{MCMC}}[\bar{\phi}] = \mathrm{Var}_{\mathrm{MC}}[\bar{\phi}] + \frac{1}{S^2} \sum_{s \neq t} \mathrm{E}[ (\phi^{(s)} - \phi_0)(\phi^{(t)} - \phi_0) ]
$$
- The second term only appears if the samples are correlated (as in MCMC), and increases the variance of your estimate.


Visualizing the Chains \
- Traceplots (Fig 6.7) show the sequence of sampled values for parameters like $\theta$ and $\sigma^2$ over iterations. \
- If the traceplot looks like a "hairy caterpillar," with the chain moving freely, mixing is good and autocorrelation is low. \ 
- If the traceplot shows long stretches with little movement, mixing is poor and autocorrelation is high. \

**References** \ 
- German and German (1984) Gibbs sampling coined \
- Besag (1974) and Ripley (1979) spatial statistics algorithm \
- Gelfand and Smith (1990) general utility of the Gibbs sampler for Bayesian data analysis 
- Robert and Casella (2008) historical review of the Gibbs sampler
- Gleman and Rubin (1992), Geweke (1992), Raftery and Lewis (1992), Geyer (1992) MCMC approximation and convergence diagnostics
