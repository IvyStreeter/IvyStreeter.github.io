---
title: "Principal Components Analysis (PCA)"
tags:
  - data-science
  - statistical-inference
  - unsupervised-learning
maturity: budding
source: index.rmd L1539-1896
---


Principal Components Analysis (PCA) is a method used to reduce a large set of correlated variables into a smaller set of representative variables (principal components) that explain most of the variability in the data. PCA identifies directions in the data with the most variation and creates new variables along those directions. It is an unsupervised technique, relying only on the features and not on any response variable. PCA is useful for data visualization, dimensionality reduction, and even filling in missing data, and is discussed here as a tool for exploring data without labeled outcomes.


## What are principal components?

We aim to visualize high-dimensional data and reduce it in principal components analysis. Suppose you have a dataset with $n$ observations. For each observation, you have measured $p$ different features or variables, denoted $X_{1}, X_{2}, \ldots, X_{p}$. You want to visually explore this data, which is a common first step in exploratory data analysis. 

One simple approach is to create scatterplots of the data. A scatterplot typically shows two variables at a time, with one on the x-axis and the other on the y-axis. If you have p variables, you could, in theory, make a scatterplot for every possible pair of variables. The number of such pairs is given by the binomial coefficient $\binom{p}{2} = \frac{p(p-1)}{2}$​. For example, if you have 10 features (i.e., $p = 10$), there are 45 different scatterplots you could make. 

However, as $p$ increases, the number of possible scatterplots grows quickly and becomes unmanageable. Not only is it impractical to look at so many plots, but most of them won't be very useful. Each scatterplot only shows the relationship between two features at a time, and therefore contains only a small part of the overall information present in the entire dataset. When $p$ is large, you need a better way to visualize the structure of the data. 

The goal is to find a way to represent the data in a low-dimensional space (for example, two or three dimensions) that still preserves as much of the important information (variation) in the data as possible. If you can find such a representation, you can plot the data in this new space and get a meaningful visualization, even if the original data had many more dimensions.

**What Principal Components Analysis (PCA) Does** 

Principal Components Analysis (PCA) is a mathematical technique that addresses this problem. PCA finds a new set of dimensions, called principal components, which are linear combinations of the original features. Each observation in your data (which originally lived in a p-dimensional space) can now be represented in a lower-dimensional space (for example, two or three principal components), where each new dimension captures as much of the variation (difference among observations) in the data as possible.

The idea is that not all of the original $p$ variables are equally “interesting” in terms of how much they vary across your observations. PCA finds the directions (in the $p$-dimensional space) along which the data varies the most. These directions are called principal components. The first principal component is the direction along which the data varies the most; the second is the direction (orthogonal to the first) along which the remaining variation is maximized, and so on.

**How the First Principal Component is Defined**

The first principal component is a normalized linear combination of the original variables:
$$
Z_{1} = \phi_{11} X_{1} + \phi_{21} X_{2} + \cdots + \phi_{p1} X_{p}
$$

The coefficients$\phi_{11}, \ldots, \phi_{p1}$​ are called the loadings for the first principal component. The vector $\phi_{1} = (\phi_{11}, \phi_{21}, \ldots, \phi_{p1})^{T}$ is called the loading vector.

Normalization means that the sum of the squares of the loadings is equal to 1:
$$
\sum_{j=1}^{p} \phi_{j1}^{2} = 1
$$

This normalization is important so that you don't get arbitrarily large variances by just making the coefficients very large.

**Finding the First Principal Component**

Suppose your dataset is represented as a matrix $\mathbf{X}$ of size $n \times p$, where $n$ is the number of observations and $p$ is the number of features. Before finding principal components, you center each variable (feature) so that it has mean zero. This is done by subtracting the mean of each column from every entry in that column.

