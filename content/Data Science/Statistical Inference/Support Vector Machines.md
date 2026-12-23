---
title: "Support Vector Machines"
tags:
  - data-science
  - statistical-inference
source: index.rmd L2533-3536
---


Simpilest and one of the most elegant classifier

Introduction by Visually Explained:

https://www.youtube.com/watch?v=_YPScrckx28

Pros:
works well with small datasets, easy to interpret, straightforward to implement.



The support vector machine (SVM) is a popular classification method developed in the 1990s. SVMs are considered strong "out of the box" classifiers that perform well in many situations. The maximal margin classifier is a simple linear classifier, but is limited as it cannot be applied to most datasets due to the requirement of a linear boundary. The support vector classifier, is more flexible, and the support vector machine, can handle non-linear boundaries. Theres also SVMs for multiclass problems and these will be compared to other statistical methods like logistic regression. 


## Maximal Margin Classifier


### What is a hyperplane?

In mathematics, a hyperplane is a fundamental geometric concept. In a space with p dimensions (called $p$-dimensional space), a hyperplane is a flat surface that has one dimension less than the ambient space. In other words, it is a subspace of dimension $p$-1. The hyperplane does not need to pass the origin (affine) and is positioned by $\beta_0$, whereas, $(\beta_1, \ldots, \beta_p)$ determines the orientation of the hyperplane.

- If $p$=2: The space is a plane (think of a sheet of paper). A hyperplane in this space is a straight line. This line divides the plane into two regions.
- If $p$=3: The space is three-dimensional (like the world we live in). Here, a hyperplane is a flat, two-dimensional surface—a plane. This plane can divide the three-dimensional space into two parts.
- If $p$=3>3: Though we cannot visualize it easily, the concept still applies. For example, in 4D, a hyperplane is a three-dimensional "slice" of that space.

A hyperplane of two dimensions can be defined as:
$$
\beta_0 + \beta_1 X_1 + \beta_2 X_2 = 0
$$

- $\beta_0, \beta_1, \beta_2$ are constants (parameters or coefficients).
- $X_1, X_2$ are the coordinates of a point in two dimensions.

A point $X = (X_1, X_2)^T$ is on the hyperplane if it satisfies this equation.

When we add more dimensions, $p$-dimensions, the equations becomes:
$$
\beta_0 + \beta_1 X_1 + \beta_2 X_2 + \cdots + \beta_p X_p = 0
$$

- $(X_1, X_2, \ldots, X_p)^T$ is any point in p-dimensional space.
- $\beta_1, \ldots, \beta_p$ are the coefficients for each coordinate.
- $\beta_0$ is called the intercept or bias.

A point $X$ lies on the hyperplane if plugging its coordinates into the equation makes the left side exactly zero.

If $X$ does not satisfy the equation ($X$ is not 0), then we will either have:
$$
   \beta_0 + \beta_1 X_1 + \beta_2 X_2 + \cdots + \beta_p X_p > 0
$$

or 

$$
   \beta_0 + \beta_1 X_1 + \beta_2 X_2 + \cdots + \beta_p X_p < 0
$$

where $X$ will be on one side of the hyperplane or on the other side of the hyperplane.


### Classification Using a Seperating hyperplane

Data represented as matrix $\mathbf{X}$ with $n$ rows and $p$ columns ($n$ x $p$). Each row corresponds to a single observation (or data point) in a p-dimensional space. Generally, we write the $i$-th observation as a column vector:
$$
x_i = \begin{pmatrix}
x_{i1} \\
x_{i2} \\
\vdots \\
x_{ip}
\end{pmatrix}
$$

for $i = 1, 2, \ldots, n$. That is, each observation contains $p$ features (variables, measurements, or inputs), and there are $n$ such observations.

The dataset is assumed to be labeled for binary classification. Each observation $x_i$ has a corresponding label $y_i$, where $y_i$ takes one of two possible values: -1 or +1. These represent the two classes. For example:

- $y_i = +1$ might represent "positive" class
- $y_i = -1$ might represent "negative" class

This labeling is arbitrary; the important point is that there are two classes, and each observation is assigned to one or the other.
You may also have a test observation, denoted as $x^*$, which is a new point in $p$-dimensional space that you want to classify. This test point is written as:
$$
x^* = \begin{pmatrix} x_1^* \\ x_2^* \\ \vdots \\ x_p^* \end{pmatrix}
$$

The values in $x^*$ are the observed feature measurements for this new data point.

