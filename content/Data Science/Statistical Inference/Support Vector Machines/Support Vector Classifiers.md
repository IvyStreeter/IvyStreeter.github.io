---
title: "Support Vector Classifiers"
tags:
  - data-science
  - statistical-inference
  - support-vector-machines
maturity: budding
source: index.rmd L2841-3040
---



## Overview of the Support Vector Classifier

Support Vector Classifiers: Motivation and Principles
Non-separability of Classes
In real-world data, observations from two classes are not always linearly separable—that is, you cannot always draw a straight line (in two dimensions), a flat plane (in three dimensions), or a hyperplane (in higher dimensions) that perfectly divides the classes so that all points from one class are on one side and all points from the other class are on the other side. This fundamental issue is illustrated in Figure 9.4, where some data points from each class are intermingled in such a way that no hyperplane exists to perfectly separate them.
Even When a Separating Hyperplane Exists
Even in situations where a separating hyperplane does exist, using it for classification may not be the best approach. Why? Because:

Perfect Separation = Perfect Fit to Training Data: A classifier based solely on a separating hyperplane will always classify all training data perfectly. Every data point will be on the correct side of the hyperplane (by construction).
Overfitting Risk: If the classifier is forced to fit every training example perfectly, it can become overly sensitive to small changes or outliers in the data.

Sensitivity and Margin
The distance of a data point to the hyperplane is called its margin. The margin is a measure of how confident the classifier is in its prediction for that point: the farther the point is from the hyperplane, the more confident the classifier is.
Sensitivity to Observations

If you add a single new observation, especially if it’s an outlier or on the "edge," the separating hyperplane can shift dramatically to accommodate it.
As shown in Figure 9.5, the addition of just one new point can cause the hyperplane to move significantly, reducing the margin and confidence for other points.
This means the maximal margin hyperplane is not robust: it is highly sensitive to minor changes in the data.

Overfitting

Overfitting occurs when a classifier models not only the underlying pattern but also the noise or peculiarities of the training data.
A [[Data Science/Statistical Inference/Support Vector Machines/Maximal Margin Classifier|maximal margin classifier]] that fits every point (including outliers) perfectly may generalize poorly to new, unseen data because it is too closely tailored to the specifics of the training set.
The margin may become very small or "tiny," which indicates low confidence in the classifications.


Why Allow Imperfect Separation?
Given this sensitivity and overfitting risk, it is often better to use a classifier that does not require perfect separation of the two classes. In practice, this means:

Allowing some points to be misclassified (on the wrong side of the hyperplane).
Allowing some points to be within the margin (too close to the boundary, even if on the correct side).
Focusing on better classification of most points, rather than perfect classification of all points.

This leads to greater robustness, meaning the classifier is less affected by noise, outliers, or small changes in the data.

The Support Vector Classifier (Soft Margin Classifier)
What Is It?

The support vector classifier (also called the soft margin classifier) generalizes the maximal margin classifier to allow for errors and margin violations.
The goal is no longer to find a hyperplane that perfectly separates the classes with the widest possible margin, but rather to find a hyperplane that balances two objectives:

Maximizing the margin (distance from the hyperplane to the nearest points).
Minimizing the number and severity of constraint violations (misclassified or margin-violating points).



How Does It Work?

Slack Variables: Instead of requiring every point to be on the correct side of the margin (as with the hard margin/maximal margin classifier), we introduce variables that allow some points to fall inside the margin or even on the wrong side of the hyperplane.
Penalty Parameter: The optimization problem includes a parameter that controls how much penalty is assigned to points that violate the margin or are misclassified. This balances the trade-off between margin size and classification errors.
Soft Margin: The margin is called "soft" because it is not strict; some points can violate it.

What Does It Achieve?

Most Points Correct: Most training observations will be on the correct side of the margin and hyperplane, but a small subset may not be.
Some Misclassifications: When perfect separation is impossible, some points will necessarily be misclassified (on the wrong side of the hyperplane).
Generalization: By not insisting on perfect classification, the support vector classifier often achieves better generalization to new data.


Generalization and Scenarios

These methods apply to any number of features ($p$), any number of observations ($n$), and any layout of data—even if the classes are highly overlapping, or if outliers are present.
The approach is robust to the addition or removal of a few atypical points.
It can be adjusted (via the penalty parameter) to tolerate more or fewer errors depending on the specific problem or the cost of misclassification.


Summary of Key Points

Separating hyperplanes may not exist, or may not be desirable due to overfitting and sensitivity.
Support vector classifiers allow for misclassification of training data (soft margin), leading to increased robustness and better performance on new data.
Soft margin classifiers are designed to find the best trade-off between margin width and misclassification, rather than perfect separation.


## Details of the Support Vector Classifier

The support vector classifier is a classification method that finds a hyperplane to separate two classes, but unlike the maximal margin classifier, it allows some flexibility:

