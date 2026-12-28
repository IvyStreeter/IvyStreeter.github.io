---
title: "Additional information from Monte Carlo approximation, other than estimating parameters"
tags:
  - data-science
  - bayesian-statistics
  - monte-carlo-approximation
maturity: budding
source: index.rmd L5609-5661
---

**Calculating the log-odds from Monte Carlo approximation:**\
Fifty-four percent of the respondents in the 1998 General Social Survey re-ported their religious preference as Protestant, leaving non-Protestants in the minority. Respondents were also asked if they agreed with a Supreme Court ruling that prohibited state or local governments from requiring the reading of religious texts in public schools. Of the $n$ = 860 individuals in the religious minority (non-Protestant), $y$= 441 (51%) said they agreed with the Supreme Court ruling, whereas 353 of the 1011 Protestants (35%) agreed with the ruling.\
Let θ be the population proportion agreeing with the ruling in the minority population. Using a binomial sampling model and a uniform prior distribution, the posterior distribution of θ is beta(442,420). Using the Monte Carlo algorithm described above, we can obtain samples of the log-odds $Y$ = log[θ/(1-θ)] from both the prior distribution and the posterior distribution of $Y$. In R, the Monte Carlo algorithm involves only a few commands:

```r
a <- 1
b <- 1
theta.prior.mc <- rbeta(10000, a, b)
gamma.prior.mc <- log(theta.prior.mc/(1 - theta.prior.mc))
n0 <- 860 - 441
n1 <- 441
theta.post.mc <- rbeta(10000, a + n1, b + n0)
gamma.post.mc <- log(theta.post.mc/(1 - theta.post.mc))

# Monte Carlo approximations to the prior and posterior
# distributions of the log-odds.

# Estimate densities
dens_prior <- density(gamma.prior.mc)
dens_post <- density(gamma.post.mc)

# Plot prior density
plot(dens_prior, col = "blue", lwd = 2, main = "Density of Log-Odds (Y)",
    xlab = "log-odds (Y)", ylab = "Density", xlim = c(-10, 10),
    ylim = c(0, 6))

# Add posterior density
lines(dens_post, col = "red", lwd = 2)

# Add legend
legend("topright", legend = c("Prior", "Posterior"), col = c("blue",
    "red"), lwd = 2)
```

![[attachments/figure-html/monte-carlo-example-log-odds-1.png]]

If you have two parameters you want to test a numerical value for, say for example $\theta_{1}$ > $\theta_{2}$, or $\theta_{1}$ / $\theta_{2}$ then monte carlo sampling can be completed to perform posterior summaries or comparisons between the two parameters

Approach:\
1. Draw S samples from each posterior:

- For each s=1,...,S:
    - Sample $\theta_{1}^{(s)}$ from gamma(219,112)
    - Sample $\theta_{2}^{(s)}$​ from gamma(68,45)

2. Compare the samples:
    - For each pair ($\theta_{1}^{(s)}$,$\theta_{2}^{(s)}$​):
      - Check if $\theta_{1}^{(s)}$ > $\theta_{2}^{(s)}$​
    - The proportion of times this is true estimates $Pr(\theta_{1}^{(s)}$ > $\theta_{2}^{(s)} | data)$

This can be expressed as:\
$$
   \Pr(\theta_1 > \theta_2 \mid \text{data}) \approx \frac{1}{S} \sum_{s=1}^S 1(\theta_1^{(s)} > \theta_2^{(s)})
$$

where 1 if condition is true, 0 otherwise. This can be calculated as:\

```r
a <- 2
b <- 1
sy1 <- 217
n1 <- 111
sy2 <- 66
n2 <- 44

theta1.mc <- rgamma(10000, a + sy1, b + n1)
theta2.mc <- rgamma(10000, a + sy2, b + n2)

mean(theta1.mc > theta2.mc)
```

```
## [1] 0.9728
```

```r
# If you wanted to see the comparison of the ratios, you
# can see it like this:
gamma_mc <- theta1.mc/theta2.mc
plot(density(gamma_mc), main = "Posterior Density of θ1/θ2",
    xlab = "θ1 / θ2", ylab = "Density")
```

![[attachments/figure-html/monte-carlo-approximation-sampling-1.png]]

This peak suggests that $\theta_{1}$ is more likely than $\theta_{2}$. For spread and uncertainty the width of the density plot shows how uncertain you are about the ratio. A narrow peak means high certainty, a wide spread means more uncertainty.

**Sampling from a predictive distributio**\
What does this mean? “Given what I know (my data and prior beliefs), what is the probability distribution for a future or unobserved outcome?” It is a probability distribution for a random variable $\tilde{Y}$ (a new or future observation). We can't just plug in to predict for future observations because we need to account for the uncertainty or variability that the future data will have.

It is constructed on:\
- known quantities have been conditioned on; such as the observed data or the fixed covariates
- unknown quantities have been integrated out (like parameters θ).

Special Case: Conjugate Priors\
Example:
Y~ = number of children for a randomly chosen woman aged 40 with a college degree.
θ = mean birthrate for this population.

If we knew θ, we'd model Y~ as (Poisson):
$$
\Pr(\tilde{Y} = \tilde{y} | \theta) = \frac{\theta^{\tilde{y}} e^{-\theta}}{\tilde{y}!}
$$
But We Usually Don't Know θ:\
- We have uncertainty about θ, described by a prior or posterior distribution p(θ).
- To predict $tilde{Y}$, we must integrate out θ:\
$$
\Pr(\tilde{Y} = \tilde{y}) = \int p(\tilde{y} | \theta) p(\theta) d\theta
$$

This is the predictive distribution.\
If $\theta \sim \operatorname{gamma}(a, b)$, the predictive distribution for $\tilde{Y}$ is a negative binomial distribution with parameters $a, b$.