The task is to use the labeled training data $\{(x_1, y_1), ..., (x_n, y_n)\}$ to build a classifier—a rule or function that, given any new observation $x^*$, predicts whether it should belong to class +1 or class -1.
There are various methods for doing this (such as logistic regression, linear discriminant analysis, or decision trees), but this section focuses on using a separating hyperplane.

A separating hyperplane is a hyperplane that perfectly divides the training data according to their class labels:

All observations of class +1 are on one side of the hyperplane.
All observations of class -1 are on the other side.

This is made precise by the following property:

For every $i$ such that $y_i = +1$:
$$
  \beta_0 + \beta_1 x_{i1} + \beta_2 x_{i2} + \cdots + \beta_p x_{ip} > 0
$$

For every $i$ such that $y_i = -1$:
$$
  \beta_0 + \beta_1 x_{i1} + \beta_2 x_{i2} + \cdots + \beta_p x_{ip} < 0
$$

Which can be written formally as:
$$
y_i\left(\beta_0 + \beta_1 x_{i1} + \beta_2 x_{i2} + \cdots + \beta_p x_{ip}\right) > 0, \quad \forall i = 1, ..., n
$$

- If $y_i = +1$, then the term in parentheses must be positive.
- If $y_i = -1$, then the term in parentheses must be negative.
- In both cases, the product is positive.

If a hyperplane exists, it can be used to classify new data points. For any new observation $x^*$, compute:
$$
f(x^*) = \beta_0 + \beta_1 x_1^* + \beta_2 x_2^* + \cdots + \beta_p x_p^*
$$

The sign of $f(x^*)$ determines the predicted class:

- If $f(x^*) > 0$, assign to class +1.
- If $f(x^*) < 0$, assign to class -1.

Additionally, the magnitude (absolute value) of f(x∗) gives information about the confidence of the prediction:

- If $|f(x^*)|$ is large, the point $f(x^*)$ is far from the hyperplane, so the prediction is made with high confidence.
- If $|f(x^*)|$ is small (close to zero), $f(x^*)$ is near the hyperplane, so the prediction is less certain.

Thus, the hyperplane not only divides the space into two regions but also provides a "distance" measure that reflects confidence in the classification.

A classifier based on a separating hyperplane always leads to a linear decision boundary. That is, the rule for classifying new points is based on a linear combination of their features, and the dividing surface between the two classes is flat (no curves).



### Maximal Margin Classifier

When your data can be perfectly separated by a hyperplane (that is, you can draw a flat surface so that all points from one class are on one side and all points from the other class are on the other side), there is not just one unique hyperplane that can do this. In fact, there are infinitely many separating hyperplanes. This is because you can move and rotate a seperating hyperplane infinitely in many directions which will result in still perfectly separating the two classes as long as the hyperplane does not cross any of the data points.

So how is the "best" then defined?

A natural and widely-used principle is to choose the maximal margin hyperplane. This is also known as the optimal separating hyperplane. For any given hyperplane, you can measure the perpendicular distance from each data point to the hyperplane. This is the shortest path from the point to the hyperplane, not just along any direction. For each separating hyperplane, you find the smallest such distance among all data points. This is called the margin—the distance from the hyperplane to the closest point among all the training observations.

The maximal margin hyperplane is the one that maximizes this margin. In other words, it is the separating hyperplane that is as far away as possible from the closest data points in the training set. Mathematically: Out of all possible separating hyperplanes, choose the one where the minimal distance from any training observation to the hyperplane is the greatest possible.

The larger the margin, the more confident we can say a classifier in in its predictions. This makes the classifier more robust to small changes or noise in the data. The hope is that the classifier has large enough margins on the training data to reduce the risk of misclassification. In otherwords, we optimized generalization.

Once you have the maximal margin hyperplane, you can classify a new data point $x^*$ by looking at which side of the hyperplane it falls on.


The rule is:
$$
  f(x^*) = \beta_0 + \beta_1 x_1^* + \beta_2 x_2^* + \cdots + \beta_p x_p^*
$$

- If f$f(x^*) > 0$, assign to class +1
- If $f(x^*) < 0$, assign to class -1
- The coefficients $\beta_0, \beta_1, ..., \beta_p$ are those that define the maximal margin hyperplane.

The maximal margin hyperplane lies at the center of the widest possible "slab" (region between two parallel hyperplanes) that can be fit between the two classes, such that no points lie inside the slab.

If you examine the data, you will typically find that some points are exactly at the edge of the margin, i.e., they are closest to the maximal margin hyperplane.


These points are called support vectors.

