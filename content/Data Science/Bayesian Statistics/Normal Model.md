---
title: "Normal Model"
tags:
  - data-science
  - bayesian-statistics
source: index.rmd L5685-6154
---


## Conjugate analysis
Useful and most utilixed for data analysis because of the central limit theorem and due to simple model with separate parameters for mean and variance.
$$
p(y \mid \theta, \sigma^2) = \frac{1}{\sqrt{2\pi\sigma^2}} \exp\left(-\frac{1}{2}\left(\frac{y-\theta}{\sigma}\right)^2\right), \quad -\infty < y < \infty
$$
- the distribution is symmetric about θ, and the mode, median and mean are all equal to $\theta$
- Mean, median, and more are all equal to $\theta$.
- about 95% of the population lies within two standard deviations ($\pm 2\sigma$) of the mean (more precisely, 1.96 standard deviations ($\pm 1.96\sigma$))
- if $X \sim \operatorname{Normal}(\mu, \tau^2)$, $Y \sim \operatorname{Normal}(\theta, \sigma^2)$ and $X$ and $Y$ are independent, then for constants $a, b$:\
$$
  aX + bY \sim \operatorname{Normal}(a\mu + b\theta, a^2\tau^2 + b^2\sigma^2)
$$
- the dnorm, rnorm, pnorm, and qnorm commands in R take the standard deviation $\sigma$ as their argument, not the variance $\sigma^2$. Be very careful about this when using R - confusing as these can drastically change your results.

**Inference for the mean, condinitional on the variance:**\
Suppose you observe $Y_1, Y_2, \ldots, Y_n$ and assume iid.
$$
Y_i \sim \operatorname{Normal}(\theta, \sigma^2)
$$

The joing probability (likelihood) of seeing you data given $\theta, \sigma^2$ is:

$$
p(y_1, \ldots, y_n | \theta, \sigma^2) = \prod_{i=1}^n \frac{1}{\sqrt{2\pi\sigma^2}} \exp\left( -\frac{1}{2} \left( \frac{y_i - \theta}{\sigma} \right)^2 \right )
$$

$$
= (2\pi\sigma^2)^{-n/2} \exp\left( -\frac{1}{2} \sum_{i=1}^n \left( \frac{y_i - \theta}{\sigma} \right)^2 \right )
$$

which we can expand on the quadratic term in the exponent to get : \
$$
\sum_{i=1}^n \left( \frac{y_i - \theta}{\sigma} \right)^2 = \frac{1}{\sigma^2} \sum y_i^2 - 2\frac{\theta}{\sigma^2} \sum y_i + n\frac{\theta^2}{\sigma^2}
$$
therefore, the likelihood depends on $\sum y_i$ the sample mean and $\sum y_i^2$. These are the sufficent statistics.

**Updating based on prior belief**

If you started with a normal prior, the posterior is also normal.
$$
\theta \sim \operatorname{Normal}(\mu_0, \tau_0^2)
$$
$$
p(\theta | y_1, \ldots, y_n, \sigma^2) \sim \operatorname{Normal}(\mu_n, \tau_n^2)
$$
$$
\tau_n^2 = \frac{1}{ \frac{1}{\tau_0^2} + \frac{n}{\sigma^2} }
$$
$$
\mu_n = \frac{ \frac{1}{\tau_0^2} \mu_0 + \frac{n}{\sigma^2} \bar{y} }{ \frac{1}{\tau_0^2} + \frac{n}{\sigma^2} }
$$

$\mu_0, \tau_0^2$ are the prior mean and variance
$\bar{y}$ is sample mean


## Precision and combining information

posterior variance for the mean, $\tau_n^2$, is determined by combining the inverse variances (precisions) from the prior and the data:
$$
  \frac{1}{\tau_n^2} = \frac{1}{\tau_0^2} + \frac{n}{\sigma^2}
$$

$\tau_0^2$ prior variance (how uncertain you are about the prior mean)
$\sigma^2$ data variance (spread of the data)
$n$ sample size

Precision is the inverse of variance:
Prior precision: $1/\tau_0^2$
Data precision: $n/\sigma^2$ (since you have n data points, each with variance $\sigma^2$)
Posterior precision: $1/\tau_n^2$

Posterior mean is a weighted average number of "prior" and "data" observations\
$$
  \mu_n = \frac{1/\tau_0^2}{1/\tau_0^2 + n/\sigma^2} \mu_0 + \frac{n/\sigma^2}{1/\tau_0^2 + n/\sigma^2} \bar{y}
$$
Prior mean weight: $1/\tau_0^2$
Sample mean weight: $n/\sigma^2$

If you think of your prior as coming from κ0 "pseudo-observations" with variance $\sigma^2$, set $\tau_0^2 = \sigma^2 / \kappa_0$, and the formula simplifies to:
$$
  \mu_n = \frac{\kappa_0}{\kappa_0 + n} \mu_0 + \frac{n}{\kappa_0 + n} \bar{y}
