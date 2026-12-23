---
title: "Bayesian Statistics:"
aliases:
  - bayesian-statistics
tags:
  - data-science
  - bayesian-statistics
source: index.rmd L5545-6668
---


These notes are based on chapter readings of the textbook A First Course in Bayesian Statistical Methods by Peter D. Hoff. https://link.springer.com/book/10.1007/978-0-387-92407-6 

Bayesian statistics is a branch of statistics that is based on the Bayes' theorem. It describes how we update the probability of a hypothesis as more evidence becomes available. The unknown parameters in our model are treated as random variables and probability is used to describe uncertainty about the parameters.

This is different from a frequentist approach because the parameters are treated as fixed values. Probability is used to describe long-run frequency of observed data.

Probabilities can numerically represent a set of rational beliefs. Bayes' rule provides a rational method for updating belief with new information, i.e. Bayesian Inference.

Bayesian methods are data analysis tools with uses:
- Formal interpretation as a means of induction \
- Parameter estimates with good statistical properties \
- Parsimonious descriptions of observed data \
- Predictors for missing data and forecasts of future data \ 

Bayesian learnin is about understanding and quantifying uncertainty. Statistical induction means understanding the general characteristics of a population based on a subset of that population.

Before data, numerical values of a population or subset are uncertain. After data, we can use information to decrease uncertainty in population.

Why Bayes?

A) Bayes is a practical analysis, it can be hard to determine and formulate our prior beliefs, therefore, $p(\theta)$ is often chosen ad hoc, or for computational convienence. \
- $p(\phi)$ can approximate our beliefs \ 
- $p(\theta|y)$ is optimal $p(\phi)$ is also approximated.\

B) For complicated statistical problems, there may not be an obvious solution. Bayes' rule can approximate in these situations and evalute non-Bayesian criteria




## Contents

- [[Data Science/Bayesian Statistics/Random Variables; Joint Distributions; Law of Large Numbers (LLN); Central Limit Theorem (CLT)|Random Variables; Joint Distributions; Law of Large Numbers (LLN); Central Limit Theorem (CLT)]]
- [[Data Science/Bayesian Statistics/Common Probability Distributions; Introduction to Bayesian Inference; One-parameter Models|Common Probability Distributions; Introduction to Bayesian Inference; One-parameter Models]]
- [[Data Science/Bayesian Statistics/Exponential Family; Frequentist Confidence Interval; Bayesian (Credible) Interval|Exponential Family; Frequentist Confidence Interval; Bayesian (Credible) Interval]]
- [[Data Science/Bayesian Statistics/Monte Carlo Approximation/index|Monte Carlo Approximation]]
- [[Data Science/Bayesian Statistics/Normal Model/index|Normal Model]]
- [[Data Science/Bayesian Statistics/Posterior approximation with the Gibbs sampler/index|Posterior approximation with the Gibbs sampler.]]

%% Unpublished stubs (draft: true) — visible in Obsidian only:

- [[Data Science/Bayesian Statistics/Properties of Conditional Probability|Properties of Conditional Probability]]
- [[Data Science/Bayesian Statistics/Application of Bayes Theorem Examples|Application of Bayes Theorem: Examples]]
- [[Data Science/Bayesian Statistics/Independence|Independence]]
- [[Data Science/Bayesian Statistics/Sufficiency; Rao-Blackwell Theorem;|Sufficiency; Rao-Blackwell Theorem;]]
- [[Data Science/Bayesian Statistics/Multivariate Normal Model|Multivariate Normal Model]]
- [[Data Science/Bayesian Statistics/Group comparisons and hierarchial modeling|Group comparisons and hierarchial modeling]]
- [[Data Science/Bayesian Statistics/Linear Regression|Linear Regression]]
- [[Data Science/Bayesian Statistics/Nonconjugate priors and Metropolis-Hastings algorithm/index|Nonconjugate priors and Metropolis-Hastings algorithm]]
%%
