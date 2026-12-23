---
title: "Unsupervised learning"
tags:
  - data-science
  - statistical-inference
source: index.rmd L1531-2532
---


Supervised learning with refer to statistical methods such as regression and classification. The goal of supervised learning to predict a response variable $Y$ using features $X_{1}, X_{2}, \ldots, X_{p}$. This chapter, however, focuses on unsupervised learning, where there is no response variable $Y$. Instead, the aim is to discover patterns or interesting structures within the features themselves. The chapter specifically covers two methods of unsupervised learning: principal components analysis (for visualizing or preprocessing data) and clustering (for finding unknown subgroups in the data).


## Challenges in unsupervised learning

Supervised learning is well-understood, with clear goals and established tools for evaluating performance, such as predicting a response variable and checking accuracy. In contrast, unsupervised learning is more challenging and subjective because there is no response variable, making it difficult to assess results or check the correctness of findings. Unsupervised learning is often used for exploratory data analysis, and its techniques are important in many fields, such as identifying subgroups in genetic data, grouping customers in online shopping, or personalizing search engine results.


## Principal Components Analysis (PCA)

Principal Components Analysis (PCA) is a method used to reduce a large set of correlated variables into a smaller set of representative variables (principal components) that explain most of the variability in the data. PCA identifies directions in the data with the most variation and creates new variables along those directions. It is an unsupervised technique, relying only on the features and not on any response variable. PCA is useful for data visualization, dimensionality reduction, and even filling in missing data, and is discussed here as a tool for exploring data without labeled outcomes.


### What are principal components?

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


### Another interpretation of Principle Components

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


### The Proportion of Variance Explained (PVE) in PCA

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


### Uniqueness of the Principal Components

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


### Deciding How Many Principal Components to Use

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


### Other uses for principal components

In Section 6.3.1, regression was performed not on the original variables (features) themselves, but on the principal component score vectors.

Each principal component score vector is a new variable created by projecting the data onto a principal component loading vector (a direction in the original variable space).
For a data set with n observations and p variables, the principal component scores form an $n \times p$ matrix (if all components are used), but you can select just the first $M$ components to get an $n \times M$ matrix.

Generalization to Other Statistical Methods


Principal Component Regression (PCR):

Instead of using all $p$ original variables as predictors in a regression model, you use only the scores from the first $M$ principal components as predictors.
This reduces dimensionality and can help avoid problems like multicollinearity and overfitting, especially when $p$ is large or when predictors are highly correlated.

Classification:

In classification problems (for example, deciding which category an observation belongs to), you can use the principal component scores as input features to your classifier (such as logistic regression, support vector machines, decision trees, etc.).
This can help the classifier focus on the main structure in the data and ignore irrelevant details.



Clustering:

Clustering algorithms (like k-means) can also be applied to the matrix of principal component scores instead of the original data.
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


## Clustering methods

Clustering is a group of techniques used to find subgroups (clusters) within a dataset by grouping together similar observations and separating dissimilar ones. The definition of "similar" or "different" is context-dependent and relies on domain knowledge. For example, in medical data, clustering can be used to find unknown subtypes of a disease by grouping tissue samples with similar measurements.
Clustering is an unsupervised learning problem, meaning there is no known outcome variable; the goal is to discover structure (clusters) in the data. In contrast, supervised learning tries to predict a known outcome. Both clustering and principal component analysis (PCA) simplify data, but PCA does so by reducing dimensionality and summarizing variance, while clustering finds homogeneous groups within the observations.
Clustering is widely used, including in marketing for "market segmentation," where the aim is to identify groups of people likely to respond similarly to marketing strategies.
There are many clustering methods, but two of the most common are:

K-means clustering: Partitions data into a pre-specified number of clusters.
Hierarchical clustering: Does not require the number of clusters to be specified in advance; it creates a tree-like diagram (dendrogram) that shows relationships among observations for all possible numbers of clusters.

Clustering can be done on observations or features, depending on the analysis goal. The rest of the chapter focuses on clustering observations based on their features.


### K-means clustering

K-means clustering is a widely used, conceptually simple, and effective algorithm for dividing a dataset into a set number ($K$) of distinct, non-overlapping groups called clusters. The key goal is to partition the data so that:

Each observation (data point) belongs to exactly one cluster.
Data points within the same cluster are as similar as possible to each other.
Data points in different clusters are as dissimilar as possible.

