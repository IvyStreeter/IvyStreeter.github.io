---
title: "Bias, Variance, and Mean Squared Error (MSE);"
tags:
  - data-science
  - bayesian-statistics
  - normal-model
maturity: budding
source: index.rmd L5972-6072
---


A *point estimator* is a single number calculated from the data to estimate an unknown parameter $\theta$

In the normal model with a conjugate prior: \

$$
\hat{\theta}_{b}\left(y_{1}, \ldots, y_{n}\right)
= \mathrm{E}\left[\theta \mid y_{1}, \ldots, y_{n}\right]
= \frac{n}{\kappa_{0} + n} \, \bar{y}
+ \frac{\kappa_{0}}{\kappa_{0} + n} \, \mu_{0}
= w \, \bar{y} + (1 - w)\mu_{0}
$$

- $w = \frac{n}{\kappa_0 + n}$ \
- $\mu_0$: prior mean \
- $\kappa_0$: prior "sample size"
- $\bar{y}$: sample mean

**Sampling Properties and Bias**\
*Bias* measures how close the expected value of the estimator is to the true parameter value. The *sampling properties* are the behavior of estimators under repeated experiments/surveys/sampling.

The unbiased sample mean is $\hat{\theta}_e = \bar{y}$:\

$$
  \mathbb{E}[\hat{\theta}_e \mid \theta = \theta_0] = \theta_0
$$

The Bayesian estimator $\hat{\theta}_b$:

$$
  \mathbb{E}[\hat{\theta}_b \mid \theta = \theta_0] = w\theta_0 + (1-w)\mu_0
$$
If $\mu_0 \neq \theta_0$ this estimator is biased. 

The bias tells us that an estimator is close to the center of mass of the sampling distribution of an estimator is to the true value, but it does not tell you how far away it is from the true value.

Sample mean variance: \ 
$$
  \operatorname{Var}[\hat{\theta}_e \mid \theta_0, \sigma^2] = \frac{\sigma^2}{n}
$$
Bayesian estimator variance:\

$$
  \operatorname{Var}[\hat{\theta}_b \mid \theta_0, \sigma^2] = w^2 \frac{\sigma^2}{n} < \frac{\sigma^2}{n}
$$
The Bayesian estimator is less variable than the sample mean.

To measure bias, we use mean squared error (MSE). MSE combines both bias and variance:\

$$
\begin{aligned}
\operatorname{MSE}\left[\hat{\theta} \mid \theta_{0}\right] 
&= \mathrm{E}\left[\left(\hat{\theta} - \theta_{0}\right)^2 \mid \theta_{0}\right] \\
&= \mathrm{E}\left[\left(\hat{\theta} - m + m - \theta_{0}\right)^2 \mid \theta_{0}\right] \\
&= \mathrm{E}\left[(\hat{\theta} - m)^2 \mid \theta_{0}\right] 
+ 2\mathrm{E}\left[(\hat{\theta} - m)(m - \theta_{0}) \mid \theta_{0}\right] 
+ \mathrm{E}\left[(m - \theta_{0})^2 \mid \theta_{0}\right].
\end{aligned}
$$

This is equivalent to: \

$$
\operatorname{MSE}[\hat{\theta}\mid \theta_0] = \operatorname{Var}[\hat{\theta}\mid \theta_0] + \text{Bias}^2[\hat{\theta}\mid \theta_0]
$$

Variance comparisons: \

$$
\begin{aligned}
\operatorname{Var}\left[\hat{\theta}_{e} \mid \theta=\theta_{0}, \sigma^{2}\right] &= \frac{\sigma^{2}}{n}, \quad \text{whereas} \\
\operatorname{Var}\left[\hat{\theta}_{b} \mid \theta=\theta_{0}, \sigma^{2}\right] &= w^{2} \times \frac{\sigma^{2}}{n} < \frac{\sigma^{2}}{n},
\end{aligned}
$$


Sample mean: \ 
$$
  \operatorname{MSE}[\hat{\theta}_e \mid \theta_0] = \frac{\sigma^2}{n}
$$

Bayesian estimator: \ 

$$
  \operatorname{MSE}[\hat{\theta}_b \mid \theta_0] = w^2 \frac{\sigma^2}{n} + (1-w)^2 (\mu_0 - \theta_0)^2
$$

- First term: less than sample mean’s variance (because w<1) \
- Second term: squared bias (penalty if prior is wrong) \

**When is the Bayesian Estimator Better?**
The Bayesian estimator has a lower MSE than the sample mean if your prior mean $\mu_0$ is “close enough” to the true mean $\theta_0$, the Bayesian estimator is better on average (lower squared error):  \ 
$$
(\mu_0 - \theta_0)^2 < \frac{\sigma^2}{n} \frac{1+w}{1-w}
$$

A good prior guess ($\mu_0$ close to $\theta_0$) reduces the risk (MSE) by shrinking the estimates toward the prior. This can outperform the frequentist approach if the prior information is good. In the bias and variance tradeoff, adding a little bias can reduce variance to make the overall MSE smaller. If the prior is very wrong, then the MSE will end up higher. As the sample size n increases, $w \to 1$, therefore, teh estimators are dominated by the data and the estimators are closer to the data.

If there is no reliable prior, use the sample mean. Otherwise, use the Bayesian estimator.