You look for the linear combination of features (using coefficients $\phi_{11}, \ldots, \phi_{p1}$ that gives a new variable $z_{i1}$for each observation $i$:

$$
z_{i1} = \phi_{11} x_{i1} + \phi_{21} x_{i2} + \cdots + \phi_{p1} x_{ip}
$$

The goal is to choose the coefficients $\phi_{11}, \ldots, \phi_{p1}$ so that the sample variance of the $z_{i1}$ values is as large as possible, subject to the constraint that the sum of squared coefficients is 1:

$$
\underset{\phi_{11}, \ldots, \phi_{p1}}{\operatorname{maximize}} \left\{ \frac{1}{n} \sum_{i=1}^{n} \left( \sum_{j=1}^{p} \phi_{j1} x_{ij} \right)^2 \right\} \quad \text{subject to} \quad \sum_{j=1}^{p} \phi_{j1}^2 = 1
$$

This is a classic optimization problem, and it can be solved using a method called eigen decomposition from linear algebra.
The resulting $z_{i1}$ values (for $i = 1, 2, \ldots, n$) are called the scores of the first principal component. The loading vector $\phi_{1}$​ defines the direction in which the data vary the most. If you project the data points onto this direction, you obtain the principal component scores.

**Geometric Interpretation**

Geometrically, the loading vector $\phi_{1}$gives a direction in the original feature space. Each observation (data point) is projected onto this direction, and the resulting value is the score for that observation on the first principal component. In the special case where there are only two features, this direction can be easily drawn as a line on a scatterplot. In higher dimensions, it's a direction in p-dimensional space.
As an example, if you have two features, the first principal component loading vector might be $\phi_{11} = 0.839$, $\phi_{21} = 0.544$. This defines a specific direction in the two-dimensional space of the features.

**The Second Principal Component**

After finding the first principal component, you can look for a second linear combination of the features (the second principal component) that:

Has the largest possible variance among all linear combinations that are uncorrelated with the first principal component; and
Is orthogonal (perpendicular) to the first principal component in the feature space.

Mathematically, the second principal component scores are:

$$
z_{i2} = \phi_{12} x_{i1} + \phi_{22} x_{i2} + \cdots + \phi_{p2} x_{ip}
$$

where the loading vector $\phi_{2} = (\phi_{12}, \phi_{22}, \ldots, \phi_{p2})^T$ is chosen so that $\phi_{1}$​ is orthogonal to $\phi_{2}$ and the sum of squared coefficients is 1.
If you only have two features, the direction of the second principal component is uniquely determined (it must be perpendicular to the first). With more features, there can be several principal components, each defined in the same way (maximizing variance, being orthogonal to all previous components).

**Using Principal Components for Visualization**

Once you have computed the principal components, you can use them to create low-dimensional representations of the data. For example, you can make a scatterplot of the data using the first two principal component scores as the axes. This gives you a two-dimensional plot that tries to preserve as much of the variation in the original high-dimensional data as possible.

You can also plot the first principal component against the second, or the second against the third, and so on, to explore different aspects of the data's structure. Geometrically, this is like projecting the data into the subspace spanned by the first few principal components and plotting the projected points.


## Another interpretation of Principle Components

Principal component loading vectors and their relationship with variance. The first two principal component loading vectors in a simulated three-dimensional dataset are shown in Figure 12.2. These two loading vectors span a plane in 3D space. A "plane" in 3D is a flat, two-dimensional surface, and in this context, it is defined by the two principal component loading vectors. This plane is special because it is the plane along which the set of data points (the observations) have the highest variance. In other words, if you were to look for the flattest surface that best fits the spread of the data, the plane defined by the first two principal component directions is that surface. 

These Principal Components are directions of maximal variation. Principal component loading vectors were described as directions in feature space along which the data varies the most. That is, PCA finds directions in the dataset such that, if you were to project all your data points onto these directions, the spread (variance) of the projected values would be as large as possible. The principal component scores are the coordinates of the projections of the data points onto these directions.

When we think about principal components, they are closest to low-dimensional planes as possible for all data points. This is an alternative (but equivalent) interpretation of principal components.Principal components identify low-dimensional linear surfaces (lines, planes, hyperplanes, etc.) that are as close as possible to all of the data points. "Closeness" here is measured using the average squared Euclidean distance from each data point to the surface. The Euclidean distance is the straight-line distance between two points in space.

The first Principal Component is the first line in $p$-dimensional space (where $p$oints (where $n$ is the number of observations). "As close as possible" means that the sum of the squared distances from each data point to the line is as small as possible, among all possible lines through the origin in $p$-dimensional space. In Figure 6.15, this is illustrated by dashed lines showing the distance from each observation to the line. The appeal of this is that you find a single dimension that lies "in the middle" of all the data points, providing a summary of the entire dataset in just one dimension.

When we state "closest", the principal component are low-dimensional approximations. The first two principal components define a plane in $p$-dimensional space that is as close as possible (in terms of average squared Euclidean distance) to all $n$ observations. In general, the first $M$ principal components (for any $M$) define an $M$-dimensional linear subspace (hyperplane) that is as close as possible to the data cloud. This interpretation leads to the idea of approximating each element $x_{ij}$ of the data matrix (the value of feature $j$ for observation $i$) by a sum involving the first $M$ principal components:

$$
    x_{ij} \approx \sum_{m=1}^{M} z_{im} \phi_{jm}
$$

Here, $z_{im}$ is the score of observation $i$ on principal component $m$.
$\phi_{jm}$ is the loading of feature $j$ on principal component $m$.

In other words, for each observation-feature pair, the value is approximated by multiplying the score of the observation on each principal component by the loading of the feature on that principal component, and summing over the first $M$ components.


The formal optimization of the best low-dimensional approximation can initially be expressed as:

$x_{ij} \approx \sum_{m=1}^{M} a_{im} b_{jm}$

where $a_{im}$ and $b_{jm}$are numbers to be determined.

The best approximation (in the sense of being closest to the actual data) is the one that minimizes the sum of squared residuals (the squared differences between the actual data and the approximation), summed over all features and all observations:

$$
    \underset{A \in \mathbb{R}^{n \times M}, B \in \mathbb{R}^{p \times M}}{\operatorname{minimize}}
    \left\{ \sum_{j=1}^{p} \sum_{i=1}^{n} \left( x_{ij} - \sum_{m=1}^{M} a_{im} b_{jm} \right)^2 \right\}
$$

Here, $A$ is an $n \times M$ matrix (with entries $a_{im}$​), and $B$ is a $p \times M$ matrix (with entries $b_{jm}$​).

It turns out that the solution to this minimization problem is given by the first $M$ principal component scores and loadings: for the optimal $A$ and $B$, $a_{im} = z_{im}$ (the score of observation $i$ on component $m$), and $b_{jm} = \phi_{jm}$ (the loading of feature $j$ on component $m$).

This means the smallest possible value of the sum of squared residuals (the best possible approximation) is:

$$
    \sum_{j=1}^{p} \sum_{i=1}^{n} \left( x_{ij} - \sum_{m=1}^{M} z_{im} \phi_{jm} \right)^2
$$

The first $M$ principal component score vectors and the first $M$ loading vectors together give the best possible linear, $M$-dimensional approximation to the data (in terms of squared Euclidean distance).
If you choose $M$ large enough (specifically, $M = \min(n-1, p)$), then the approximation becomes exact:

$$
    x_{ij} = \sum_{m=1}^{M} z_{im} \phi_{jm}
$$

This means that, for a sufficiently large number of principal components, you can reconstruct the entire original dataset exactly from the principal component scores and loadings.


## The Proportion of Variance Explained (PVE) in PCA

When we perform Principal Component Analysis (PCA) on a dataset, we transform the data from its original coordinate system (often, each axis is a measured variable or feature) to a new system defined by the principal components. We want to project the data so that we can capture patterns in the data. For example, if we have a dataset with three features (so every observation is a point in 3D space), we can use PCA to find three new axes (principal components) that are linear combinations of the original axes.

Often, the most important structure in the data can be seen by looking only at the first few principal components (those that capture the most variation in the data). For example, by projecting the data onto the first two principal components, we get a two-dimensional view of the data. If the data really “lives” mostly in a two-dimensional subspace, this projection will preserve most of the relationships between the observations.

In Figure 12.2, the first two principal component loading vectors are used to create a two-dimensional “plane” in the original three-dimensional space. When the data is projected onto this plane, the main patterns are preserved: groups of points that are near each other in 3D also remain close in the 2D projection. Similarly, in the USArrests data example (with 50 observations and 4 variables), projecting the data onto the first two principal components gives a good summary of the main structure in the data.

This leads to an important question: How much information do we lose by keeping only the first few principal components? Or, put differently: How much of the total variation in the data is captured by the first few principal components? This motivates the concept of the proportion of variance explained (PVE) by each principal component.

The total variance in the data is a measure of how much the values of all variables differ from their means across all observations. In PCA, we usually center each variable to have mean zero (subtract the mean of each column from every entry in that column). The total variance is calculated by summing the variances of each variable:

$$
\sum_{j=1}^{p} \operatorname{Var}(X_j) = \sum_{j=1}^{p} \frac{1}{n} \sum_{i=1}^{n} x_{ij}^2
$$

- $p$ is the number of variables (features). \ 
- $n$ is the number of observations (samples). \ 
- $x_{ij}$​ is the centered value (mean-zero) of variable $j$ for observation $i$.

So, for each feature, we square each centered value, sum over all observations, divide by n (to get the variance for that feature), and then sum over all features.

Each principal component is itself a new variable, created as a specific linear combination of the original variables:

$$
z_{im} = \sum_{j=1}^{p} \phi_{jm} x_{ij}
$$

$z_{im}$ is the score of observation $i$ on principal component m.
$\phi_{jm}$is the loading (weight) of variable $j$ on principal component $m$.

The variance explained by the mth principal component is:
$$
\frac{1}{n} \sum_{i=1}^{n} z_{im}^2 = \frac{1}{n} \sum_{i=1}^{n} \left( \sum_{j=1}^{p} \phi_{jm} x_{ij} \right)^2
$$

This formula squares each score, sums over all observations, and divides by n to get the variance.

The (Proportion of Variance Explained) PVE for the $m$th principal component is the fraction of the total variance that is captured by that component:

$$
\text{PVE}_m = \frac{ \sum_{i=1}^n z_{im}^2 }{ \sum_{j=1}^p \sum_{i=1}^n x_{ij}^2 } = \frac{ \sum_{i=1}^n \left( \sum_{j=1}^p \phi_{jm} x_{ij} \right)^2 }{ \sum_{j=1}^p \sum_{i=1}^n x_{ij}^2 }
$$

The numerator is the total variance explained by the mth principal component. The denominator is the total variance in the entire dataset.

Each PVE is a positive number between 0 and 1. The sum of the PVEs for all principal components is 1, meaning that together, they account for all the variance in the data. To find the cumulative PVE for the first $M$ principal components, simply add the PVEs for each of those components.

Relationship to Data Approximation and Residual Error
Recall from the previous section: the first M principal components provide the best M-dimensional linear approximation to the data (in terms of minimizing the squared error between the actual data and the approximation). The total variance in the data can be split into two parts:

The variance explained by the first $M$ principal components.
The mean squared error (MSE) of the approximation using those $M$ components.

This decomposition is written:

$$
\sum_{j=1}^p \frac{1}{n} \sum_{i=1}^n x_{ij}^2 = \sum_{m=1}^M \frac{1}{n} \sum_{i=1}^n z_{im}^2 + \frac{1}{n} \sum_{j=1}^p \sum_{i=1}^n \left( x_{ij} - \sum_{m=1}^M z_{im} \phi_{jm} \right)^2
$$

The left side is the total variance in the data.
The first term on the right is the variance explained by the first M principal components.
The second term is the mean squared error of the best M-dimensional approximation.

This relationship means that maximizing the variance explained by the first $M$ principal components is equivalent to minimizing the mean squared error of the approximation.

The PVE for the first $M$ components can also be written in terms of total and residual sum of squares  $R^2$:

$$
1 - \frac{ \sum_{j=1}^p \sum_{i=1}^n \left( x_{ij} - \sum_{m=1}^M z_{im} \phi_{jm} \right)^2 }{ \sum_{j=1}^p \sum_{i=1}^n x_{ij}^2 } = 1 - \frac{\mathrm{RSS}}{\mathrm{TSS}}
$$

TSS (Total Sum of Squares): the sum of squared entries in the data matrix.
RSS (Residual Sum of Squares): the sum of squared errors of the $M$-dimensional approximation.

This formula is analogous to the $R^2$ statistic in regression, representing the proportion of variance explained by the approximation, or in this case, by the first $M$ principal components.


## Uniqueness of the Principal Components

A principal component loading vector is a set of coefficients (weights) assigned to the original variables (features) in a dataset. In PCA, each principal component is defined as a particular linear combination of the original variables. The coefficients in this linear combination are called the loadings, and for each principal component, these loadings are collected into a vector—the principal component loading vector.
If you have$p$ variables, the loading vector for the $m$th principal component is: 

$$
\phi_{1m},\, \phi_{2m},\, \ldots,\, \phi_{pm}
$$

This vector describes a direction in the $p$-dimensional space of your features.

When we say a principal component loading vector is "unique up to a sign flip," we mean that the direction defined by the loading vector is unique, but the actual vector you get could point in either direction along the same line. That is, both $\phi$ and $-\phi$ define exactly the same line or direction in space. If you run PCA using two different software packages, you may find that the loading vectors for a principal component are the same except for the sign of every element: one package might give [0.5,-0.7,0.5], while another gives [-0.5,0.7,-0.5]. Both are equally valid. The sign does not matter for interpretation, because the principal component represents a direction, not an arrow pointing a particular way along that direction.

In mathematical terms, the principal component loading vector specifies a one-dimensional linear subspace (a line) in p-dimensional space.
A line has no preferred direction: the line through the origin defined by $\phi$ is exactly the same as the line defined by $-\phi$.
Flipping the sign of the loading vector just reverses the direction of the vector, not the subspace it spans. For example, imagine a line through the origin in 3D space. If you specify a direction, say (1,2,3), that line also includes the direction (-1,-2,-3). Both directions describe the same infinite line, just pointing in opposite directions.


The principal component scores for each observation (the projections of the data onto the principal component direction) are also unique up to a sign flip. Suppose the score for observation i on component m is zim​. If you flip the sign of the loading vector ($\phi_{jm}$to $-\phi_{jm}$), then the scores for each observation also flip sign ($z_{im}$ to $-z_{im}$. This is because:

$$
    z_{im} = \sum_{j=1}^p \phi_{jm} x_{ij}
$$

When using principal components to approximate or reconstruct the original data (using the formula $x_{ij} \approx \sum_{m=1}^M z_{im} \phi_{jm}$, the product $z_{im} \phi_{jm}$ is what matters. If you flip the sign of both the loading vector and the scores, you have:

$z_{im} \to -z_{im}$ \
$\phi_{jm} \to -\phi_{jm}$ \
The product $z_{im} \phi_{jm} \to (-z_{im})(- \phi_{jm}) = z_{im} \phi_{jm}$


Therefore, the reconstructed or approximated value xij​ does not change at all if both are sign-flipped. The final result is completely unchanged.

In geometric terms, the principal component direction is a line through the origin in feature space. The sign flip corresponds to moving along the line in the opposite direction, but because the line is infinite in both directions, the choice of “which way is positive” is arbitrary. This is analogous to how, in a coordinate system, the direction of axes is arbitrary, and flipping all values along an axis doesn't change the data's structure, just the orientation. When comparing principal component results from different sources (e.g., different software, textbooks, or computations), do not be concerned if the loadings or scores appear with opposite signs. As long as the directions (and relationships between variables) are preserved, the analysis and interpretation remain valid and unchanged.


## Deciding How Many Principal Components to Use

Suppose you have a data matrix $\mathbf{X}$ with $n$ rows (observations, or samples) and $p$ columns (variables, or features). The process of Principal Component Analysis (PCA) decomposes this matrix into a set of principal components. Mathematically, the maximum number of distinct principal components you can extract is $\min(n-1, p)$:

If you have more features than observations $p > n-1$, then you can only get $n-1$ principal components with nonzero variance, because after centering, the data lies in an $n-1$ dimensional subspace.
If you have more observations than features $n > p$, you can get $p$ principal components.

However, in practice, we are rarely interested in keeping all possible principal components. We want to reduce the dimensionality of the data and retain only those components that capture the main structure or variation in the data.

Our aim is to use the smallest number of principal components that give us a good understanding of the data. "Good understanding" here means being able to capture the main patterns, clusters, or trends present in the data, while discarding noise or less informative variation.

There is no single, universally agreed-upon rule for how many principal components should be kept. The answer depends on the specific context, the data, and the goals of the analysis.

A scree plot is a graphical tool used to help decide how many principal components to retain.

In a scree plot, the x-axis shows the component number (1st, 2nd, 3rd, etc.), and the y-axis shows the proportion of variance explained (PVE) by each component.

The plot often starts high (with the first component explaining a large amount of variance), then drops off as you go to higher-numbered components.

Often, the scree plot shows a sharp drop in variance explained after the first few components, then levels off.
The "elbow" in the scree plot is the point where this drop occurs—the plot bends like an elbow.
The components before the "elbow" explain a sizable amount of variance and are typically retained. Components after the elbow explain much less variance and are often discarded.
For example, if the first two components explain a large proportion of variance, and the third and fourth add little, one might keep only the first two.

If the third principal component explains less than 10% of the variance, and the fourth explains less than half that, then those components add little to our understanding.
In such a case, the "elbow" appears after the second component, suggesting that two components are enough.

This scree plot method is ad hoc (informal and based on visual inspection, not a strict rule).
There is no universally accepted, objective criterion for how many principal components are "enough." What is enough depends on:

The specific dataset (how much structure is in the data, how quickly the variance explained drops off).
The area of application (for example, genetics, finance, image analysis, etc.).
The goals of the analysis (visualization, pattern discovery, noise reduction, etc.).

PCA is most often used for exploratory data analysis—looking for patterns, clusters, or interesting structure in the data without a target variable.
In practice, we:

Examine the first few principal components for interesting patterns.
If these components reveal structure, clusters, or trends, we may look at a few more.
If the first few components show no interesting structure, it's unlikely that later components will.

The Process is Iterative and Subjective

If you find interesting patterns in the first few components, you may look at additional components until nothing new is learned.
This process is subjective and depends on the analyst's goals and judgment.
 
In supervised analysis, we have an outcome variable (for example, in regression or classification).
When using PCA for supervised analysis, such as principal components regression (PCR), we can use objective criteria to select the number of components:

The number of principal components to use can be treated as a tuning parameter (just like the number of neighbors in k-NN, or the penalty parameter in ridge regression).
We can use methods like cross-validation to select the number that gives the best predictive performance on held-out data.


This makes the process of choosing the number of components more objective and reproducible.

The subjectivity in unsupervised PCA (no outcome variable) reflects the open-ended, exploratory nature of the analysis.
The objectivity in supervised PCA (with outcome variable) reflects the well-defined nature of prediction tasks, where the "best" number of components is the one that gives the best predictive accuracy as determined by a clear metric.


## Other uses for principal components

In Section 6.3.1, regression was performed not on the original variables (features) themselves, but on the principal component score vectors.

Each principal component score vector is a new variable created by projecting the data onto a principal component loading vector (a direction in the original variable space).
For a data set with n observations and p variables, the principal component scores form an $n \times p$ matrix (if all components are used), but you can select just the first $M$ components to get an $n \times M$ matrix.

Generalization to Other Statistical Methods


Principal Component Regression (PCR):

Instead of using all $p$ original variables as predictors in a regression model, you use only the scores from the first $M$ principal components as predictors.
This reduces dimensionality and can help avoid problems like multicollinearity and overfitting, especially when $p$ is large or when predictors are highly correlated.

Classification:

In classification problems (for example, deciding which category an observation belongs to), you can use the principal component scores as input features to your classifier (such as logistic regression, [[Data Science/Statistical Inference/Support Vector Machines/index|support vector machines]], [[Data Science/Statistical Inference/Tree-Based Methods/The Basics of Decision Trees|decision trees]], etc.).
This can help the classifier focus on the main structure in the data and ignore irrelevant details.



Clustering:

Clustering algorithms (like [[Data Science/Statistical Inference/Unsupervised learning/Clustering methods|k-means]]) can also be applied to the matrix of principal component scores instead of the original data.
By using just the principal component scores, you often reveal the true groupings in the data more clearly, since noise and irrelevant dimensions are reduced or removed.

Using the $n \times M$ Matrix

The $n \times M$ matrix is formed by keeping only the first $M$ principal component score vectors (columns), where $M$ is much smaller than $M \ll p$, the total number of original variables.

For example, if you start with 100 variables ($p = 100$) but most of the variation and structure in the data is explained by just 3 principal components ($M = 3$), you can reduce your data to an $n \times 3$ matrix.

This dimensionality reduction leads to more efficient and often more interpretable analysis.

Why This Leads to Less Noisy Results

In real-world data, not all variables contain useful information (signal). Many variables may be mostly noise or random variation.
PCA orders the principal components so that the first component explains the most variance, the second explains the next most, and so on.
Often, the signal (meaningful structure and patterns) in the data is captured by the first few principal components.

For example, in gene expression data, thousands of genes (variables) may be measured, but only a few combinations (principal components) capture most of the biological differences between samples.


The later principal components often capture only noise or minor details.
By using only the first $M$ principal components as features, you remove much of the noise, leading to more robust and reliable statistical analysis.

Start with your original data matrix (n observations, p variables).
Perform PCA to find the principal components.
Project your data onto the first M principal components to get an $n \times M$ matrix of scores.
Use this matrix as the input for regression, classification, clustering, or any other statistical method.