To use K-means, you must specify in advance the number of clusters ($K$) you want to find. The algorithm then automatically assigns each observation to one of these clusters.

**Notation and Cluster Assignment**

Suppose you have n observations (data points) and $p$ features (variables). You want to split the observations into $K$ clusters. Here's how we formalize this:

- Let $C_1, C_2, ..., C_K$ be the sets of indices for the $K$ clusters.

    - For example, if the 4th, 7th, and 10th observations belong to cluster 2, then $C_2 = \{4, 7, 10\}$.

- These sets must satisfy two important properties:
    1. Every observation must belong to at least one cluster:
    $$
        C_{1} \cup C_{2} \cup ... \cup C_{K} = \{1, 2, ..., n\}
    $$
    
    2. No observation belongs to more than one cluster (clusters do not overlap):
    $$
        C_k \cap C_{k'} = \emptyset \quad \text{for all } k \neq k'
    $$

**The Optimization Objective: Within-Cluster Variation**

The idea behind K-means is to find a clustering such that the observations within each cluster are as similar as possible. This is measured by within-cluster variation—a measure of how “spread out” the points in a cluster are.

For cluster $C_k$, the within-cluster variation is denoted $W(C_k)$.
The goal is to find a partition (assignment of points to clusters) that minimizes the total within-cluster variation across all $K$ clusters.

Mathematically, the objective is:
$$
\underset{C_1, ..., C_K}{\operatorname{minimize}} \left\{ \sum_{k=1}^K W(C_k) \right\}
$$
That is, find the partition of the data into K clusters such that the sum of the within-cluster variations is as small as possible.

How Do We Measure Within-Cluster Variation?
The most common way is to use the squared Euclidean distance between observations. For cluster $C_k$:
$$
W(C_k) = \frac{1}{|C_k|} \sum_{i, i' \in C_k} \sum_{j=1}^p (x_{ij} - x_{i'j})^2
$$

- $|C_k|$ is the number of observations in cluster $C_k$. \
- The double sum $\sum_{i, i' \in C_k}$ sums over every possible pair of observations in the cluster. \
- For each pair, we sum the squared differences across all features ($p$). \
- This computes the average squared distance between every pair of observations within cluster C$C_k$.

Combining this with the original objective gives:
$$
\underset{C_1, ..., C_K}{\operatorname{minimize}} \left\{ \sum_{k=1}^{K} \frac{1}{|C_k|} \sum_{i, i' \in C_k} \sum_{j=1}^p (x_{ij} - x_{i'j})^2 \right\}
$$

**Why is This Problem Hard?**

For $n$ observations and $K$ clusters, there are $K^n$ possible ways to assign each point to a cluster. This number grows astronomically with even moderate $n$ and $K$.
Therefore, it is infeasible to check every possible assignment to find the absolute best (global optimum).

The K-means Algorithm: A Practical (Local) Solution
Despite the complexity, a simple iterative algorithm can be used to find a local optimum, which is often good enough in practice. This is the classic K-means algorithm:


Algorithm Steps

1. Initialization:

    - Randomly assign each observation to one of the K clusters (so each gets a temporary cluster label).

2. Iterate until assignments stop changing: a) For each cluster, compute the centroid (mean) of all observations assigned to that cluster. The centroid is a vector of length $p$, with each element being the average value for that feature in the cluster. b) Reassign each observation to the cluster whose centroid is closest (using Euclidean distance).
    - Repeat steps 2a and 2b until the cluster assignments no longer change (convergence).

**Why Does This Work?**

- At each iteration, the within-cluster variation (the objective) always decreases or stays the same; it never increases. 
- This is because:
    - The centroids are calculated to minimize the total squared distance for the current assignments.
     - Reassigning observations to the nearest centroid can only decrease the total distance.
- The process stops at a local optimum: a set of assignments where moving a single observation to a different cluster would not decrease the objective further.

**Important Note: Local Optima**

- The result depends on the initial random assignment. Running the algorithm multiple times with different initializations and choosing the best result (lowest total within-cluster variation) is standard practice.

**The algorithm is demonstrated in the figures:**

Figure 12.7: Shows how the same data can be clustered into 2, 3, or 4 clusters, with each observation colored according to its cluster assignment.
Figure 12.8: Shows the progression of the K-means algorithm on a toy example. It illustrates:

- Initial random assignments,
- Calculation of initial centroids,
- Iterative reassignments and centroid updates,
- Final clustering after convergence.

