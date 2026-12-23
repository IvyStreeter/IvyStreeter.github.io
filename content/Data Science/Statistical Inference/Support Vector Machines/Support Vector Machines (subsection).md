---
title: "Support Vector Machines"
tags:
  - data-science
  - statistical-inference
  - support-vector-machines
maturity: budding
source: index.rmd L3041-3268
---



## Classification with Non-Linerar Decision Boundaries


Converting Linear to Non-Linear Classifiers
The main idea is to start from a linear classifier (like a [[Data Science/Statistical Inference/Support Vector Machines/Support Vector Classifiers|support vector classifier]]), which constructs a linear decision boundary between two classes, and find a general mechanism to convert it into a classifier that can handle non-linear boundaries between classes. The support vector machine (SVM) accomplishes this in an automatic and computationally efficient way.

9.3.1 Classification with Non-Linear Decision Boundaries
Limitations of Linear Classifiers

The support vector classifier is designed for situations where the boundary between two classes is linear; that is, the classes can be separated by a straight line (in 2D), a plane (in 3D), or a hyperplane (in higher dimensions).
In practice, class boundaries are often non-linear. This means a straight line or plane cannot adequately separate the classes.

Analogy to Regression

In regression (Chapter 7), when the relationship between predictors and outcome is non-linear, the performance of linear regression suffers.
To address this, we expand the feature space by including polynomial functions of predictors (e.g., quadratic, cubic terms), so that the model can capture non-linear relationships.

Expanding the Feature Space for Classification

Similarly, for classification, if we suspect (or observe) that the boundary between classes is non-linear, we can enlarge the feature space by including additional features constructed from the original ones, such as:

