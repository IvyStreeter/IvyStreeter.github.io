---
title: "Prior specification based on expectations"
tags:
  - data-science
  - bayesian-statistics
  - normal-model
maturity: seedling
source: index.rmd L6073-6145
---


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