**Selecting the Number of Clusters K**
To use K-means, you must decide in advance how many clusters you expect in the data. This is a nontrivial problem and is addressed later in the text.


**Mathematical Details**
- The within-cluster variation can also be rewritten for computational convenience:

$$
\frac{1}{|C_k|} \sum_{i, i' \in C_k} \sum_{j=1}^p (x_{ij} - x_{i'j})^2 = 2 \sum_{i \in C_k} \sum_{j=1}^p (x_{ij} - \bar{x}_{kj})^2
$$

- Here, $\bar{x}_{kj}$ is the mean of feature $j$ in cluster $k$.
- This identity shows why updating the centroids and reassigning points always decreases the objective.



### Hierarchial clustering

Hierarchical clustering is an alternative to K-means clustering that does not require specifying the number of clusters in advance. Instead, it builds a tree-like structure called a dendrogram to represent how observations are grouped together at different levels of similarity. This approach has the advantage of providing a visual, flexible representation of the data's clustering structure. The section focuses on bottom-up (agglomerative) hierarchical clustering, which is the most common type, where clusters are formed by progressively merging the closest pairs of observations or groups.


#### Interpreting a dendrogram

Building and Interpreting a Dendrogram
The Structure of a Dendrogram

- A dendrogram is a tree-like diagram commonly used to visualize the results of hierarchical clustering. \
    - It is usually drawn "upside down"—the leaves (the bottom ends) represent individual observations, and as you move up the tree, branches join together, combining observations and clusters. \
- The process of building a dendrogram starts with each observation as its own separate cluster (the leaves). \
    - Clusters are then merged together step by step according to some similarity or distance measure, until all observations are combined into one single cluster (the trunk).

**How to Read a Dendrogram**

- In the dendrogram, each leaf corresponds to one observation. \
- Branches form when two leaves (or clusters) are joined together—this represents the merging of two similar observations or groups. \
- As you move up the tree, clusters previously formed at lower levels merge into larger clusters. \
   - The lower a fusion occurs (closer to the bottom), the more similar those observations or clusters are. \
   - The higher a fusion occurs (closer to the top), the less similar the merged clusters are. \
- The vertical axis of the dendrogram reflects the distance or dissimilarity at which clusters are joined. \
    - For any two observations, you can trace up the tree to the point where they first join; the height of this connection is a measure of their dissimilarity.

**Common Misinterpretations**

The horizontal axis (left-to-right order) of the dendrogram is arbitrary and can be rearranged at each fusion point without changing the meaning of the tree.

For n observations, there are $2^{n-1}$ possible orderings.
Observations close together horizontally are not necessarily more similar than those far apart unless their branches are directly joined at a low height.


Two observations might be plotted next to each other (horizontally) but actually become part of the same cluster only at a high level (meaning they are not particularly similar). The correct way to assess similarity is by looking at the vertical position where their branches first merge.

**Identifying Clusters: Cutting the Dendrogram**

- To decide how many clusters to extract from a dendrogram, you make a horizontal cut across the tree at a chosen height. \
    - Every branch below the cut line is considered a separate cluster. \
    - The number of clusters equals the number of branches intersected by the cut.


**The height of the cut determines the granularity:**
- A high cut yields fewer, larger clusters. \
- A low cut yields more, smaller clusters. \
- Cutting at height zero gives every observation its own cluster.

This approach is flexible: you can extract any number of clusters from a single dendrogram, unlike K-means, which requires a fixed $K$.

**The Nature and Limitations of Hierarchical Clustering**

- The term hierarchical refers to the fact that clusters at a lower cut (more clusters) are always fully contained within clusters at a higher cut (fewer clusters). This is called “nested structure.”
- In some real-world cases, this assumption of nested clusters does not fit the actual data structure. \
    - The best split into two clusters might be by gender (men vs. women). \
    - The best split into three clusters might be by nationality (American, Japanese, French). \
    - These groupings are not nested: the three-way split does not arise from further splitting either of the two gender groups.

- As a result, hierarchical clustering can sometimes perform worse than K-means (which does not assume nested clusters), yielding less accurate or meaningful groups for a given number of clusters.


- Interpreting a dendrogram requires focusing on vertical fusion heights to assess similarity, not horizontal proximity. \
- The dendrogram's flexibility allows you to select any number of clusters after clustering has been performed. \
- However, the hierarchical nature (nesting) of clusters may not always reflect the true structure in the data, and in such cases, hierarchical clustering can be less accurate than other methods.


