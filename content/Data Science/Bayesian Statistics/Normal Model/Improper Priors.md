---
title: "Improper Priors"
tags:
  - data-science
  - bayesian-statistics
  - normal-model
maturity: budding
source: index.rmd L5923-5971
---


When you to use Bayesian methods but you don't want a heavy influence of the priors over the answers, in otherwords, you want to be objective. In a normal model the priors for the mean and variance are set using prior sample sizes ($\kappa_0$ and $\nu_0$) which measures how much weight you give to the prior beliefs. These uninformative priors make Bayesian answers almost identical to frequentist answers. The idea is to be able to use Bayesian logic to discover informaiton about the parameters while being objective. 

The reason one may approach the question through Bayesian is because it is more intuitive and asks the question "What do I believe in the paramater given the data?" 

It can handle complex models that frequentist methods have a difficult time computing. 

As you decrease the prior influence, the posterior mean and variance become: \
$$
  \mu_n = \frac{\kappa_0 \mu_0 + n\bar{y}}{\kappa_0 + n}
$$
$$
  \sigma_n^2 = \frac{1}{\nu_0 + n} \left[ \nu_0 \sigma_0^2 + (n-1)s^2 + \frac{\kappa_0 n}{\kappa_0 + n} (\bar{y} - \mu_0)^2 \right]
$$
As $\kappa_0 \to 0$ and $\nu_0 \to 0$ (i.e., as you put less weight to the prior information) \
- $\mu_n \to \bar{y}$ posterior mean becomes the sample mean. \
- $\sigma_n^2 \to \frac{n-1}{n} s^2$ posterior variance becomes the sample variance (but divided by $n$, $n-1$). \

Setting $\kappa_0, \nu_0 \to 0$ is equivalent to using an improper prior, a prior that does not need to integrate to 1 in the way that $p(\theta, \sigma^2) \propto 1/\sigma^2$ does. \

The posterior with the improper prior becomes: \
$$
1/\sigma^2 \mid y \sim \text{gamma}\left(\frac{n}{2}, \frac{n}{2} \frac{1}{n} \sum (y_i - \bar{y})^2 \right)
$$
$$
\theta \mid \sigma^2, y \sim \text{normal}\left(\bar{y}, \frac{\sigma^2}{n}\right)
$$

t-distribution: if you integrate out $\sigma^2$, the posterior distribution of $\theta$ after observing the data is 
$$
  \frac{\theta - \bar{y}}{s/\sqrt{n}} \mid y \sim t_{n-1}
$$
This is the same as the sampling distribution of the sample mean in frequentist statistics
uncertainty about the sample mean, given the true mean:\ 
$$
  \frac{\bar{Y} - \theta}{s/\sqrt{n}} \mid \theta \sim t_{n-1}
$$

uncertainty about the true mean, given the sample mean:\
$$
  \frac{\theta - \bar{y}}{s/\sqrt{n}} \mid y \sim t_{n-1}
$$

These results are not formally Bayesian, as there is no proper probability distribution on $(\theta, \sigma^2)$ that yields this $t_{n-1}$ posterior for $\theta$. But these are reasonable and have desirable properties so they are admissible from a descision-theoretical standpoint.

**References** \
- Stein (1955) and Berger (1980) any reasonable estimator is a Bayesian estimator or a limit of a sequence of Bayesian estimators, and that any Bayesian estimator is reasonable