They are "supporting" the maximal margin hyperplane in the sense that if you moved any one of these points, the position of the maximal margin hyperplane would change.
Only these points matter for determining the hyperplane: moving any other point (that is farther from the margin) will not affect the maximal margin hyperplane, as long as it does not cross into the margin.

In 2D, you usually see two parallel dashed lines on either side of the maximal margin hyperplane, and the support vectors are the points that lie exactly on these dashed lines.

In any number of dimensions, support vectors are the points that are at the minimal distance from the hyperplane. The number of support vectors is at least p (the number of features), but can be more.
The property that only the support vectors determine the hyperplane is crucial; it leads to efficient algorithms and is a key idea in support vector machines (SVMs).


Overfitting and High Dimensions

While the maximal margin classifier is often successful, it can overfit when the number of features $p$ is large compared to the number of data points $n$.
That is, in high-dimensional spaces, even random or noisy data can sometimes be perfectly separated, but the resulting hyperplane may not generalize well to new data.



### Construction of the Maximal Margin Classifier

Suppose you have a dataset consisting of n training observations. Each observation is a point in $p$-dimensional space, denoted as:
$$
x_1, x_2, \ldots, x_n \in \mathbb{R}^p
$$

Each observation $x_i$ is associated with a class label $y_i$, where $y_i$ can take on one of two possible values: -1 or +1. That is,
$$
y_1, y_2, \ldots, y_n \in \{-1, 1\}
$$
The goal is to find the maximal margin hyperplane: a separating hyperplane that maximizes the minimum distance (the margin) between itself and any of the training observations. This hyperplane will be used as a classifier.

The Optimization Problem
To find the maximal margin hyperplane, you need to solve the following optimization problem. You are searching for the values of the hyperplane parameters $\beta_0, \beta_1, \ldots, \beta_p$ and the margin $M$:

$$
\underset{\beta_0, \beta_1, \ldots, \beta_p, M}{\text{maximize}} \quad M
$$

You want to make the margin M as large as possible.
Subject to (Constraints):


1. Normalization Constraint:
$$
   \sum_{j=1}^{p} \beta_j^2 = 1
$$

This means the vector of coefficients $(\beta_1, \beta_2, \ldots, \beta_p)$ has length 1 (unit norm). It's a mathematical trick to ensure that the margin is measured in a consistent way; otherwise, you could make the margin arbitrarily large by simply scaling all the coefficients.

2. Margin Constraint:
$$
   y_i \left(\beta_0 + \beta_1 x_{i1} + \beta_2 x_{i2} + \cdots + \beta_p x_{ip}\right) \geq M \qquad \forall i = 1, \ldots, n
$$

This must hold for every observation in the training set.

- If $y_i = +1$, this constraint requires that the hyperplane function at $x_i$ is at least M (i.e., at least margin M away from the hyperplane, on the correct side).
- If $y_i = -1$, the constraint requires the hyperplane function at $x_i$ is at most -$M$ (i.e., at least margin M away from the hyperplane, but on the other side).
- In both cases, the left-hand side must be at least $M$, so all observations are not only on the correct side of the hyperplane, but also at least a distance $M$ away from it.

Margin Constraint
The constraint
$$
y_{i}\left(\beta_{0}+\beta_{1} x_{i 1}+\beta_{2} x_{i 2}+\cdots+\beta_{p} x_{i p}\right) \geq M
$$

ensures that every point is not just classified correctly, but with some cushion or buffer of size $M$, which is the margin. This is a stricter requirement than simply being on the correct side.

Normalization Constraint
The constraint
$$
\sum_{j=1}^{p} \beta_j^2 = 1
$$

is needed because without it, the coefficients could be scaled up or down arbitrarily, which would make the margin $M$ meaningless (since both the coefficients and margin would scale together). By fixing the length of the coefficient vector, the margin is a real, interpretable distance.

Invariance to Scaling
If you have a hyperplane defined by
$$
\beta_0 + \beta_1 x_{i1} + \beta_2 x_{i2} + \cdots + \beta_p x_{ip} = 0
$$

then multiplying all coefficients by any nonzero constant $k$ (i.e., using $k \beta_0, k \beta_1, \ldots, k \beta_p$) gives the same hyperplane: 

$$
k\left(\beta_0 + \beta_1 x_{i1} + \beta_2 x_{i2} + \cdots + \beta_p x_{ip}\right) = 0
$$

So, the normalization constraint makes sure we’re only considering one scaling for the coefficients.

