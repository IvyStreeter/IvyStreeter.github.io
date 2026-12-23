---
title: "Relationship to Logistic Regression"
tags:
  - data-science
  - statistical-inference
  - support-vector-machines
maturity: budding
source: index.rmd L3368-3536
---


Relationship Between SVMs and Logistic Regression
Historical Context and Initial Differences
When support vector machines (SVMs) were first introduced, they were seen as fundamentally different from earlier classification methods such as:

Logistic regression (which models the probability of class membership using a logistic function),
Linear discriminant analysis (which models class boundaries based on statistical assumptions about the data).

SVMs were notable because:

They sought to find a hyperplane that separates the data as much as possible (maximizing the margin).
They allowed for some violations (training points on the “wrong” side of the margin or even the hyperplane).
They introduced the idea of kernels to expand the feature space, making it possible to fit non-linear decision boundaries.

This seemed novel: instead of modeling probabilities, the SVM focused on the geometry of the separating boundary.


Modern View: Deep Connections
Despite these apparent differences, it turns out that SVMs and classical statistical methods (like logistic regression and ridge regression) are deeply related. In fact, the SVM fitting criterion can be rewritten in the familiar “loss + penalty” form that appears throughout statistics and machine learning.

The SVM Objective Function
Let’s formalize the SVM’s objective for a linear [[Data Science/Statistical Inference/Support Vector Machines/Support Vector Classifiers|support vector classifier]]. The function to be learned is:

$$
f(X) = \beta_0 + \beta_1 X_1 + \cdots + \beta_p X_p
$$


SVM Loss + Penalty Formulation
The SVM criterion (from earlier formulas 9.12–9.15) can be expressed as:

$$
\underset{\beta_0, \beta_1, \ldots, \beta_p}{\operatorname{minimize}} \left\{
\sum_{i=1}^{n} \max \left[0, 1 - y_i f(x_i)\right] + \lambda \sum_{j=1}^{p} \beta_j^2
\right\}
$$

where:

- $y_i$ is the class label for observation i, coded as +1 or −1.
- $f(x_i)$ is the value of the decision function for observation i.
- $\lambda$ is a nonnegative tuning parameter that controls regularization.

Interpreting the Terms

$\sum_{i=1}^{n} \max \left[0, 1 - y_i f(x_i)\right]$ is known as the hinge loss:

- For each observation $i$, calculate $y_i f(x_i)$.
- If this value is $\geq 1$, the loss is zero (the point is on the correct side of the margin).
- If this value is $< 1$, the loss increases linearly as the point moves further into the wrong side or closer to the margin.

- $\lambda \sum_{j=1}^{p} \beta_j^2$ is a ridge penalty (also known as L2 regularization), which penalizes the magnitude of the coefficients to prevent overfitting.


Tuning Parameter λ

Large $\lambda$: The penalty on coefficients is strong, so $\beta_1, \ldots, \beta_p$​ are kept small. This allows more margin violations (i.e., more points closer to or on the wrong side of the boundary), leading to a model with higher bias but lower variance (less likely to overfit).
Small $\lambda$: The penalty is weak, so coefficients can be larger to fit the data more closely. This results in fewer margin violations (points are kept further from the decision boundary), leading to lower bias but higher variance (more likely to overfit).

This is mathematically analogous to the trade-off controlled by the parameter C in the earlier SVM constraint $\sum \epsilon_i \leq C$.

General “Loss + Penalty” Framework
The above SVM formulation is a specific case of a very general approach used throughout statistics and machine learning:

$$
\underset{\beta_0, \beta_1, \ldots, \beta_p}{\operatorname{minimize}} \left\{
L(\mathbf{X}, \mathbf{y}, \beta) + \lambda P(\beta)
\right\}
$$

Where:

- $L(\mathbf{X}, \mathbf{y}, \beta)$ is a loss function that measures how well the model fits the data.
- $P(\beta)$ is a penalty function (regularization term) that discourages overly complex models.
- $\lambda$controls the trade-off

Examples:

Ridge regression: Loss is squared error, penalty is sum of squares of coefficients.
$$
    L(\mathbf{X}, \mathbf{y}, \beta) = \sum_{i=1}^n \left( y_i - \beta_0 - \sum_{j=1}^p x_{ij} \beta_j \right)^2
$$

$$
    P(\beta) = \sum_{j=1}^p \beta_j^2
$$

Lasso: Loss is squared error, penalty is sum of absolute values of coefficients.

$$
    P(\beta) = \sum_{j=1}^p |\beta_j|
$$

SVM: Loss is hinge loss, penalty is sum of squares of coefficients.


Hinge Loss vs. Logistic Loss


Hinge Loss (SVM):
$$
    L(\mathbf{X}, \mathbf{y}, \beta) = \sum_{i=1}^{n} \max [0, 1 - y_i f(x_i)]
$$

Zero for points “well-classified” (on correct side of margin).
Increases linearly for points inside margin or misclassified.
Only support vectors (points on or inside the margin) contribute to the loss and thus influence the fit.



Logistic Loss (Logistic Regression):


The loss is never exactly zero but is very small for points far from the boundary.
All points influence the fit, but those far from the boundary have much less effect.



Figure 9.12 (not shown here) visually compares these loss functions as a function of yi​(β0​+β1​xi1​+⋯+βp​xip​).

For hinge loss, the loss is exactly zero for values greater than 1.
For logistic loss, the loss is always positive, but rapidly decreases for larger values.

Model Fitting and the Role of Support Vectors

In SVMs, only the support vectors (points with nonzero hinge loss, i.e., those on or inside the margin) influence the classifier’s coefficients.
In logistic regression, all points influence the coefficients, though those far from the decision boundary have less effect.


Bias-Variance Tradeoff, Model Selection, and Flexibility

The tuning parameter λ (or equivalently C) is crucial:

It controls how flexible or rigid the boundary is.
Too much flexibility (small λ, large coefficients) leads to overfitting (low bias, high variance).
Too little flexibility (large λ, small coefficients) leads to underfitting (high bias, low variance).


The right balance is often found using cross-validation or other model selection techniques.


SVMs, Kernels, and Nonlinear Boundaries

SVMs are not unique in using kernels to handle complex, nonlinear boundaries in the data.
You can use kernels with logistic regression or other methods, though historically kernels are more common in SVMs.
The kernel trick allows you to work in very high- or infinite-dimensional feature spaces without explicitly computing those features.


Extension to Regression: Support Vector Regression

SVMs can also be adapted for regression problems (predicting a continuous value, not a class).
Support Vector Regression (SVR):

Instead of minimizing squared error, SVR minimizes a loss that only penalizes residuals outside a specified “margin” (called the ϵ-insensitive loss).
This means only points with large prediction errors influence the coefficients, analogous to support vectors in classification.




Summary of Key Mathematical Ideas (no skipping):

The SVM objective is a combination of hinge loss (which enforces a margin) and an L2 penalty (which controls model complexity), just like regularized regression methods.
Logistic regression uses a similar “loss + penalty” form but with a different loss function.
Both SVM and logistic regression can be interpreted as fitting a linear or nonlinear boundary, with regularization controlling bias-variance tradeoff.
The choice of tuning parameters (like λ or C) is critical for model performance.
Loss functions determine which training points have the most influence: only support vectors for SVM, all points (with diminishing influence) for logistic regression.
The kernel trick can be applied to SVMs and other models to handle non-linear relationships.