Quadratic terms: $X_1^2, X_2^2, \ldots, X_p^2$
Cubic terms: $X_1^3, X_2^3, \ldots, X_p^3$
Higher-order polynomials: $X_j^d$ for degree $d$
Interaction terms: $X_j X_{j'}$ for $j \neq j'$
Other non-linear functions

Example of Enlarged Feature Space
Suppose your original predictors are $X_1, X_2, ..., X_p$. Instead of fitting a support vector classifier using just these $p$ features, you could expand the feature space to include their squares:

$$
X_1, X_1^2, X_2, X_2^2, ..., X_p, X_p^2
$$

This results in $2p$ features: each original feature and its square.

Mathematical Formulation in the Enlarged Space
The optimization problem for the support vector classifier, when using quadratic terms, becomes:
$$
\begin{aligned}
& \underset{\beta_0, \beta_{11}, \beta_{12}, ..., \beta_{p1}, \beta_{p2}, \epsilon_1, ..., \epsilon_n, M}{\text{maximize}} \quad M \\
& \text{subject to:} \\
& \quad y_i \left( \beta_0 + \sum_{j=1}^{p} \beta_{j1} x_{ij} + \sum_{j=1}^{p} \beta_{j2} x_{ij}^2 \right) \geq M(1 - \epsilon_i), \\
& \quad \sum_{i=1}^n \epsilon_i \leq C, \quad \epsilon_i \geq 0, \\
& \quad \sum_{j=1}^p \sum_{k=1}^2 \beta_{jk}^2 = 1
\end{aligned}
$$

- $y_i$ is the class label for observation i.
- $x_{ij}$ is the value of feature j for observation i.
- $\beta_0$ is the intercept.
- $\beta_{j1}$ is the coefficient for the linear term in feature j.
- $\beta_{j2}$ is the coefficient for the quadratic term in feature j.
- $\epsilon_i$ are slack variables allowing for violations of the margin.
- $M$ is the margin to be maximized.
- $c$ is a parameter controlling the total allowed margin violations.

Why Does This Lead to Non-Linear Decision Boundaries?
Geometry in Enlarged Space

In the enlarged feature space (with the quadratic features), the SVM finds a linear boundary (a hyperplane).
But when this boundary is projected back to the original feature space, it becomes a non-linear boundary.

The decision boundary in the original space is of the form $q(x) = 0$, where $q(x)$ is a quadratic polynomial in the original features.
Generally, such equations define curves (like parabolas, ellipses, or more complicated shapes) rather than straight lines.



Generalization to Other Expansions

One can go beyond quadratic terms:

Cubic terms: $X_1^3, X_2^3, ...$
Interaction terms: $X_j X_{j'}$ for $j \neq j'$
Higher-order polynomials: Up to any desired degree.
Other functions: Trigonometric, exponential, indicator functions, etc.


The more complex the expansion, the more flexible the resulting decision boundary.

Computational Considerations

Curse of dimensionality: As you add more and more features (especially for high-degree polynomials or many interactions), the number of features can grow very large, quickly becoming computationally infeasible.
Efficient computation: The key innovation of the support vector machine is that it allows us to enlarge the feature space implicitly (using kernels), enabling the computation of very complex, non-linear boundaries without explicitly computing all new features.


Summary of the Mechanism (no summarizing, just expansion):

Linear classifiers work well only when the class boundary is linear.
When class boundaries are non-linear, one can expand the feature space by adding polynomial (and other) terms.
In the expanded space, the SVM finds a linear boundary, which corresponds to a non-linear boundary in the original space.
This approach can be generalized to any type of non-linear expansion, not just polynomials.
The number of features grows rapidly with the degree and number of predictors, making explicit computation expensive or infeasible for large expansions.
The support vector machine, by using kernels, allows us to benefit from these expansions efficiently, as it computes inner products in the expanded space without ever constructing the expanded feature vectors.



## The Supoort Vector Machines
From Support Vector Classifier to SVM
A support vector machine (SVM) is a powerful generalization of the support vector classifier. The support vector classifier finds a linear boundary (a hyperplane) that best separates two classes, possibly allowing some margin violations as controlled by a tuning parameter. However, real-world data often cannot be separated by a straight line (or plane, or hyperplane) in the original feature space, because the relationship between the features and the classes is non-linear.
Enlarging the Feature Space
To solve this, SVMs enlarge the feature space—they implicitly map the original features into a higher-dimensional (even infinite-dimensional) space, where a linear separation might be possible. This mapping is performed not by directly computing new features, but by using a mathematical tool called a kernel.


A kernel is a function that quantifies the similarity between two observations, and mathematically it generalizes the concept of an inner product in the original feature space.
The Inner Product
Given two vectors $a$ and $b$ in $\mathbb{R}^r$, their inner product is
$$
\langle a, b \rangle = \sum_{i=1}^{r} a_i b_i
$$

$$
\langle a, b \rangle = \sum_{i=1}^{r} a_i b_i
$$

This is a measure of similarity, giving a large value when a and b point in similar directions.
For two observations xi​,xi′​ in a p-dimensional feature space, the inner product is

$$
\langle x_i, x_{i'} \rangle = \sum_{j=1}^{p} x_{ij} x_{i'j}
$$

This is the basis of the linear kernel.

The Support Vector Classifier in Terms of Inner Products
It can be shown that the decision function for the linear support vector classifier can be written as:
$$
f(x) = \beta_0 + \sum_{i=1}^n \alpha_i \langle x, x_i \rangle
$$

where

- $\beta_0$ is the intercept,
- $\alpha_i$ are coefficients determined during training, one for each training observation $x_i$.

However, only the support vectors (points on or inside the margin, or misclassified) have non-zero $\alpha_i$. For all other points, $\alpha_i = 0$. Thus, we can rewrite the function more efficiently as:

$$
f(x) = \beta_0 + \sum_{i \in S} \alpha_i \langle x, x_i \rangle
$$

where $S$ is the set of indices for the support vectors.
Key point: To compute $f(x)$ for any new point, we only need the inner product between x and each support vector. All other training points play no role in the prediction.

Generalizing the Inner Product: The Kernel Function
Suppose, instead of just using the linear inner product, we use a more general function K that measures similarity in a potentially more complex way:
$$
K(x_i, x_{i'}) = \text{kernel function applied to } x_i \text{ and } x_{i'}
$$

Now, the decision function becomes:
$$
f(x) = \beta_0 + \sum_{i \in S} \alpha_i K(x, x_i)
$$

This allows the SVM to find non-linear boundaries in the original feature space, because the kernel $K$ implicitly maps the data into a higher-dimensional space where a linear separation is possible.
You never actually need to compute the coordinates in the high-dimensional space; you only need to compute $K(x, x_i)$ for pairs of points.


Types of Kernels
Linear Kernel

$$
K(x_i, x_{i'}) = \langle x_i, x_{i'} \rangle = \sum_{j=1}^{p} x_{ij} x_{i'j}
$$

This corresponds to the standard support vector classifier: the boundary is linear in the original features.
Polynomial Kernel

$$
K(x_i, x_{i'}) = \left(1 + \sum_{j=1}^p x_{ij} x_{i'j} \right)^d
$$

- $d$ is a positive integer, the degree of the polynomial.
- When $d = 1$, this is just the linear kernel.
- When $d > 1$, the boundary in the original feature space becomes more flexible, allowing for curved or more complex shapes. This is equivalent to implicitly fitting a classifier in a space of polynomial features up to degree d.

Radial (Gaussian) Kernel
$$
K(x_i, x_{i'}) = \exp\left(-\gamma \sum_{j=1}^{p}(x_{ij} - x_{i'j})^2\right)
$$

- $\gamma$ is a positive parameter that controls the width of the kernel.
- This kernel measures similarity based on distance between points. If two points are close, the value is near 1; if far, it is near 0.
- This kernel is local: only nearby points have significant influence on the decision for a new observation.

Decision Function With Kernels
With any kernel, the SVM decision function is always:
$$
f(x) = \beta_0 + \sum_{i \in S} \alpha_i K(x, x_i)
$$

The sign of $f(x)$ determines the predicted class label.
Key insights:

The SVM's decision for a new point depends only on its similarity (under the kernel) to the support vectors.
The choice of kernel determines the flexibility and shape of the decision boundary.
Kernels allow SVMs to efficiently compute decision boundaries in spaces that may be vastly higher-dimensional than the original feature space, or even infinite-dimensional (as with the radial kernel).

Kernel trick: By using kernel functions, all computations can be done in terms of the kernel without explicitly transforming data into the higher-dimensional or infinite-dimensional space.
This makes SVMs practical even for very large or complex feature spaces, because the actual computations never leave the original feature space.
For n training observations, you need only compute the kernel for each pair, i.e., $K(x_i, x_{i'})$ for all pairs, which is $\binom{n}{2}$ computations.

Local and Global Behavior

Linear kernel: All points influence the decision globally.
Polynomial kernel: Influence can be more complex, depending on the degree.
Radial kernel: Only points near the test point (in Euclidean distance) influence its classification—far points have negligible effect.

Generalization

Any function $K(x_i, x_{i'})$ that satisfies appropriate mathematical properties (symmetric and positive semi-definite) can serve as a kernel.
The SVM can thus be adapted to a wide variety of tasks, data types, and notions of similarity.

Summary (with no information skipped or summarized):

SVM extends the support vector classifier by allowing complex, nonlinear boundaries using kernels.
Kernels are functions that generalize the inner product to measure similarity in possibly complex ways.
The decision function of an SVM can always be written in terms of kernel evaluations with the support vectors.
Linear kernel yields a linear boundary; polynomial kernel yields a polynomial boundary; radial kernel yields a highly flexible, local boundary.
The kernel trick allows SVMs to work in implicitly vast or infinite-dimensional spaces without explicit computation in those spaces.
Only the support vectors (usually a subset of the training data) determine the boundary; all other observations have no effect on the decision function.
The behavior of the SVM decision boundary (global vs. local, linear vs. nonlinear) is determined by the choice of kernel and its parameters.



## An Application to the Heart Disease Data