Perpendicular Distance to the Hyperplane
The formula
$$
y_{i}\left(\beta_{0}+\beta_{1} x_{i 1}+\beta_{2} x_{i 2}+\cdots+\beta_{p} x_{i p}\right)
$$

with the normalization constraint in place, gives the perpendicular distance from the $i$-th training observation to the hyperplane. This is because, when the norm of the coefficient vector is 1, the value inside the parentheses is the signed distance from the point to the hyperplane along the normal direction (the direction perpendicular to the hyperplane).


### The Non-separable Case

The Non-separable Case in Classification
Maximal Margin Classifier and Its Limitation
The maximal margin classifier is a method for classifying data that works by finding the separating hyperplane with the largest possible margin between two classes. This approach is only feasible if the data are linearly separable—that is, if there exists at least one hyperplane that puts all data points of one class on one side, and all points of the other class on the other side, with no errors.
This requirement is formalized mathematically:

The optimization problem (described in the previous section, involving maximizing $M$ subject to all training points being at least margin $M$ from the hyperplane and on the correct side) only has a solution with M>0 if and only if the data is perfectly separable.
If even a single data point is on the wrong side (for example, due to noise, outliers, or overlapping distributions), no hyperplane can satisfy all the constraints, and thus the optimization problem has no feasible solution with a positive margin.

When Data Is Not Linearly Separable
In many real-world situations, data from two (or more) classes overlap in feature space. This means:

There may be points from both classes that are intermingled or close together in some regions.
There may be outliers, or the boundary between classes may be nonlinear, or the features may not provide enough information to separate the classes perfectly.

In such cases:

No separating hyperplane exists that can perfectly divide the data into two classes with all points correctly classified.
The optimization problem for the maximal margin classifier cannot produce a solution where $M > 0$, because at least one constraint will always be violated (a point will be on the wrong side or within the margin).

What Happens Next?
While perfect separation may not be possible, we still want a classifier that performs well, ideally by finding a boundary that almost separates the classes as well as possible. This leads to the idea of relaxing the constraints of the maximal margin classifier.
Soft Margin and the Support Vector Classifier

Soft margin: Instead of requiring every point to be perfectly classified and at least margin $M$ away from the hyperplane, we allow some points to:

Be on the wrong side of the hyperplane (misclassified).
Lie within the margin (correctly classified but too close to the boundary).


The idea is to find a balance: maximize the margin as much as possible, but permit some violations of the constraints, penalizing them in the optimization.
This is called the soft margin approach.

Support Vector Classifier

The support vector classifier is the generalization of the maximal margin classifier to the non-separable case.
It introduces new variables (called slack variables) and a penalty parameter to control the trade-off between margin size and classification errors.
The optimization problem is adjusted to allow constraint violations, but penalizes them—so the solution is a hyperplane that “almost” separates the classes, but with the best possible trade-off between margin and misclassifications.


Generalization

This issue (no separating hyperplane) can arise in any dimension ($p$), with any number of points ($n$), and for any arrangement of feature values and labels.
The soft margin approach and support vector classifier can be used in all these cases, and are the foundation for support vector machines (SVMs).



## Support Vector Classifiers


### Overview of the Support Vector Classifier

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
A maximal margin classifier that fits every point (including outliers) perfectly may generalize poorly to new, unseen data because it is too closely tailored to the specifics of the training set.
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


### Details of the Support Vector Classifier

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


## Support Vector Machines


### Classification with Non-Linerar Decision Boundaries


Converting Linear to Non-Linear Classifiers
The main idea is to start from a linear classifier (like a support vector classifier), which constructs a linear decision boundary between two classes, and find a general mechanism to convert it into a classifier that can handle non-linear boundaries between classes. The support vector machine (SVM) accomplishes this in an automatic and computationally efficient way.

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



### The Supoort Vector Machines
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



### An Application to the Heart Disease Data


## SVM with More than Two classes

SVMs With More Than Two Classes
Binary Versus Multi-Class Classification
Until now, the discussion of support vector machines (SVMs) has focused exclusively on binary classification—distinguishing between two classes (for example, “yes” vs. “no”, “disease” vs. “no disease”, “cat” vs. “dog”). In binary SVM, a single separating hyperplane is learned, separating the two classes as well as possible (with a margin).
However, in many real-world problems, you must classify observations into one of $K$ classes, where $K > 2$. For example, classifying images as “cat”, “dog”, or “rabbit” means $K = 3$.
The Challenge
SVMs are naturally constructed for two-class separation. There is no single hyperplane that can, in general, simultaneously separate more than two classes. Thus, to use SVMs for multi-class problems, we must adapt the approach.
Two Main Approaches: One-Versus-One and One-Versus-All