$$
The final posterior belief about the mean is a compromise between prior belief and evidence from the data, weighted by reliability (precision). With more data, the posterior reliers on the sample mean more than the prior.


## Prediction for a new observation

Use the posterior distribution for $theta$ after seeing data

Posterior mean of $\theta$: $\mu_n$
Posterior variance of $\theta$: $\tau_n^2$
this also represents our uncertainty about the center of the population

Now, the new observation $\tilde{Y}$ is the sum of:

$\theta \sim \operatorname{Normal}(\mu_n, \tau_n^2)$
$\tilde{\epsilon} \sim \operatorname{Normal}(0, \sigma^2)$ (independent noise)

Sum of independent normals is normal:
$$
\tilde{Y} \mid y_1, ..., y_n, \sigma^2 \sim \operatorname{Normal}(\mu_n, \tau_n^2 + \sigma^2)
$$
mean $\mathrm{E}[\tilde{Y} \mid y_1, ..., y_n, \sigma^2] = \mu_n$
variance $\operatorname{Var}[\tilde{Y} \mid y_1, ..., y_n, \sigma^2] = \tau_n^2 + \sigma^2$

$\sigma^2$ is t irreducible noise that can't be predicted. The total uncertainty of $\tilde{Y}$ is at least $\sigma^2$, but bigger if uncertain about $\theta$.

uncertainty is a combination about how well you know the mean and how much natural variability is in the data.


## Joint inference for the mean and variance

This uses a joint prior on $(\theta, \sigma^2)$. The conjugate priors make it easy to compute the posterior. The parameters of these priors can be interpretated as if they come from previous (pseudo-)data. \

Recall from axioms of probability that a joint distribution for two quantities can be expressed as the product of a conditional probability and a marginal probability:
$$
p(\theta, \sigma^2) = p(\theta | \sigma^2) \, p(\sigma^2)
$$

For a normal distribution, a convinient choice of a prior is $\tau_0^2 = \sigma^2/\kappa_0$, so the prior can be thought of as coming from $\kappa_0$ pseudo-observations with mean $\mu_0$ and variance $\sigma^2$

Prior for the variance: the variance must be positive, so we use the inverse-gamma prior ( a gamma prior for the precision$1/\sigma^2$):
$$
  1/\sigma^2 \sim \operatorname{gamma}\left(\frac{\nu_0}{2}, \frac{\nu_0}{2}\sigma_0^2\right)
$$
$\sigma_0^2$ is the prior guess for the variance,
$\nu_0$ is the "prior sample size" reflecting your confidence in $\sigma_0^2$.

$\mu_0$​: Prior mean for θ \
$\kappa_0$: Number of pseudo-observations supporting μ0​ \
$\sigma_0^2$​: Prior guess for variance \
$\nu_0$​: "Prior sample size" for the variance \

Properties of the inverse-gamma prior\
mean: $E[\sigma^2] = \sigma_0^2 \frac{\nu_0/2}{\nu_0/2-1}$\
mode: $\sigma_0^2 \frac{\nu_0/2}{\nu_0/2+1} < \sigma_0^2 < E[\sigma^2]$\
Variance decreases as $\nu_0$ increases (more prior data, more certainty).


## Posterior inference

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


## Monte Carlo sampling
It is common to want to analyse population mean, standard deviation, quantiles, probabilities, and credible intervals, however, the posterior for parameted $\theta$ depends on the unknown variance of $\sigma^2$ and the joint posterior is not a simple normal distribution.

for the posterior structure, the conditional posterior mean given variance is normal is
$$
  \theta | \sigma^2, y \sim \operatorname{Normal}(\mu_n, \sigma^2 / \kappa_n)
$$
the marginal posterior for the variance is the inverse-gamma:
$$
  \sigma^2 | y \sim \text{Inverse-Gamma}(\nu_n/2, \nu_n \sigma_n^2 / 2)
$$
but you want to discuss about $\theta$ **marginally**, not just conditionally. We can perform Monte Carlo Sampling to generate samples from the join posterior:
$p(\theta, \sigma^2 | y_1, ..., y_n)$

1. Sample $\sigma^{2(s)}$ from its marginal posterior:\
$$
   \sigma^{2(s)} \sim \text{Inverse-Gamma}(\nu_n / 2, \nu_n \sigma_n^2 / 2)
$$

2. Sample $\theta^{(s)}$ from its conditional posterior given $\sigma^{2(s)}$\
$$
   \theta^{(s)} \sim \operatorname{Normal}(\mu_n, \sigma^{2(s)} / \kappa_n)
$$
This is repeated $S$ times to get $S$ pairs $(\theta^{(s)}, \sigma^{2(s)})$.

This works because each $\theta^{(s)}$ is a conditional on a different sampled value of $\sigma^{2(s)}$ ie conditional posterior $p(\theta | \sigma^{2(s)}, y)$.

The set of $\{\theta^{(1)}, ..., \theta^{(S)}\}$ are samples from the marginal posterior of $\theta$ and represent the fun uncertainty about $\theta$ after accounting for both mean and variance. These can be used to compute anything about the posterior of $\theta$ like:\