#### The Hierarchial Clustering Algorithm

The Goal: Building a Dendrogram

The end product of hierarchical clustering is a dendrogram, a tree diagram that shows how observations or clusters are combined in a sequence of steps until all are joined together. The dendrogram provides a visual summary of the nested grouping structure found in the data, allowing you to see at a glance which observations are most similar and how clusters merge.

Step 1: Measuring Dissimilarity Between Observations

The process begins by defining a dissimilarity measure between every pair of observations (data points).

The most common dissimilarity measure is Euclidean distance—the straight-line distance between two points in feature space.
More generally, any appropriate distance or dissimilarity metric can be used, and the choice may depend on the context or data type.

Step 2: Initial Clusters

At the start (the bottom of the dendrogram), each observation is treated as its own cluster.

For $n$ observations, there are initially $n$ clusters, each containing just one data point.
For example, if you have 9 data points, you begin with clusters $\{1\}, \{2\}, ..., \{9\}$.

Step 3: Iterative Merging (Fusing) of Clusters

The algorithm proceeds iteratively: at each step, it finds the two clusters that are most similar (i.e., that have the smallest dissimilarity between them) and merges them into a single cluster.

After the first merge, there are $n-1$ clusters.
After the second, $n-2$, and so on, until finally all observations are merged into one cluster at the top of the dendrogram.

Step 4: Recalculating Dissimilarities Between Clusters

After each merge, you now have clusters that could contain more than one observation.
You must define how to compute the dissimilarity between two clusters, not just between two single points.

This is not obvious: there are many possible ways to do this.


The process of extending the concept of dissimilarity between pairs of points to groups of points is called the notion of linkage.

Linkage Methods: How to Measure Dissimilarity Between Clusters

The linkage method specifies how to calculate the distance between two groups of observations (clusters).
The four most common types of linkage are:
- Complete linkage: The maximum distance between any pair of observations, one from each cluster. This tends to produce compact, spherical clusters since a cluster will only merge with another if all its members are sufficiently close to all members of the other cluster. \
- Single linkage: The minimum distance between any pair of observations, one from each cluster. This can lead to long, "trailing" clusters because clusters can be joined by single points that are close, even if the rest of the cluster is far away. \ 
- Average linkage: The average distance between all pairs of observations, one from each cluster. This is a compromise between single and complete linkage. \
- Centroid linkage: The distance between the centroids (means) of the two clusters. This can result in a phenomenon called "inversion," where the height at which two clusters are merged is less than the height of earlier merges, which can make interpretation difficult.

1. Start: Compute all pairwise dissimilarities for the $n$ observations (for n points, there are $n(n-1)/2$ pairs). Each observation is its own cluster.
Iterate: 
2. For $i = n, n-1, ..., 2$: \
    - (a) Find the two clusters with the smallest inter-cluster dissimilarity (according to the chosen linkage method) and fuse them. Record the height of the fusion in the dendrogram. \
    - (b) Recompute the pairwise dissimilarities among the new set of clusters. \
- Repeat this process until all points are merged into a single cluster.

**Important Notes and Implications**

The linkage method chosen has a significant effect on the resulting dendrogram and the structure of the clusters found.

- Complete and average linkage methods are generally preferred because they tend to produce more balanced, interpretable cluster trees. \
- Single linkage can produce "chained" clusters that are not compact. \
- Centroid linkage, used mostly in specialized contexts like genomics, can produce confusing inversions. \
- The final dendrogram depends not only on the linkage method, but also on the original measure of dissimilarity (e.g., Euclidean distance).

Repeat this process until all points are merged into a single cluster.


#### Choice of Dissimilarity Measure

Euclidean Distance as Dissimilarity

In most clustering examples so far, Euclidean distance has been used as the dissimilarity measure.

For two observations (data points), their Euclidean distance is the square root of the sum of squared differences across all variables/features. Mathematically, for points $x$ and $y$ with $p$ features, 
$d(x, y) = \sqrt{\sum_{j=1}^p (x_j - y_j)^2}$

This measure is intuitive for geometric data: points close together in space are considered similar.

Alternative: Correlation-Based Distance

Sometimes, other measures are more appropriate. For example, correlation-based distance considers two observations similar if their profiles (across features) are highly correlated, even if their values are far apart in Euclidean terms.

