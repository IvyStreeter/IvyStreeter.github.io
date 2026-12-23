---
title: "Maximal Margin Classifier"
tags:
  - data-science
  - statistical-inference
  - support-vector-machines
maturity: budding
source: index.rmd L2548-2840
---



## What is a hyperplane?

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


## Classification Using a Seperating hyperplane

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
There are various methods for doing this (such as logistic regression, linear discriminant analysis, or [[Data Science/Statistical Inference/Tree-Based Methods/The Basics of Decision Trees|decision trees]]), but this section focuses on using a separating hyperplane.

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



## Maximal Margin Classifier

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



## Construction of the Maximal Margin Classifier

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


## The Non-separable Case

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
Soft Margin and the [[Data Science/Statistical Inference/Support Vector Machines/Support Vector Classifiers|Support Vector Classifier]]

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