- Posterior mean: average of samples
- Posterior sd: standard deviation of samples
- Credible intervals: quantiles of samples
- Probabilities: proportion of samples with desired property


the marginal posterior of $\theta$ is a t-distribution:\

$$
t(\theta) = \frac{\theta - \mu_n}{\sigma_n / \sqrt{\kappa_n}}
$$

with $\nu_0 + n$ degrees of freedom (if the prior is small
then close to classical $t_{n-1}$ distribution).

This is useful because it allows you to work through complex posteriors that may not be writable. It also lets you estimate expectations, std, quantiles, and probabilities even if the formula is not simple.


## Improper Priors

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


## Bias, Variance, and Mean Squared Error (MSE);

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


## Prior specification based on expectations

The normal model is written in exponential family form. The sufficient statistics for a single observation $y$ are $t(y) = (y, y^2)$.
The natural parameters are $\phi = (\theta/\sigma^2, -1/(2\sigma^2))$.

For exponential families, the conjugate prior can be written as: \
$$
  p(\phi|n_0, t_0) \propto c(\phi)^{n_0} \exp(n_0 t_0^T \phi)
$$

where $t_0 = (t_{01}, t_{02}) = (\mathrm{E}[Y], \mathrm{E}[Y^2])$, the prior expectations of $Y$ and $Y^2$.
$n_0$​ is a “prior sample size” (how strongly you believe the prior).


Reparameterize in prior terms of $\theta$ and $\sigma^2$ from the natural parameters $\phi$ to the familiar mean/variance parameters.
The prior for $(\theta, \sigma^2)$ becomes: \

$$
  \begin{aligned}
  p(\theta, \sigma^2 | n_0, t_0) \propto\ & (\sigma^2)^{-1/2} \exp\left\{ \frac{-n_0(\theta-t_{01})^2}{2\sigma^2} \right\} \\
  & \times (\sigma^2)^{-(n_0+5)/2} \exp\left\{ \frac{-n_0(t_{02}-t_{01}^2)}{2\sigma^2} \right\}
  \end{aligned}
$$

- The first term is a normal density for $\theta$ given $\sigma^2$.\
- The second term is an inverse-gamma density for $\sigma^2$. \

To setting the prior parameters: \

- $\mathrm{E}[Y] = \mu_0$(prior mean for the population)\
- $\mathrm{E}[\mathrm{Var}(Y|\theta, \sigma^2)] = \sigma_0^2$ (prior variance for the population) \
- Set $t_{01} = \mu_0$ \

For $t_{02}$: \
$$
\begin{aligned}
t_{02} &= \mathrm{E}[Y^2] = \mathrm{E}[\sigma^2 + \theta^2] \\
&= \sigma_0^2 + \sigma_0^2/n_0 + \mu_0^2 \\
&= \sigma_0^2(n_0+1)/n_0 + \mu_0^2
\end{aligned}
$$

So, $n_0(t_{02} - t_{01}^2) = (n_0+1)\sigma_0^2$ \

The resulting priors are then \
$$
\begin{aligned}
\theta \mid \sigma^2 &\sim \mathrm{Normal}(\mu_0, \sigma^2/n_0) \\
\sigma^2 &\sim \mathrm{Inv\text{-}Gamma}((n_0+3)/2,\, (n_0+1)\sigma_0^2/2)
\end{aligned}
$$

If you want a weak prior (low information), set $n_0 = 1$:\

- $\theta|\sigma^2 \sim \mathrm{Normal}(\mu_0, \sigma^2)$ \
- $1/\sigma^2 \sim \mathrm{Gamma}(2, \sigma_0^2)$ or equivalently $\sigma^2 \sim \mathrm{Inv\text{-}Gamma}(2, \sigma_0^2)$ \

We then update the posterior: \
Given data $y_1, \dots, y_n$ the posterior distributions are: \ 
For $\theta$ given $\sigma^2$ and data: \

$$
  \theta|\sigma^2, y_1,\dots,y_n \sim \mathrm{Normal}\left(\frac{\mu_0/\sigma^2 + n\bar{y}}{1/\sigma^2 + n},\, \frac{\sigma^2}{n+1}\right)
$$

For $\sigma^2$ given data: \

$$
  \sigma^2|y_1,\dots,y_n \sim \mathrm{Inv\text{-}Gamma}\left(2 + n/2,\, \sigma_0^2 + (n-1)s^2 + \frac{n}{n+1}(\bar{y}-\mu_0)^2\right)
$$

where s2 is the sample variance.


## The normal model on non-normal data

We often use the normal model for inference even when the data is not normally distributed for convienence because the although the data point is not normal, the sample mean is approximately normal due to the central limit theorem. 


**References**\
- Lukacs (1942) shows that a characterizing feature of the normal distribution is that the sample mean and the sample variance are independent (see also Rao (1958)). \
-  White (1982) confidence intervals for the population mean based on the normal model will generally be asymptotically correct \
