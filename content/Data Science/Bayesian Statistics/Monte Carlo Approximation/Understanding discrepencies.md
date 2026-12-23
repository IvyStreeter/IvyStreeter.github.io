---
title: "Understanding discrepencies"
tags:
  - data-science
  - bayesian-statistics
  - monte-carlo-approximation
maturity: budding
source: index.rmd L5662-5684
---

**Checking your work in Monte Carlo approximation**\
If there are descrepencies from the empirical distribution vs the predictive distribution, these are due to:\
1. sampling variability as the observed data might just have a statistical fluke\
2. model misfit as the model may not be flexible enough to capture the true pattern of the data

To check if this is unusual, you can quantify the conflict using simulation.
1. For each sim
    - Draw a parameter value $\theta^{(s)}$ from the posterior.
    - Generate a new dataset $\tilde{\boldsymbol{Y}}^{(s)}$ of size 111, using the model ($\text{Poisson}(\theta^{(s)})$) for each woman).
    - Compute a summary statistic for each simulated dataset (here, the ratio $t^{(s)}$ of # with 2 children to # with 1 child).

2. Repeat for many simulations to get a distribution of $t^{(s)}$ under the model.
    - Compare your observed statistic tobs​ (here, 2) to the simulated values.
      - If very few simulated datasets have t(s) as extreme as tobs​, this suggests the model is not consistent with the data.

**References:**\
- Rubinstein and Kroese (2008): Monte Carlo methods for a wide variety of statistical problems \
- Robert and Casella (2004) include more coverage of Bayesian applications (and cover Markov chain Monte Carlo methods as well). \
- Guttman (1967) and Rubin (1984) posterior predictive distribution to assess model fit \
- Gelman et al (1996) and more recently in Johnson (2007) evaluate goodness-of-fit using functions that depend on parameters as well as predicted data \
- Bayarri and Berger (2000) posterior predictive p-values \
