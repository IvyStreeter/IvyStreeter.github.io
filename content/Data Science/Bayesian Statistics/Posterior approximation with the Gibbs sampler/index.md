---
title: "Posterior approximation with the Gibbs sampler."
tags:
  - data-science
  - bayesian-statistics
  - posterior-approximation-with-the-gibbs-sampler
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


## Contents

- [[Data Science/Bayesian Statistics/Posterior approximation with the Gibbs sampler/A semiconjugate prior distribution|A semiconjugate prior distribution]]
- [[Data Science/Bayesian Statistics/Posterior approximation with the Gibbs sampler/Discrete approximations|Discrete approximations]]
- [[Data Science/Bayesian Statistics/Posterior approximation with the Gibbs sampler/Sampling from the conditional distributions|Sampling from the conditional distributions]]
- [[Data Science/Bayesian Statistics/Posterior approximation with the Gibbs sampler/Gibbs sampling|Gibbs sampling]]
- [[Data Science/Bayesian Statistics/Posterior approximation with the Gibbs sampler/General properties of the Gibbs sampler|General properties of the Gibbs sampler]]
- [[Data Science/Bayesian Statistics/Posterior approximation with the Gibbs sampler/Introduction to MCMC diagnostics|Introduction to MCMC diagnostics]]