This is an unusual use of correlation: typically, correlation measures the relationship between two variables (columns), but here it is used between two observations (rows).
Correlation-based distance focuses on the shape or pattern of the observations, not their overall magnitude.
For instance, if two shoppers both buy the same items in the same proportions (even if one buys 100x more than the other), they will have a high correlation and thus a small correlation-based distance.

The Critical Impact of the Dissimilarity Measure

The choice of dissimilarity measure is crucial because it fundamentally determines how clusters are formed.

Different measures can yield very different dendrograms (see Figure 12.14 for how linkage method affects cluster shapes).
The best choice depends on the data and the purpose of clustering.

Illustration with Figure 12.15

This figure shows three observations (e.g., shoppers) measured on 20 variables (e.g., items).

Observations 1 and 3 have similar values for each variable, so their Euclidean distance is small, but they are weakly correlated (the shapes of their profiles differ), so correlation-based distance is large between them.
Observations 1 and 2 have different values for each variable, so their Euclidean distance is large, but the shape of their profiles is similar (e.g., both buy the same items in the same proportions, just at different scales), so correlation-based distance is small.

The Role of Scaling Variables Before Clustering
Why Scaling Matters

Variables may have different units or different variances.

Example: In online shopping data, socks might be purchased much more often than computers.
Without scaling, variables with larger magnitude or variance will dominate the dissimilarity calculation, overshadowing variables that are less frequent or have smaller numerical values.

What Happens If We Don't Scale?

The clustering may reflect mainly the variable(s) with the largest values or most frequent purchases.

In Figure 12.16 (left), clustering based on raw purchase counts means that differences in sock purchases dominate the dissimilarity, and computer purchases have little effect.
This could be undesirable if the retailer cares about both product categories equally, or more about computers.

Scaling to Standard Deviation One

By scaling each variable to have mean zero and standard deviation one (often called z-score normalization), every variable contributes equally to the dissimilarity calculation.

In Figure 12.16 (center), after scaling, both socks and computers affect the clustering similarly.
This prevents high-frequency (or high-magnitude) variables from dominating.

Scaling for Different Units

If variables are measured in different units (e.g., centimeters vs. kilometers, or number of items vs. dollars spent), scaling is essential to make their contributions comparable.

In Figure 12.16 (right), clustering on the basis of dollars spent means computer purchases (being more expensive) now dominate the dissimilarity.

Choosing the Best Approach

The decision to scale or not, and which dissimilarity measure to use, depends on the scientific context and the specific goals of the analysis.

What do you mean by "similar" in your context?
Are you interested in grouping by overall activity, by preference profiles, or by some other criterion?


These choices are just as important for K-means clustering as for hierarchical clustering.

Euclidean distance measures absolute differences in values; it is affected by scaling and magnitude.
Correlation-based distance measures similarity in patterns or shapes of variable profiles, ignoring overall size.
Scaling variables (to standard deviation one) can ensure all variables contribute equally, preventing highly variable features from dominating the results.
The combination of the dissimilarity measure and scaling decisions fundamentally determines the clusters you find and their interpretability.



### Practical Issues in Clustering

Practical Issues in Clustering: Why Small Decisions Matter
Clustering is a powerful tool in unsupervised learning, meaning it is used when we do not have any outcome variables or labels for our data. It helps us find groups or structure in the data that might not be obvious. However, successfully applying clustering methods is not as simple as running an algorithm—there are many practical considerations and choices that must be made along the way. Each of these choices can dramatically affect the results you get, and therefore, the conclusions you draw from your analysis.
Key Decisions Before and During Clustering
1. Standardization or Scaling of Variables

Why consider scaling?
The measurements for different features (variables) in your dataset might not be on the same scale or might vary in their units or ranges. For example, height could be measured in centimeters (ranging from 150-200), while weight could be in kilograms (ranging from 40-120). If you do not standardize (scale) the variables, features with larger numerical ranges will dominate the calculation of distances (dissimilarities), and thus, the clustering results.
Typical approach:
Standardizing each variable so that it has mean zero and standard deviation one, which puts all features on an equal footing, is a common practice. This is especially important for distance-based clustering methods like K-means and hierarchical clustering.

2. Decisions Specific to Hierarchical Clustering

