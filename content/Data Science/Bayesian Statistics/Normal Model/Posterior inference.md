---
title: "Posterior inference"
tags:
  - data-science
  - bayesian-statistics
  - normal-model
maturity: budding
source: index.rmd L5822-5877
---


We determined: \

Data:
$$
  Y_1, ..., Y_n \mid \theta, \sigma^2 \sim \text{i.i.d. normal}(\theta, \sigma^2)
$$
Prior for variance (precision): \

$$
  1/\sigma^2 \sim \operatorname{gamma}(\nu_0/2, \nu_0 \sigma_0^2/2) 
$$
Prior for mean (conditional on variance): \ 

$$
  \theta \mid \sigma^2 \sim \text{normal}(\mu_0, \sigma^2/\kappa_0)
$$


As the prior can be facrotized: \ 
$$
p(\theta, \sigma^2) = p(\theta \mid \sigma^2)p(\sigma^2)
$$
The posterior can be factored as:\
$$
p(\theta, \sigma^2 \mid y_1, ..., y_n) = p(\theta \mid \sigma^2, y_1, ..., y_n) \; p(\sigma^2 \mid y_1, ..., y_n)
$$

**The posterior for the mean $\theta$ is a conditional. The posterior of $\theta$ is normal:**\
$$
\theta \mid \sigma^2, y_1, ..., y_n \sim \text{normal}\left(\mu_n, \frac{\sigma^2}{\kappa_n}\right)
$$
$\kappa_n = \kappa_0 + n$\
$\mu_n = \frac{\kappa_0 \mu_0 + n \bar{y}}{\kappa_0 + n}$\
$\bar{y}$ = sample mean of the data\
$\mu_n$ is a weighted average of the prior mean and the sample mean, weighted by their respective "sample sizes".

this is all prior observed data weighted by the sample size

**The posterior for variance $\sigma^2$**\
The marginal posterior for $\sigma^2$ is inverse-gamma (or, equivalently, the precision $1/\sigma^2$ is gamma):
$$
1/\sigma^2 \mid y_1, ..., y_n \sim \operatorname{gamma}(\nu_n/2, \nu_n \sigma_n^2/2)
$$
$\nu_n = \nu_0 + n$  (prior sample size + data sample size)\
$\sigma_n^2 = \frac{1}{\nu_n}\left[\nu_0 \sigma_0^2 + (n-1)s^2 + \frac{\kappa_0 n}{\kappa_0 + n}(\bar{y} - \mu_0)^2\right]$\
$s^2$ is the sample variance \
$\nu_0 \sigma_0^2$ is the prior sum of squares \
$(n-1)s^2$ is the data sum of squares \

The last term $\frac{\kappa_0 n}{\kappa_0 + n}(\bar{y} - \mu_0)^2$ measures the difference between the prior mean and the sample mean; if they are very different, the posterior variance increases.

This incorporates prior and observed data, giving penalty if the sample mean and prior are far apart

If $\mu_0$ is truly the mean of $\kappa_0$ prior observations, everything works in an “add up the data” fashion. If not, the last term in $\sigma_n^2$ corrects for disagreement between prior and observed data.