### One-Versus-One Classification

Two Main Approaches: One-Versus-One and One-Versus-All
1. One-Versus-One (All-Pairs) Classification

Concept: For $K$ classes, construct a separate SVM classifier for every possible pair of classes.
The number of unique pairs among $K$ classes is:
$$
  \binom{K}{2} = \frac{K(K-1)}{2}
$$
  
For each pair $(k, k')$, fit an SVM that distinguishes class $k$ (coded as +1) from class $k'$ (coded as -1), ignoring all other classes for that classifier.

Classification Process for a Test Observation

    1. For a new observation, run it through each of the \(\binom{K}{2}\) SVMs.
    2. Each SVM “votes” for one of its two classes (the one it assigns to the observation).
    3. Count up the votes: For each class, count how many times it was selected by the pairwise classifiers.
    4. Final assignment: Assign the observation to the class with the most votes across all \(\binom{K}{2}\) classifiers.


Generalization: This approach works for any number $K > 2$ of classes.
Advantage: Each classifier only has to distinguish between two classes at a time, so the problem stays as simple as possible.
Disadvantage: The number of classifiers to train and evaluate grows quadratically with $K$. For large $K$. this can become computationally expensive.


### One-Versus-All Classification

2. One-Versus-All (One-Versus-Rest) Classification

Concept: For $K$ classes, construct $K$ different SVMs.
Each SVM is trained to distinguish one class (coded as +1) from all the other classes (coded as -1) combined.

Classification Process for a Test Observation

1. For each class $k$, fit an SVM that separates class k from all other classes.

  - The SVM for class $k$ yields a set of parameters: $\beta_{0k}, \beta_{1k}, \ldots, \beta_{pk}$

2. For a test observation $x^* = (x_1^*, x_2^*, \ldots, x_p^*)$, compute the score for each class:
$$
   f_k(x^*) = \beta_{0k} + \beta_{1k} x_1^* + \beta_{2k} x_2^* + \cdots + \beta_{pk} x_p^*
$$

for all $k = 1, \ldots, K$.
3. Final assignment: Assign the observation to the class k with the largest score $f_k(x^*)$.
  - The largest score corresponds to the highest “confidence” that the observation belongs to that class, according to the SVM for that class.

Generalization: This approach also works for any number $K > 2$ of classes.
Advantage: Only $K$ classifiers are needed (linear in $K$), so it is computationally simpler for large $K$.
Disadvantage: Each classifier must learn to separate one class from a potentially very heterogeneous set (“all other classes”), which can be more difficult, especially if classes are not well separated.


Mathematical Details and Generality
Number of Classifiers

One-versus-one: $\binom{K}{2} = \frac{K(K-1)}{2}$ SVMs
One-versus-all: $K$ SVMs

Coding of Classes

In each classifier, the classes being compared are coded as +1 and -1. All other classes are ignored (for one-versus-one) or lumped together as -1 (for one-versus-all).

Decision Rule

One-versus-one: Assign by majority vote across all pairwise comparisons.
One-versus-all: Assign to the class whose SVM gives the largest value of the decision function for the test observation.


Examples of Application (Generalized)
Suppose you have a dataset with $K$ different animal species, and you want to classify new images based on features (such as color, size, shape, etc.).

One-versus-one: You build a separate SVM for every pair of species (cat vs. dog, cat vs. rabbit, dog vs. rabbit, etc.), then combine their votes for each new image.
One-versus-all: For each species, you build an SVM to distinguish that species from all others combined, then, for a new image, assign it to the species whose classifier is most confident.


Summary of the Core Ideas (no skipping or summarizing):

SVMs are fundamentally binary classifiers, and do not naturally extend to multi-class problems.
Two common strategies make SVMs work for any number of classes:

One-versus-one: Build classifiers for every possible pair of classes and use majority voting.
One-versus-all: Build one classifier per class, each distinguishing that class from all others, and assign based on the highest score.


The formulas and decision rules outlined above are general and apply for any number of classes, any type of features, and any SVM kernel (linear, polynomial, radial, etc.).
The choice between one-versus-one and one-versus-all depends on computational constraints, the nature of the data, and class separability.

If you want to see the explicit step-by-step training or prediction process for either method, or want a concrete worked example, just say the word!


## Relationship to Logistic Regression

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
Let’s formalize the SVM’s objective for a linear support vector classifier. The function to be learned is:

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