Choice of Dissimilarity Measure:
You must decide how to quantify how “different” or “far apart” two observations are. Common choices are Euclidean distance, Manhattan distance, or even correlation-based distances. The chosen measure affects which observations are considered similar and therefore grouped together.
Choice of Linkage Type:
When clusters contain more than one observation, you must decide how to define the distance between two clusters. Do you use the shortest distance between any pair (single linkage), the farthest distance (complete linkage), the average distance (average linkage), or the distance between cluster means (centroid linkage)? Each choice can produce vastly different dendrograms and clustering structures.
Choosing Where to Cut the Dendrogram:
Once the dendrogram is built, you must decide at what height to cut across the tree to form clusters. Cutting at different heights changes the number of clusters you get and how the data are grouped.

3. Decisions Specific to K-Means Clustering

Choosing the Number of Clusters (K):
K-means requires the analyst to specify the number of clusters in advance. There is no universally correct value for K, and the clustering outcome can change dramatically with different choices. Analysts often try different values and evaluate the results using domain knowledge or quantitative criteria (such as the elbow method or silhouette score).


The Impact of These Decisions
Every one of these decisions can substantially affect the final clustering results. For example:

Failing to scale variables may cause clusters to reflect only the features with the largest values, ignoring potentially important structure in the other features.
Using different linkage methods may produce clusters of very different shapes and sizes.
Choosing the dissimilarity measure can mean the difference between grouping data by overall magnitude vs. by pattern.
Picking different cut points in a dendrogram changes the number and composition of clusters.
Selecting different values of K in K-means may reveal or obscure natural groupings in the data.

There is usually no single “correct” answer in clustering. The right choice depends on the data, the context, and the purpose of the analysis. In practice, analysts often try several different approaches, compare the results, and choose the solution that is most interpretable or useful for the application at hand. Any clustering that reveals interesting, valid structure in the data is worth considering.


#### Small Decisions with Big Consequences

Clustering Always Produces Clusters

Whenever we apply a clustering algorithm—whether K-means, hierarchical, or any other method—to a dataset, the algorithm will always produce some grouping of the data into clusters.

This is true even if there is no real, meaningful structure or subgroups present in the data.
The clustering algorithm will partition or group the points according to its rules, regardless of whether those groups correspond to any real pattern in the underlying data.



The Central Question: Are the Clusters Real or Just Noise?

The key issue we face after running a clustering algorithm is:
Do the clusters we found represent real, meaningful subgroups in the data, or are they merely artifacts created by the algorithm as it tries to organize random fluctuations (noise) in the dataset?

In other words, if there were truly no structure in the data, the algorithm would still force the observations into clusters. How do we know if the clusters we see have any statistical or scientific validity?



The Challenge of Replicability

A natural way to test the validity of clusters is to ask:
If we collected a new, independent sample of data from the same population, would we find the same clusters?

If the clustering structure is real, it should appear again in new data.
If it was just a consequence of random noise, the clusters in the new dataset are likely to be completely different.
However, in practice, obtaining truly independent data can be difficult or expensive, and subtle differences in data collection or preprocessing can lead to different results.



Statistical Evaluation: p-values for Clusters

To address this, researchers have developed various statistical techniques to assign a p-value to a cluster.

A p-value in this context is a measure of how likely it is to see a cluster of a given strength or tightness purely by chance, under some null model where there are no real clusters.
If the p-value is very small, it suggests that the observed cluster is unlikely to have occurred by chance, and therefore may represent a real subgroup.
These methods might involve:

Randomly shuffling or permuting the data and repeating the clustering to see how often similar clusters appear by chance.
Creating synthetic datasets from a null distribution (with no cluster structure) and comparing the clustering results.
Bootstrapping (resampling with replacement from the data) to assess the stability of clusters.


The goal is to provide a statistical measure of confidence or evidence for the existence of each cluster.



Lack of Consensus on Best Practices

Despite the development of many such statistical validation techniques, there is no general agreement among statisticians and data scientists on a single best method for cluster validation.

Different methods may have different assumptions, may be appropriate for different kinds of data or clustering algorithms, and may yield different answers.
The field is still evolving, and the best approach may depend on the specific context, the data structure, and the goals of the analysis.
Therefore, cluster validation remains a challenging and active area of research.



Further Reading

For more detailed discussion and technical explanation of these methods, the text refers to ESL (presumably "The Elements of Statistical Learning"), where more advanced or alternative approaches to cluster validation are discussed.


#### Validating the Clusters Obtained

Clustering Always Produces Clusters