Most training observations are separated correctly (on the right side and outside the margin),
A small number may be on the wrong side of the margin,
And a smaller number may even be on the wrong side of the hyperplane (misclassified).

This method is particularly useful when perfect separation is not possible or not desirable, due to overlapping classes, noise, or outliers.

The Optimization Problem (Soft Margin SVM)
The support vector classifier is defined formally by solving the following optimization problem:
Variables

- $\beta_0, \beta_1, \ldots, \beta_p$: coefficients of the hyperplane
- $M$: the margin (width between the closest points and the hyperplane)
- $\epsilon_1, \ldots, \epsilon_n$: slack variables, one for each observation, quantifying margin or classification violations

$$
\underset{\beta_0, \beta_1, \ldots, \beta_p, \epsilon_1, \ldots, \epsilon_n, M}{\text{maximize}} \quad M
$$

The goal is to make the margin $M$ as large as possible, while allowing for possible violations.
Constraints


1. Normalization:
$$
   \sum_{j=1}^{p} \beta_j^2 = 1
$$

This ensures the coefficients define the margin in a standardized way, avoiding arbitrary scaling.


2. Soft Margin Constraint:
$$
   y_i(\beta_0 + \beta_1 x_{i1} + \beta_2 x_{i2} + \cdots + \beta_p x_{ip}) \geq M(1 - \epsilon_i) \quad \forall i
$$

- If $\epsilon_i = 0$, the $i$th observation is on the correct side of the margin (at least distance M from the hyperplane).
- If $0 < \epsilon_i \leq 1$, the ith observation is inside the margin but on the correct side of the hyperplane (closer than $M$).
- If $\epsilon_i > 1$, the ith observation is on the wrong side of the hyperplane (misclassified).

3. Slack variables non-negative:

$$
   \epsilon_i \geq 0
$$

Negative slack makes no sense (would mean more than perfect separation).

4. Budget on violations ("C constraint"):

$$
   \sum_{i=1}^n \epsilon_i \leq C
$$

$C$ is a non-negative parameter (called the tuning parameter or budget). It controls how much total violation to the margin and hyperplane is tolerated across all data.


Interpretation of Each Constraint and Parameter
Slack Variables $\epsilon_i$

Each slack variable $\epsilon_i$ quantifies how much the ith data point violates the margin constraint:

- $\epsilon_i = 0$: correctly classified, at least margin M away from the hyperplane (ideal case).
- $0 < \epsilon_i \leq 1$: on the correct side of the hyperplane, but inside the margin (not as confidently classified).
- $\epsilon_i > 1$: on the wrong side of the hyperplane (misclassified).

Tuning Parameter ($C$)

The sum of all slack variables is at most $C$, so:

- Smaller $C$: Less tolerance for violations—margin is narrower, fewer misclassifications or margin violations are allowed, more "rigid" fit.
- Larger $C$: More tolerance for violations—margin can be wider, more misclassifications or violations are allowed, less rigid fit.


$C$ can be chosen using cross-validation or other model selection methods to optimize out-of-sample (test) performance.
If $C = 0$, then all $\epsilon_i = 0$, and the problem reduces to the maximal margin classifier (hard margin SVM), which only works if the data is perfectly separable.

Geometric and Statistical Implications

The resulting hyperplane is not affected by points that are well away from the margin and on the correct side—only the points close to or inside the margin (or misclassified) matter.
These influential points are called support vectors.

Support vectors are the observations that either:

Lie exactly on the margin ($\epsilon_i = 0$ and margin constraint is tight),
Violate the margin ($\epsilon_i > 0$), including those that are misclassified ($\epsilon_i > 1$).


The position of other (non-support vector) observations does not affect the solution.

Bias-Variance Trade-off (Role of $C$)

When $C$ is large:

- Margin is wide.
- Many points violate the margin.
- Many support vectors.
- Classifier is less sensitive to individual points (lower variance), but may underfit (higher bias).


When $C$ is small:

- Margin is narrow.
- Few points violate the margin.
- Fewer support vectors.
- Classifier fits the training data more closely (lower bias), but may be more sensitive to noise or outliers (higher variance).

Comparison With Other Methods

Support vector classifier depends only on a subset of observations (support vectors), making it robust to outliers or changes far from the decision boundary.
Linear discriminant analysis (LDA), in contrast, depends on the means and covariance of all observations in each class.

This means that every observation, even those far from the decision boundary, influences the classifier.


Logistic regression is similar to the support vector classifier in that it is also less sensitive to outlying observations far from the decision boundary.

If you adjust $C$:

High $C$: The classifier allows more violations, margin is larger, more points are support vectors.
Low $C$: The classifier allows fewer violations, margin is smaller, fewer points are support vectors.
As $C$ changes, the number of support vectors and the width of the margin change accordingly.