Whenever we apply a clustering algorithm—whether K-means, hierarchical, or any other method—to a dataset, the algorithm will always produce some grouping of the data into clusters.

This is true even if there is no real, meaningful structure or subgroups present in the data.
The clustering algorithm will partition or group the points according to its rules, regardless of whether those groups correspond to any real pattern in the underlying data.



The Central Question: Are the Clusters Real or Just Noise?

The key issue we face after running a clustering algorithm is:
Do the clusters we found represent real, meaningful subgroups in the data, or are they merely artifacts created by the algorithm as it tries to organize random fluctuations (noise) in the dataset?

In other words, if there were truly no structure in the data, the algorithm would still force the observations into clusters. How do we know if the clusters we see have any statistical or scientific validity?



The Challenge of Replicability

A natural way to test the validity of clusters is to ask:
If we collected a new, independent sample of data from the same population, would we find the same clusters?

If the clustering structure is real, it should appear again in new data.
If it was just a consequence of random noise, the clusters in the new dataset are likely to be completely different.
However, in practice, obtaining truly independent data can be difficult or expensive, and subtle differences in data collection or preprocessing can lead to different results.



Statistical Evaluation: p-values for Clusters

To address this, researchers have developed various statistical techniques to assign a p-value to a cluster.

A p-value in this context is a measure of how likely it is to see a cluster of a given strength or tightness purely by chance, under some null model where there are no real clusters.
If the p-value is very small, it suggests that the observed cluster is unlikely to have occurred by chance, and therefore may represent a real subgroup.
These methods might involve:

Randomly shuffling or permuting the data and repeating the clustering to see how often similar clusters appear by chance.
Creating synthetic datasets from a null distribution (with no cluster structure) and comparing the clustering results.
Bootstrapping (resampling with replacement from the data) to assess the stability of clusters.


The goal is to provide a statistical measure of confidence or evidence for the existence of each cluster.



Lack of Consensus on Best Practices

Despite the development of many such statistical validation techniques, there is no general agreement among statisticians and data scientists on a single best method for cluster validation.

Different methods may have different assumptions, may be appropriate for different kinds of data or clustering algorithms, and may yield different answers.
The field is still evolving, and the best approach may depend on the specific context, the data structure, and the goals of the analysis.
Therefore, cluster validation remains a challenging and active area of research.



Further Reading

For more detailed discussion and technical explanation of these methods, the text refers to ESL (presumably "The Elements of Statistical Learning"), where more advanced or alternative approaches to cluster validation are discussed.


#### Other Considerations in Clustering

Forced Assignment of Every Observation

Both K-means and hierarchical clustering algorithms are designed to assign every observation in your data set to a cluster, with no exceptions. This means that, no matter how unusual or dissimilar an observation is compared to the rest, it will still be grouped into one of the clusters.

In practice, this can be problematic when the data contain outliers—observations that are very different from the rest of the data, or even from each other.



Example: Outliers Among Clusters

Imagine a scenario where most observations naturally form a small number of genuine, meaningful subgroups (clusters).

For example, suppose you have a dataset of 100 points, with 95 of them forming three clear clusters, and the remaining 5 points being scattered far from these clusters and from each other.


Standard clustering algorithms like K-means or hierarchical clustering will still assign these 5 outliers to one of the existing clusters, because they have no mechanism for leaving observations unassigned.

This forced assignment can “pull” the clusters in unnatural directions, distorting the centroid (mean) or boundaries of the clusters, and making the resulting groups less meaningful or interpretable.
The presence of even a few such outliers can have a disproportionate effect on the cluster assignments of all the other points.



Outlier Accommodation: Mixture Models

Mixture models provide an alternative approach to clustering that can better handle outliers.

Rather than forcing each observation into a single cluster, mixture models assign probabilities to each observation for belonging to each cluster. This is called soft clustering.
For example, a point might have a 95% probability of belonging to cluster 1, a 4% probability for cluster 2, and a 1% probability for cluster 3.
Crucially, mixture models can accommodate outliers by assigning them low probability to every cluster, rather than forcing them into a group where they do not fit.
This approach is more flexible and can yield more accurate, meaningful clusters in the presence of outliers or “noise” points.
Mixture models are a generalization of K-means and are especially useful in more complex or noisy datasets. More details are available in specialized texts like ESL (“The Elements of Statistical Learning”).




Sensitivity of Clustering Results to Data Perturbations
Lack of Robustness

Another important issue is that clustering methods, including K-means and hierarchical clustering, are often not robust to small changes in the dataset.

In other words, small perturbations—such as removing a few observations at random, or making small changes to the data—can have a large effect on the resulting clusters.
This lack of robustness can make it difficult to interpret cluster assignments as truly reflecting stable, underlying structure.



Illustration of Instability

Suppose you have n observations and cluster them using your chosen algorithm.
Now, imagine you randomly remove a few of the n observations (say, 10% of the data), and then cluster the remaining observations again using the same method.
You might expect that the clusters you obtain in the second analysis would be similar to those from the first analysis, especially for the observations that were present in both runs.

However, in practice, it is often observed that the two sets of clusters can be quite different—the assignments may change, the shapes and boundaries of clusters may shift, or the number of clusters may even change.
This instability can undermine confidence in the clustering results and suggests that the clusters found may not be robust representations of real structure in the data.



Implications

These issues highlight that clustering is not a foolproof or universally reliable process.

The presence of outliers, the forced assignment of every point, and the sensitivity to small changes all mean that clustering results should be interpreted with caution.
Analysts should consider running clustering multiple times on different subsets of the data, or using methods (such as mixture models or robust clustering algorithms) that can better handle outliers and instability.
It is also crucial to validate clusters using external knowledge or statistical techniques, rather than relying solely on the output of a single clustering run.





#### A Tempered Approach to Interpreting the Results of Clustering

The Value and Limitations of Clustering

Clustering is a powerful tool for exploring structure in unlabeled (unsupervised) data, and can reveal natural groupings that are not immediately obvious.
However, as described in earlier sections, clustering is not a foolproof process. There are several pitfalls and sources of uncertainty that must be kept in mind to avoid misinterpretation.


The Role of User Decisions in Clustering Results

Small choices can have big consequences.
The outcome of a clustering analysis depends heavily on a series of seemingly minor decisions made by the analyst. These include:

How variables are scaled or standardized (for example, whether features are put on the same scale or left in their original units).
The choice of distance or dissimilarity measure (such as Euclidean distance, correlation-based distance, or others).
The type of linkage used in hierarchical clustering (single, complete, average, centroid, etc.).
The number of clusters to extract (in methods like K-means).


Each of these choices can dramatically change which clusters are found, how the clusters are shaped, and even how many clusters are detected.


Sensitivity Analysis: Trying Different Parameters

Because clustering results are so dependent on analyst choices, it is recommended that clustering be performed multiple times, using different parameter settings.

For example, try clustering the data with and without variable standardization, using different linkage methods, or trying different distance metrics.
After running these analyses, compare the results to see which patterns are robust (i.e., consistently appear across many choices) and which are not.
Patterns that emerge consistently are more likely to reflect real structure in the data, while patterns that change with small parameter tweaks may be artifacts.




Testing Robustness: Subsets and Perturbations

Clustering algorithms are known to be non-robust: small changes in the data, or in the clustering parameters, can lead to big changes in the results.

To assess robustness, it is advised to cluster multiple random subsets of the data, or to repeat clustering after removing or perturbing some observations.
This helps identify which clusters are stable and which are highly sensitive to the particular data points included.
Robust clusters—those that persist across many random subsamples—are more likely to be meaningful.




Responsible Reporting and Interpretation

The results of any clustering analysis should be reported with caution.

Clustering output should never be interpreted as representing the absolute or final truth about the underlying structure of a dataset.
The clusters identified are always a function of the data, the algorithm, and the choices made by the analyst, and can change with new data or different parameter settings.
Therefore, clustering results should be viewed as exploratory: they are valuable for generating hypotheses, guiding further investigation, or suggesting possible groupings for future study.




Scientific Process: Clustering as a Hypothesis Generator

The most appropriate role for clustering in scientific research is as a starting point for developing scientific hypotheses.

Once clusters are found, they should be tested, validated, and explored using independent data whenever possible.
Follow-up studies should check if the same clusters are found in new data, or if the clusters are associated with meaningful differences in outcomes or other variables.




Summary of the Approach

Perform clustering with various choices of standardization, distance measure, and linkage type.
Cluster on subsets of the data to test robustness.
Look for consistent, stable patterns across analyses.
Report findings as exploratory and conditional, not as final or absolute truths.
Use clustering outcomes to guide further hypothesis development and validation, ideally with independent datasets.
