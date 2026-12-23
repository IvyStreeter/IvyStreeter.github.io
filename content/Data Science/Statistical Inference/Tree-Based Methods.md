---
title: "Tree-Based Methods"
tags:
  - data-science
  - statistical-inference
source: index.rmd L551-1530
---


This chapter introduces tree-based methods for regression and classification, which work by *straifying* or *segmenting* (i.e. dividing) the predictor space into simple regions using splitting rules that form a decision tree. These methods are easy to interpret, but usually less accurate than other supervised learning techniques. To improve accuracy, thiz chapter also covers advanced methods like bagging, random forests, boosting, and Bayesian additive regression trees, which combine many trees to enhance predictions, though this comes with some loss of interpretability.


## The Basics of Decision Trees

Decision Trees are applicabile to both Regression and Classification problems.


### Regression Trees

Decision trees are a class of predictive modeling algorithms that partitions the predictor space (the set of all possible values of the input variables) into distinct and non-overlapping regions, using a sequence of decision rules based on the values of the input variables.

Each rule is based on the value of one input variable, and each split divides the data into two branches according to whether the rule is true or false.

In regression, the goal is to predict a numerical (continuous) response variable. The decision tree algorithm recursively splits the predictor space into regions by finding the value and variable that best separates the data to minimize prediction error. At each split (internal node), the data is divided based on whether the value of a particular predictor variable is less than or greater than/equal to a threshold. We can also use decision trees for predition.


### Prediction via Strartification of the Feature Space

To make a prediction for a new observation (player), you start at the top of the tree and follow the path dictated by the player's values for each predictor. Each internal node represents a decision rule, and each leaf represents the predicted value for the response variable, which is the average of the training responses in that region.

Decision trees segment the predictor space using sequential binary splits based on variable thresholds.
At each internal node, the left branch corresponds to observations where the splitting condition is true  and the right branch corresponds to the opposite. Each terminal node (leaf) holds the mean response for all training points that fall in that region.

**Data Preprocessing**

- Missing Data: Before fitting the model, any missing  information are removed from the dataset. This is necessary because regression methods require a complete set of predictor and response values.

- Log Transformation: The variable is log-transformed (i.e., replaced by its natural logarithm) so that its distribution is closer to normal (bell-shaped). This is a common step in regression analysis when the response variable is skewed or has outliers, because it can make modeling and interpretation more stable and meaningful.

**Prediction via Stratification of the Feature Space**

Builing a regression tree for prediction occurs in a two-step process.

Step 1: Dividing the Predictor Space

- The goal is to divide the predictor space—meaning the set of all possible combinations of the input variables $X_1, X_2, \ldots, X_p$—into $J$ distinct, non-overlapping regions $R_1, R_2, \ldots, R_J$.

- Each region is like a box in the multi-dimensional space defined by the features.


Step 2: Making Predictions

- For each region $R_j$, all observations that fall inside it (i.e., all data points whose feature values meet the region's conditions) are assigned the same prediction.

- This prediction is the average (mean) of the response variable ($y$) for all training observations in $R_j$.

- If a new observation falls into region $R_2$, its predicted value is just the mean of the response values for all training data points in $R_2$.

**How are regions constructed?**

In theory, the regions could be of any shape or size; they don't have to be boxes or rectangles. In practice, we restrict ourselves to “boxes” (high-dimensional rectangles) because they are easier to interpret and computationally feasible. Ultimately, the goal is to minimize the Residual Sum of Squares (RSS).

- The ideal partition is the one that minimizes the total sum of squared differences between the observed responses and the mean response in each region:

$$
    \sum_{j=1}^J \sum_{i \in R_j} (y_i - \hat{y}_{R_j})^2
$$

- $y_i$ is the actual value for observation $i$
- $\hat{y}_{R_j}$ is the average response for region $R_j$

This is called the residual sum of squares (RSS) and is a measure of how well the regions fit the data.

**Why Not Try All Possibilities?**

Trying every possible way to divide the predictor space into $J$ regions would require checking an enormous number of combinations, which is computationally impossible for all but the very smallest datasets.

**The Greedy, Top-Down Approach (aka Recursive Binary Splitting)**

To approach via "Top-Down", we start with the entire dataset considered as one region. At each step, we look for the single best way to split one region into two new regions, according to a simple decision rule.

To approach "Greedy" means that at each step, we make the locally optimal choice: we pick the split that gives the greatest immediate reduction in RSS, without considering how this split will affect future splits. This means we do not look ahead or try to optimize the tree globally; we only optimize at the current step.

**Recursive Binary Splitting Step-by-Step Process**

For each feature $X_j$ and for each possible value $s$ that feature can take:

1. Divide the observations into two regions: \ 

$$
  R_1(j, s) = \{X \mid X_j < s\}
$$

$$
  R_2(j, s) = \{X \mid X_j \geq s\}
$$

2. For each region, calculate the mean of the response for training observations inside that region. \
3. Compute the sum of squared differences from the mean (RSS) for both regions. \
4. Find the feature $j$ and split point $s$ that result in the smallest total RSS. \
- This is the greedy and considered the best split. \
5. Once the split is made on the data into two regions, repeat this recursively: \
- For each existing region, find the best new split (best feature and best cutpoint) that further reduces the RSS within that region.
- At each stage, only one region is split at a time (not all at once). This recursive splitting continues, region by region, always choosing the locally best split at each step. The stopping criterion to stop occurs when a region reaches some minimal size (e.g., no region has fewer than five observations), or another condition is met (such as a minimum reduction in RSS).
6. Once the regions $R_1, R_2, \ldots, R_J$ have been created, the tree is complete. To make a prediction for a new observation, find which region it falls into (by following the tree's decision rules) and assign it the mean response value of that region, computed from the training data.

**Limitations to Regression Decision Tree**

The tree presented is likely an over-simplification of the real, potentially complex, relationship among predictors. It does not capture interactions or nuances beyond the splits used.

**Advantages to Regression Decision Tree**

- They are easy to interpret from the path from the root to any leaf and can be described in plain language. Graphical representation makes it clear how predictions are made and which features matter most in different regions. \
- Compared to other regression models (such as linear regression, polynomial regression, or more flexible models) may fit the data more closely, but are often harder to interpret than a simple tree. \ 


#### Pruning

The process described above may produce good predictions, but is likely to overfit the data. This is where we can introduce tree pruning to balance the fit and complexity.

The overfitting occurs because as we continue to split on the training data, the tree will typically make very accurate predictions on the training set (“training error” is low), but it will likely perform poorly on new, unseen data (high “test error”) because it has captured too much of the idiosyncratic noise in the training data—a phenomenon known as overfitting.

There is a trade-off between complexity and generalization. A smaller tree (with fewer splits and larger regions) generally has: 

- Lower variance: Its predictions are less sensitive to small changes in the training data, so its test error is often lower.\ 
- Greater interpretability: It's easier to visualize and understand. \
- Slightly higher bias: It may be less accurate on the training data because it doesn't fit all the fine details.

Therefore, the goal is to find a tree size (number of splits/leaves) that best balances good generalization (low test error) with simplicity and interpretability.


**Naive Stopping Strategy**

One naive strategy is to stop growing the tree once the reduction in RSS at each split falls below a threshold (i.e., only split if the improvement is "large enough"). This can prevent overfitting by not making splits that don't help much. The limitation from this approach can be shortsighted. Sometimes, an early split may not seem helpful (little reduction in RSS), but necessary to enable a later, very helpful split. If we don't allow the early split, we may miss important structure in the data.

**Grow Large, Then Prune Strategy**

The preferred approach is to grow a large tree first, allowing many splits, even those that seem only marginally useful. Once the large tree ($T_0$​) is built, we then prune it back, removing splits and branches to produce a series of smaller subtrees. Each subtree is defined by a subset of the splits of the original large tree. The goal is to find the subtree that gives the best performance on new data, i.e., the lowest test error rate.

The subtree selection, aka, the pruning process starts with an estimate of how well it will predict on new, unseen data. This is done by using methods such as cross-validation or a validation set to measure the prediction error on data not used to build the tree. There are challengees when the tree is enormous, as there are an enormous number of possible subtrees, so it's not feasible to check them all. 

To efficiently search for good subtrees, we use a procedure called cost complexity pruning (also known as weakest link pruning). Rather than examining every possible subtree, we consider a sequence of subtrees defined by a tuning parameter $\alpha$.

For each value of $\alpha$, we define a measure: \

$$
        \sum_{m=1}^{|T|} \sum_{i: x_i \in R_m} (y_i - \hat{y}_{R_m})^2 + \alpha |T|
$$

- The first term is the total RSS (fit to the training data). \ 
- The second term penalizes large trees ($|T|$ is the number of terminal nodes in the tree), with the strength of the penalty determined by $\alpha$.
- When $\alpha = 0$, we get the fully grown tree (no penalty for complexity).
- As $\alpha$ increases, the penalty for extra leaves grows, so optimal trees become smaller and simpler.

As you increase $\alpha$ from zero, branches are pruned from the fully grown tree in a nested, predictable fashion, so that for each $\alpha$, there's a single best subtree. The process yields a sequence of trees, ranging from the largest (unpruned) tree to the smallest (just a root node).

To pick the optimal value of $\alpha$, and hence the best subtree, we use K-fold cross-validation:

1. Split the data into $K$ roughly equal parts (“folds”). \
2. For each fold: \
    - Grow a large tree and prune it using the remaining $K-1$ folds. \
    - Use the left-out fold to estimate the prediction error for each candidate subtree.\ 
3. Repeat for all folds and average the error for each subtree (or each value of $\alpha$). \
4. Choose the value of $\alpha$ that minimizes the average cross-validated prediction error. \
5. Return the subtree corresponding to this optimal $\alpha$.


Other considerations: \
- The penalty parameter $\alpha$ controls the trade-off between goodness of fit (low RSS) and simplicity (small number of leaves).
    - This is analogous to regularization in linear models (like Lasso), where a penalty term discourages overfitting by shrinking coefficients or reducing the number of predictors.
- As $\alpha$ increases, the selected tree becomes smaller, prioritizing generalization over fitting every detail of the training data. The sequence of pruned subtrees is nested. As you prune, each smaller tree is a subset of the previous larger tree.


### Classification Trees

A classification tree is a type of decision tree used specifically for predicting outcomes that are qualitative or categorical—meaning the responses fall into distinct classes or groups (for example, "spam" vs "not spam," "disease" vs "no disease," etc.). This is in contrast to a regression tree, which is used when the predicted outcome is quantitative or numerical (for example, predicting a person's income or the price of a house).

Key differences:

In a regression tree, for any input, the tree outputs the mean value of the training observations in the terminal node (final leaf) where the input belongs.
In a classification tree, the output is the most frequently occurring class among the training observations in the terminal node where the input falls.

General Example:
Suppose you want to predict whether a customer will buy a product (“Yes” or “No”) based on their age and income. A classification tree will assign each customer to the most common class (“Yes” or “No”) among similar customers (those in the same terminal node), while a regression tree would predict an average value (like expected spending).

Interpreting Classification Trees
When using classification trees, two things are of interest:

Class Prediction: For each region (i.e., each terminal node of the tree), the tree predicts the most common class among the training data in that region.
Class Proportions: Besides just the predicted class, we often also care about the proportion of each class in a region. For example, if a node has 90% “Yes” and 10% “No,” we're more confident in predicting “Yes” than if the split was 51% to 49%.

Growing the Tree: Binary Splitting
Both regression and classification trees are built using a process called recursive binary splitting:

At each step, the data is split into two groups (“binary”), based on some criterion, to maximize the “purity” of the resulting groups.
This continues until a stopping criterion is reached (like each node has a minimum number of observations, or a maximum depth).

Which Criterion to Use?

Regression Trees: Commonly use Residual Sum of Squares (RSS) to decide where to split.
Classification Trees: RSS is not suitable, so other metrics are used.

Classification Error Rate
The classification error rate is a simple measure of how often a randomly chosen observation in a region does not belong to the most common class in that region.

$$
E = 1 - \max_k(\hat{p}_{mk}),
$$
where:

- $\hat{p}_{mk}$ is the proportion of training observations in node $m$ belonging to class $k$.
- $\max_k(\hat{p}_{mk})$ gives the highest class proportion (i.e., the most common class in the node).

Generalized Example:

If a node has 80% “A” and 20% “B,” then $E = 1 - 0.8 = 0.2$.
This means 20% of the training data in that region would be misclassified if we always predict the most common class.

Node Purity and Alternative Metrics
Classification error rate, while intuitive, is not very sensitive for splitting decisions. Two main alternatives are used in practice because they are more sensitive to how mixed or pure a node is:
1. Gini Index

$$
G = \sum_{k=1}^K \hat{p}_{mk}(1 - \hat{p}_{mk})
$$

- $K$ is the number of possible classes.
Measures the “total variance” among the class proportions.
Node purity: If a node contains only one class ($\hat{p}_{mk} = 1$ for some $k$), the Gini index is 0 (maximum purity).

If classes are mixed ($\hat{p}_{mk}$ are closer to each other), the index is higher (less pure).
Used to evaluate the quality of a split—lower is better.

Generalized Example:

For a node with 50% “A” and 50% “B” $\hat{p}_{mA} = 0.5$, $\hat{p}_{mB} = 0.5$
$$
  G = 0.5(1-0.5) + 0.5(1-0.5) = 0.25 + 0.25 = 0.5
$$

For a pure node (100% “A”)
$$
  G = 1(1-1) + 0(1-0) = 0 + 0 = 0
$$

2. Entropy (Cross-Entropy or Information Gain)

$$
D = -\sum_{k=1}^{K} \hat{p}_{mk} \log \hat{p}_{mk}
$$

- Measures disorder or uncertainty. Entropy is 0 if a node is pure (one class only).
- Like the Gini index, lower entropy means higher purity.
- Used extensively, especially in algorithms like ID3 and C4.5.

Generalized Example:

For a node with all observations in one class: 
$$
  D = -1 \log 1 = 0
$$

For a node with equal proportions $\hat{p}_{mA} = 0.5, \hat{p}_{mB} = 0.5$:

$$
  D = -0.5 \log 0.5 - 0.5 \log 0.5 = -0.5(-0.693) - 0.5(-0.693) = 0.693
$$

Why Prefer Gini or Entropy Over Error Rate?
The Gini index and entropy are more sensitive to changes in the node’s composition than the classification error rate. This sensitivity helps the tree algorithm to make better splits by favoring splits that increase the purity of the resulting nodes, even if the most common class does not change.

Importance of Node Purity
Node purity is crucial because:

Higher purity nodes mean more confident predictions.
Even if both child nodes after a split predict “Yes,” one might be 100% “Yes,” while the other is only 70% “Yes.” Predictions from the pure node are more reliable.

Summary of Key Points (without summarizing the text):

Classification trees predict qualitative outcomes by assigning new observations to the most common class in their region.
The tree is grown by recursive binary splitting, guided by measures of node impurity (Gini index, entropy), not just classification error rate.
Gini index and entropy are sensitive to how “mixed” or “pure” a node is, making them preferable for tree growth.
Trees can handle both continuous and categorical predictors.
Splits that increase node purity are valuable, even if they do not change the most common class, because they yield more confident predictions.


### Trees Versus Linear Models

Model Assumptions
Linear Regression Model:
Linear regression is a classical statistical method that assumes the relationship between the input variables (features) and the output (response) can be modeled as a linear combination of the features. The general mathematical form is:
$$
f(X) = \beta_0 + \sum_{j=1}^{p} X_j \beta_j
$$
- $X_j$: The value of the $j$-th feature (input variable) for a given observation. \ 
- $\beta_j$: The coefficient representing the effect of the $j$-th feature on the response. \
- $\beta_0$: The intercept term. \
- $p$: The number of features. \

This model assumes that as you change $X_j$ by one unit, the output $f(X)$ changes by exactly $\beta_j$ units, holding all other features constant. The relationship is strictly additive and linear.

Regression Tree Model:
Regression trees (and, by extension, classification trees) make no assumption of linearity. Instead, they partition the feature space into distinct regions and assign a constant prediction to each region. The model can be written as:

$$
f(X) = \sum_{m=1}^{M} c_m \cdot 1_{(X \in R_m)}
$$

- $R_m$: The m-th region, which is a subset of the feature space as defined by the splits in the tree.
- $c_m$: The predicted value for region $R_m$ (e.g., the mean response for regression, or the most common class for classification).
- $1_{(X \in R_m)}$: An indicator function that is 1 if $X$ is in region $R_m$​, and 0 otherwise.
- $M$: The number of terminal nodes (leaves) in the tree.

The tree divides the feature space into non-overlapping regions, and any observation falling into a given region gets the same prediction, regardless of the exact values of its features (as long as they fall within that region).

Which Model is Better?
The text emphasizes that the choice between linear models and tree-based models depends on the nature of the relationship between features and response:

1. When Linear Models Work Best:
If the relationship is truly linear or well-approximated by a linear function (i.e., the effect of each feature on the response is additive and constant), then linear regression is preferable. It leverages the linear structure, yielding more accurate and efficient predictions.

2. When Trees Work Best:
If the relationship is complex or highly non-linear—meaning the effect of features on response changes depending on the values of other features, or involves abrupt jumps or different regimes—then trees can be superior, since they are able to model such complexity by dividing the feature space into arbitrary regions.

Partitioning Feature Space
Trees work by dividing the input (feature) space into rectangular regions, each associated with a constant prediction. Each split is defined by a rule on a single feature—e.g., “if $X_1 < 0$, go left; else, go right.” This axis-aligned splitting leads to rectangular (or box-shaped) regions in two or more dimensions.

Assessing Model Performance
The text suggests that model performance should be evaluated empirically, using metrics such as test error, which estimates how well the model will generalize to new, unseen data. Cross-validation and validation set approaches are standard ways to estimate this error.

Beyond Test Error: Interpretability and Visualization
Besides predictive performance, other factors can influence the choice between trees and linear models:

Interpretability: Trees often provide more interpretable models, especially for non-technical audiences. The sequence of splits can be visualized as a flow chart or tree diagram, making it easy to explain decision logic.
Visualization: Trees naturally produce visualizations that show how the feature space is partitioned, which is helpful for understanding and communicating the model.

Linear models assume and exploit a linear relationship, resulting in additive effects and straight-line decision boundaries.
Trees partition the feature space into regions, allowing for complex, nonlinear, and interaction effects, but with step-like boundaries.
The best model depends on the true nature of the data: linear models for linear relationships; trees for nonlinear or interaction-heavy relationships.
Model choice should be guided by performance (test error), but also by interpretability and visualization needs.



### Advantages and Disadvantages of Trees

1. Trees are very easy to explain to people. In fact, they are even easier to explain than linear regression!
Deep Explanation:
Decision trees work by making a series of simple decisions, each based on the value of a single feature. At each step, you answer a yes/no or categorical question about the data (for example: “Is income greater than \$50,000?” or “Is the color red?”), and move down the tree accordingly until you reach a final prediction at a terminal node (leaf).

This process mimics the way people often make decisions in everyday life—by following a sequence of conditional rules.
Each split in the tree is easy to understand on its own: you don’t need to understand complex mathematics or interpret coefficients.
In contrast, linear regression requires understanding how each feature contributes to the outcome through its coefficient, which can be less intuitive, especially when there are many variables or when the variables are correlated.

2. Some people believe that decision trees more closely mirror human decision-making than do the regression and classification approaches seen in previous chapters.
Deep Explanation:
Humans often naturally make decisions by breaking down complex choices into a sequence of simpler ones, focusing on one factor at a time. Decision trees replicate this process:

Each split considers a single factor and its value, just as a human might evaluate one aspect of a situation before moving to the next.
The tree’s structure—starting from a root and splitting into branches—resembles the way people follow a set of “if-then-else” rules.
This resemblance to human reasoning makes trees feel more “natural” and relatable.


3. Trees can be displayed graphically, and are easily interpreted even by a non-expert (especially if they are small).
Deep Explanation:
Decision trees can be visualized as branching diagrams, where each internal node represents a split, each branch represents a possible outcome of the split, and each leaf node represents a prediction.

This visual format is accessible and can be understood without specialized training.
Small trees especially can be drawn on paper or a whiteboard, making them practical for presentations or team discussions.
Visualizing the flow from root to leaf helps non-experts trace the logic leading to any prediction.

4. Trees can easily handle qualitative predictors without the need to create dummy variables.
Deep Explanation:
Many real-world datasets contain categorical (qualitative) variables, such as color, type, or category. Classical methods like linear regression require these to be converted into numeric forms—typically by creating “dummy” or “indicator” variables (one for each category level).

Decision trees, by contrast, can split directly on categorical variables, assigning different branches to different categories.
There is no need for preprocessing or transformation; the tree inherently deals with both numeric and categorical predictors.

Disadvantages of Decision Trees
1. Trees generally do not have the same level of predictive accuracy as some of the other regression and classification approaches seen in this book.
Deep Explanation:
While trees are intuitive and easy to use, they often do not perform as well as more sophisticated models in terms of prediction accuracy. Reasons include:

Trees make sharp splits in the data, which can lead to overfitting—fitting noise rather than signal, especially with small or noisy datasets.
Single trees may not capture subtle relationships between variables that more flexible or ensemble methods (like random forests, boosting, or even well-tuned linear models) can exploit.
Other methods can smooth over the data, reducing variance and capturing more complex relationships, leading to better predictions on new data.

2. Trees can be very non-robust. In other words, a small change in the data can cause a large change in the final estimated tree.
Deep Explanation:
Trees are sensitive to the specific data used to build them:

If the training data changes slightly—such as by adding or removing a few observations, or if a single value is changed—the structure of the resulting tree can change drastically. This is called instability or lack of robustness.
The splits chosen at each step depend heavily on the data available, and a small change early in the tree can propagate through all subsequent splits, leading to an entirely different tree.
This instability can reduce confidence in the model, especially when explanations need to be consistent across different samples.

Aggregating Trees: Overcoming Limitations
Deep Explanation:
To address the weaknesses of single decision trees, ensemble methods aggregate the predictions of many trees to improve performance and stability:

Bagging (Bootstrap Aggregating): Multiple trees are built on different random samples of the training data; their predictions are averaged (for regression) or voted on (for classification).
Random Forests: An extension of bagging that also randomizes which features are considered at each split, further reducing correlation among trees.
Boosting: Trees are built sequentially, each focusing on correcting errors made by previous ones. Their predictions are combined for better accuracy.

These ensemble methods result in models that are more accurate and robust than a single tree, often rivaling or exceeding the performance of other advanced algorithms.


## Bagging, Random Forest, Boosting

This section introduces ensemble methods, which combine many simple models (called weak learners, such as regression or classification trees) to create a more powerful predictive model. The section will cover specific ensemble methods: bagging, random forests, boosting, and Bayesian additive regression trees.


### Bagging

The Bootstrap and Its Role in Bagging
Bootstrap Overview:
The bootstrap is a statistical technique that involves repeatedly sampling (with replacement) from a dataset to create multiple new samples, known as "bootstrap samples." Originally, the bootstrap was developed to estimate the variability (such as standard deviation or confidence intervals) of a statistic when the underlying distribution is unknown or when direct calculation is too difficult.

High Variance in Decision Trees
Variance in Statistical Models:
Variance refers to how much a model's predictions would change if it were trained on a different dataset from the same process. High variance means small changes in the data can lead to large changes in the model.


Decision Trees:
Decision trees are especially prone to high variance. If you randomly split your data in half, fit a tree to each half, the resulting trees could be very different—choosing different variables and splits, and producing different predictions.


Contrast With Low Variance Methods:
Methods like linear regression (when the sample size n is much larger than the number of predictors p) tend to have low variance, so results are stable across different samples of the data.

The Principle of Bagging (Bootstrap Aggregation)
Bagging Purpose:
Bagging is a general approach to reducing the variance of a model. The idea is to take multiple models, each trained on a different sample of the data, and average their predictions.

Mathematical Foundation:
Suppose you have $n$ independent measurements $Z_1, Z_2, \ldots, Z_n$ each with variance $\sigma^2$. The variance of their mean, $\bar{Z}$, is $\sigma^2 / n$. Thus, averaging reduces variance.

Extension to Models:
If you could train $B$ separate models, each on a different independent dataset, and average their predictions, you would get a result with much lower variance than any individual model.

$$
\hat{f}_{\mathrm{avg}}(x) = \frac{1}{B} \sum_{b=1}^B \hat{f}^b(x)
$$

where $\hat{f}^b(x)$ is the prediction from the $b$-th model.


Practical Bagging With Bootstrapping
Limitation:
In reality, we don’t have multiple independent datasets; we typically have only one.
Solution:
We use the bootstrap:

From the original dataset, generate B bootstrap samples (random samples with replacement).
Train a separate model (e.g., a decision tree) on each bootstrap sample.
For prediction, average the predictions of all models (for regression), or use majority vote (for classification).

$$
\hat{f}_{\mathrm{bag}}(x) = \frac{1}{B} \sum_{b=1}^B \hat{f}^{*b}(x)
$$

where $\hat{f}^{*b}(x)$ is the prediction from the model trained on the $b$-th bootstrap sample.

Bagging for Decision Trees
Why It’s Useful:
Decision trees are particularly suited for bagging because:

Each tree, grown deep and unpruned, has high variance (unstable, sensitive to data).
Averaging many such trees dramatically reduces variance, leading to more reliable predictions.
Each tree individually may overfit, but their average prediction is much more stable.

Practical Implementation:

Construct $B$ deep, unpruned regression trees, each on a different bootstrap sample.
For regression: average the predictions of all $B$ trees.
For classification: for each test observation, record the predicted class from each tree, and use the most common class (majority vote).


Performance:

Bagging has been shown to substantially improve prediction accuracy, sometimes using hundreds or thousands of trees to produce a single robust model.
The number $B$ (number of trees) is not very sensitive; typically, using a sufficiently large $B$ (such as $B = 100$) is enough, and large values do not cause overfitting.

Summary of Bagging's Deep Principles

Bagging is about reducing the instability (variance) of a model by averaging many versions of it, each trained on a slightly different version of the data (via bootstrapping).
It is especially powerful for models like decision trees that are accurate but unstable.
Bagging leads to more reliable, stable, and generally more accurate predictions, without increasing the risk of overfitting as the number of trees grows.



#### Out of the bag estimation

Out-of-Bag (OOB) Error Estimation in Bagging
The Challenge of Test Error Estimation
In predictive modeling, an important goal is to estimate how well a model will perform on new, unseen data. Traditionally, this is done using methods like:

Cross-validation: Partitioning the data into several subsets, repeatedly training the model on some subsets and testing it on the others.
Validation set approach: Setting aside a portion of the data only for testing.

However, these methods can be computationally expensive, especially when the dataset is large or when model training is slow.

The Structure of Bagging
Recall that bagging (bootstrap aggregation) repeatedly fits models (e.g., decision trees) to bootstrap samples of the data:

Bootstrap sample: A sample drawn with replacement from the original dataset, typically the same size as the original data.
Key detail: Because sampling is with replacement, about two-thirds of the original data points are included in each bootstrap sample, while about one-third are excluded.

Mathematical Expectation:

For each tree, the probability that a given observation is not selected in a bootstrap sample is $(1 - 1/n)^n$, which tends to $e^{-1} \approx 0.37$ as n becomes large. So, approximately 37% (about one-third) of the observations are not used to train each tree.

The Out-of-Bag (OOB) Set


Definition:
For each bootstrap sample used to train a tree, the observations not included in that sample are called the "out-of-bag" (OOB) observations for that tree.


Implication:
Each observation in the dataset will be OOB for about one-third of the trees in a bagged ensemble of B trees. For example, if you build 150 bagged trees, each observation will be left out of around 50 trees.

Constructing OOB Predictions

For each observation i, consider all trees for which observation i was OOB (i.e., not used in training that tree).
For each of these trees, make a prediction for observation i.
Aggregate these predictions:

Regression problem: Average the predictions from all the OOB trees for observation i.
Classification problem: Take a majority vote among the OOB tree predictions for observation i.


This results in a single OOB prediction for each observation.

Calculating the OOB Error

Once you have an OOB prediction for every observation in the dataset, you can compare these predictions to the true values.
Calculate the overall error:

For regression: Compute the mean squared error (MSE) between actual values and OOB predictions.
For classification: Compute the classification error rate (fraction of misclassified observations) using the OOB predictions.



This overall error is called the OOB error.

Why OOB Error Is a Valid Test Error Estimate

Independence:
For each observation, its OOB prediction is made using only trees that did not see that observation during training. This is conceptually similar to cross-validation, where you test on data not used for training.
Efficiency:
OOB error estimation does not require explicit data splitting or repeated model retraining—it is a natural byproduct of the bagging process.
Equivalence:
With a large enough number of trees (B), the OOB error closely approximates the error you would get from leave-one-out cross-validation, where each observation is left out once.

Practical Advantages

No Need for Separate Validation Set:
OOB error uses all available data for both training and error estimation, maximizing data efficiency.
Computationally Efficient:
Especially valuable when working with large datasets, where traditional cross-validation would require retraining the model many times, greatly increasing computational cost.
Continuous Monitoring:
As you build more trees, you can monitor the OOB error to determine when adding more trees no longer improves performance.

Summary of Deep Principles

OOB error estimation is a built-in, efficient, and unbiased method for assessing the predictive performance of bagged ensemble models.
It leverages the structure of the bagging process, requiring no extra data or computational effort compared to traditional cross-validation.
OOB error is especially useful for large datasets and complex models, where computational efficiency and data maximization are critical.


#### Variable importance Measures

Single Decision Tree Interpretability
One of the greatest strengths of a single decision tree is interpretability:

The tree can be visualized as a flowchart or diagram, where the path from the root to a leaf represents a sequence of splits on different variables.
By examining the tree, you can easily see which variables are used for splits, at what thresholds, and in what order, giving a clear, visual sense of how predictions are made and which variables are most influential.
For example, in a medical diagnosis tree, you could see that “Age > 60” or “Blood Pressure > 140” are key decision points.

Loss of Interpretability in Bagging
When you use bagging (bootstrap aggregation) to improve predictive accuracy:

Instead of a single tree, you have a large collection of trees (hundreds or thousands).
Each tree is built on a different bootstrap sample of the data, leading to different splits and variable usage across the ensemble.
As a result, you can no longer visualize the model as a single tree or easily identify which variables are most important just by looking at a diagram.
The price you pay for improved accuracy and stability is reduced interpretability: the model becomes a “black box,” and you lose the straightforward understanding of variable roles that a single tree provides.

Quantifying Variable Importance in Bagged Trees
Despite the complexity of the ensemble, it is still possible to summarize the overall importance of each predictor variable across all the trees. This is done using statistical measures that aggregate information from all trees:

For Regression Trees: Residual Sum of Squares (RSS)

RSS Definition:
In regression, RSS measures the total squared difference between the observed values and the predicted values.
Variable Importance Calculation:
For each tree, every time a split is made on a predictor variable, that split reduces the RSS for the training data in that node. The decrease in RSS for that split is credited to the variable used for the split.
Aggregation:
For each variable, sum all RSS decreases attributed to that variable across all splits and all trees, then average over the number of trees For Regression Trees: Residual Sum of Squares (RSS)

RSS Definition:
In regression, RSS measures the total squared difference between the observed values and the predicted values.
Variable Importance Calculation:
For each tree, every time a split is made on a predictor variable, that split reduces the RSS for the training data in that node. The decrease in RSS for that split is credited to the variable used for the split.
Aggregation:
For each variable, sum all RSS decreases attributed to that variable across all splits and all trees, then average over the number of trees .
Interpretation:
A large total decrease in RSS for a variable means that splits on this variable frequently and substantially help to explain (predict) the response variable, indicating high importance.


For Classification Trees: Gini Index

Gini Index Definition:
The Gini index is a measure of node impurity in classification trees. A lower Gini index means the node is more pure (contains mostly one class).
Variable Importance Calculation:
For each split in each tree, when a variable is used to split a node, the Gini index for that node decreases (the node becomes purer). The decrease in Gini index is attributed to the variable used.
Aggregation:
Sum up the total decrease in Gini index for each variable across all splits and all trees, then average over all $B$ trees.
Interpretation:
A variable that consistently reduces the Gini index by a large amount is important for classifying the data correctly.

Visualizing Variable Importance

After computing the variable importance scores, you can create a plot (such as a bar chart) showing the relative importance of each variable.
The height of each bar represents the mean decrease in RSS (for regression) or Gini index (for classification) attributed to that variable, relative to the largest value.
Variables with the largest mean decreases are the most important in the ensemble model.


### Random Forest

The Motivation for Random Forests
Bagging (bootstrap aggregation) improves the prediction accuracy of unstable models like decision trees by averaging the predictions of many trees, each built on a different bootstrap sample. However, bagged trees—while reducing variance—can still be highly correlated with each other if some predictors are very strong.

Correlation Among Trees:
If one feature in your dataset is extremely predictive, almost every tree in the bagged ensemble will split first (or high up) on that feature. This causes most of the trees to look similar and make similar mistakes or successes, thus their errors are correlated.
Effect on Variance Reduction:
Averaging reduces variance most effectively when the individual elements being averaged are uncorrelated. Averaging highly correlated predictions does not yield as much variance reduction as averaging uncorrelated ones.

The Key Innovation: Decorrelating the Trees
Random forests introduce a simple but powerful tweak to reduce the correlation among trees:

At each split in each tree, do not consider all predictors as candidates for the split.
Instead, randomly select a subset of $m$ predictors (out of the full set of $p$ predictors), and only allow the split to be made on one of those $m$ predictors.
This process is repeated independently at every split in every tree, and a new random subset of $m$ predictors is chosen for each split.

**Typical Choice for $p$:**

For classification problems, it is common to use $m \approx \sqrt{p}$​, where $p$ is the total number of predictors.
For regression, often $m \approx p/3$.

**Why Randomly Limit Split Candidates?**
This restriction may seem counterintuitive—why not use the best variable at every split? But it has a clear and important rationale:

Suppose there is one very strong predictor and several moderately strong ones.
In bagging, almost every tree will select the strongest predictor for its top split, causing the trees to be similar and their predictions to be correlated.
In random forests, because only a random subset of predictors is considered at each split, the strong predictor is often not even among the candidates. This gives other predictors a chance to be used for splits, leading to more diverse trees.


**The Effect: More Diverse, Less Correlated Trees**

Increased Diversity:
By forcing trees to consider different subsets of predictors, random forests ensure that the trees in the ensemble are more varied in their structure, splits, and predictions.
Decreased Correlation:
Because the trees are less likely to always split on the same dominant variables, their errors are less likely to be correlated.
Greater Variance Reduction:
Averaging these less correlated predictions results in a greater reduction in variance of the ensemble’s prediction compared to bagging, improving predictive performance and reliability.


Mathematical/Algorithmic Process

1. Bootstrap Sampling: \
As in bagging, generate $B$ bootstrap samples from the data.
2. Tree Construction: \
- For each bootstrap sample, grow an unpruned decision tree.
    - At each node, randomly select m predictors (from the total $p$ predictors).
    - Find the best split among only these $m$ predictors.
    - Repeat until the tree is fully grown (no pruning).

**Prediction Aggregation:**
- For regression: average the predictions of all trees. \
- For classification: use majority vote among the trees.

Insights and Implications

Random forests generalize bagging:
If you set m=p, random forests reduce to bagging.
Choosing m is key:
Smaller m increases tree diversity and reduces prediction correlation, but if m is too small, important predictors may be ignored too often, reducing predictive power.
No Need to Worry About Overfitting by Increasing B:
Like bagging, random forests do not overfit as more trees are added; use as many trees as needed until the error rate stabilizes.
Powerful for Many Predictors and Correlated Data:
Random forests are especially effective in settings with many predictors and strong correlations among them, such as biological data with thousands of genes, financial prediction with many indicators, or image classification with many pixels.
Summary of Deep Principles

Random forests improve upon bagging by decorrelating trees through random predictor selection at each split.
This decorrelation increases the effectiveness of variance reduction through averaging, leading to more reliable, accurate models, especially when predictors are correlated.
Random forests are robust, perform well on complex data, and can handle large numbers of predictors without overfitting as the number of trees grows.



### Boosting

What is BART (Bayesian Additive Regression Trees)?
BART is an ensemble method that uses decision trees as its basic building blocks to model complex relationships in data, especially for regression problems. While related to bagging, random forests, and boosting, BART introduces a unique Bayesian perspective and a different way to generate and update trees.

How Do Bagging, Random Forests, and Boosting Relate to BART?


Bagging and Random Forests:
These methods create an ensemble by averaging the predictions of many individual regression trees. Each tree is built independently (separately) using random samples of data (and/or predictors). The final prediction is simply the average (for regression) or majority vote (for classification) across all trees.


Boosting:
This approach builds trees sequentially, not independently. Each new tree is trained to correct the errors (residuals) made by the ensemble so far. The final model is a weighted sum of all trees, with each tree focusing on what previous trees missed.

BART’s Position:
BART borrows ideas from both:

Like bagging and random forests, each tree is built using randomness.
Like boosting, each tree tries to capture signal not yet accounted for by the ensemble so far.
The key novelty is in how BART generates and updates its trees, integrating a Bayesian framework.

BART Algorithm: Mathematical and Procedural Details
Let's walk through the BART algorithm, step-by-step, using the notation and formulas from the text:
Notation and Initialization

Let $K$ be the number of regression trees in the ensemble.
Let $B$ be the number of algorithm iterations (draws).
For each tree $k$ and iteration $b$, $\hat{f}_k^b(x)$ is the prediction at input $x$ from the $k$th tree at the $b$th iteration.

Step 1: Initialization

- At the start (first iteration), all trees are initialized to have a single root node (no splits).

- The value at the root is set to the overall mean of the response values, divided equally among all K trees:
$$
  \hat{f}_k^1(x) = \frac{1}{nK} \sum_{i=1}^n y_i
$$

for all $k = 1, \ldots, K$, where $n$ is the number of data points.

The sum across all trees gives the overall mean:
$$
  \hat{f}^1(x) = \sum_{k=1}^K \hat{f}_k^1(x) = \frac{1}{n}\sum_{i=1}^n y_i
$$

Step 2: Sequential Iterative Updates

For each subsequent iteration $b = 2, \ldots, B$, the BART algorithm updates each of the $K$ trees, one at a time.
(a) For each tree $k$:
i. Compute the partial residuals
For each observation $i$, calculate the partial residual:

$$
r_i = y_i - \sum_{k'<k} \hat{f}_{k'}^b(x_i) - \sum_{k'>k} \hat{f}_{k'}^{b-1}(x_i)
$$

- $y_i$ is the observed response.
- The first sum subtracts the predictions from all trees already updated in this iteration.
- The second sum subtracts the predictions from all trees yet to be updated (using their values from the previous iteration).

ii. Update the tree by perturbation


Instead of fitting a completely new tree to the residuals, BART perturbs (modifies) the current tree $\hat{f}_k^{b-1}(x)$ to improve the fit to the partial residuals.


**The perturbation can involve:**
Changing the structure of the tree: by adding, removing, or changing splits (branches).
Changing the predicted values at the terminal nodes (leaves): adjusting the output values at the ends of the branches.

Among all possible perturbations, those that improve the fit to the partial residuals are favored, but some randomness is maintained to explore the space of possible trees.

(b) Aggregate the predictions

- After updating all K trees for iteration b, the total prediction is:
$$
  \hat{f}^b(x) = \sum_{k=1}^K \hat{f}_k^b(x)
$$

Step 3: Burn-in Period and Final Estimation

- The first L$L$iterations are considered the “burn-in” period and are discarded, since early models may not represent a good fit.
- The final prediction for any x is computed by averaging the predictions from the remaining $B - L$ iterations:
$$
  \hat{f}(x) = \frac{1}{B-L} \sum_{b=L+1}^B \hat{f}^b(x)
$$

- This averaging produces the final regression estimate from the BART model.
- Additionally, you can use the full set of post-burn-in predictions $\{\hat{f}^{L+1}(x), \ldots, \hat{f}^B(x)\}$ to compute uncertainty intervals (such as percentiles), which is a strength of the Bayesian approach.

Algorithm 8.3: Pseudocode Summary

1. Initialize all trees to the same single-node tree with the overall mean response divided among trees.

2. Repeat for each iteration $b = 2, \ldots, B$

  - For each tree $k$
    - Compute the partial residuals for all data points, subtracting the predictions of all other trees.
    - Propose a random perturbation to the tree (change structure or leaf values).
    - Select perturbations that improve fit to the partial residuals, but maintain randomness.
  - Aggregate the predictions from all trees.
3. After discarding $L$ burn-in iterations, average the remaining predictions to get the final model.

**Why Does BART Work? What Are Its Strengths?**
Guarding Against Overfitting:
Unlike boosting, which fits new trees as closely as possible to the residuals (potentially overfitting if too many trees are added), BART only perturbs existing trees at each step and typically keeps each tree small. This prevents any single tree from fitting the noise in the data.
Bayesian Model Averaging:
The algorithm can be interpreted as a Bayesian procedure, where the ensemble of trees is sampled from a posterior distribution, and the averaging step produces a Bayesian posterior mean prediction.
Uncertainty Quantification:
By keeping all predictions after burn-in, BART can provide not just a point estimate, but credible intervals (ranges) for predictions, reflecting model uncertainty.
Minimal Tuning Required:
BART generally performs well “out-of-the-box,” meaning you do not have to spend a lot of effort tuning hyperparameters.
Generalized Practical Scenario
Suppose you are predicting house prices based on dozens of features (size, location, age, number of rooms, etc.), and you suspect there are complex, nonlinear relationships among features and target. You want an ensemble that:

Captures complex patterns (like bagging/random forests/boosting)
Avoids overfitting (like boosting might do if unchecked)
Gives you a measure of uncertainty for each predicted price

You fit a BART model with a reasonable number of trees and iterations. The model sequentially perturbs its trees to better fit the data without overfitting, and after discarding early (“burn-in”) iterations, averages the remaining predictions for each house. You can use the spread of these predictions to form a “confidence interval” for each price estimate.

1. Additive Model Structure
BART models the regression function as a sum of $K$ regression trees:

$$
f(x) = \sum_{k=1}^{K} g(x ; T_k, M_k)
$$

- Here, $g(x; T_k, M_k)$ is the prediction of the kth regression tree at input x.

- $T_k$ represents the structure of the kth tree (how it splits the input space).

$M_k$ represents the set of predicted values at the terminal nodes (leaves) of the kth tree.
The total prediction is the sum of predictions from all $K$ trees.

2. Iterative Bayesian Updating via Markov Chain Monte Carlo (MCMC)
BART uses an MCMC algorithm to sample from the posterior distribution over possible ensembles of trees. The process iteratively updates each tree, aiming to fit the residuals left by all other trees.

At each MCMC iteration $b = 1, 2, \ldots, B$ and for each tree $k = 1, \ldots, K$

a. Partial Residuals
For each observation $i = 1, \ldots, n$, compute the partial residual for the $k$th tree:
$$
r_i = y_i - \sum_{k' \neq k} \hat{f}_{k'}(x_i)
$$

In the BART update described in the text, this is done sequentially for each tree, so the sum over $k' < k$ uses current iteration values and $k' > k$ uses previous iteration values:

$$
r_i = y_i - \sum_{k' < k} \hat{f}_{k'}^{b}(x_i) - \sum_{k' > k} \hat{f}_{k'}^{b-1}(x_i)
$$

3. Tree Perturbation Instead of Full Refitting

- Instead of fitting a brand new tree to the residuals (as in boosting), BART proposes a random perturbation to the existing tree structure and/or its leaf values:

  a) Structural changes: Add, remove, or change splits in the tree.

  b) Leaf value changes: Adjust the predicted value at the terminal nodes.

- Perturbations are accepted probabilistically, favoring those that improve the fit to the partial residuals (i.e., those that increase posterior probability).

4. Posterior Summaries and Burn-in

After discarding the first $L$ “burn-in” iterations, the remaining sampled models are averaged to form the final prediction:
$$
\hat{f}(x) = \frac{1}{B-L} \sum_{b=L+1}^{B} \hat{f}^b(x)
$$

where

$$
\hat{f}^b(x) = \sum_{k=1}^{K} \hat{f}_k^b(x)
$$

This Bayesian averaging not only gives a point estimate, but also allows you to compute intervals (e.g., a 95% credible interval) for uncertainty quantification by looking at the distribution of the predictions $\hat{f}^{L+1}(x), \ldots, \hat{f}^B(x)$.


5. Regularization and Overfitting Avoidance

- Tree size is typically kept small (shallow trees with few splits), limiting each tree’s capacity to overfit.

- Bayesian priors are imposed on the structure and predictions of the trees, further regularizing the ensemble.

- The perturbation scheme and the Bayesian averaging prevent the ensemble from fitting the training data too closely, a common problem in boosting.

6. Posterior Predictive Distribution

For any new input $x^*$, BART provides a full posterior predictive distribution, not just a single estimate:

For each post-burn-in iteration, compute $\hat{f}^b(x^*)$.
The collection $\{\hat{f}^{L+1}(x^*), \ldots, \hat{f}^B(x^*)\}$ can be used to compute percentiles or credible intervals, quantifying uncertainty in the prediction.

7. Hyperparameters

- $K$: Number of trees in the ensemble (commonly 100–200).
- $B$: Number of MCMC iterations (often 1,000–10,000 or more).
- $L$: Number of burn-in iterations (e.g., 100–200).
- These are chosen based on problem complexity and computational resources, but BART is known to be robust to these choices.



#### Why Use Trees as Base Learners in Ensembles?
Decision trees are a popular choice for building ensemble methods because:

Flexibility: Trees can model both linear and non-linear relationships.
Mixed Data Types: Trees handle both qualitative (categorical) and quantitative (numerical) predictors without requiring transformation or specialized encoding.
Automatic Variable Selection: Trees naturally select relevant variables by choosing splits that best separate the data.
Interpretability (for single trees): The structure of a tree can be visualized and interpreted.

However, single trees are unstable and prone to overfitting. Ensemble methods combine multiple trees to improve predictive performance and stability.

Bagging (Bootstrap Aggregating)
How it works:

Build multiple trees, each on a different random sample (with replacement) of the training data (bootstrap sample).
Each tree is grown independently of the others.
For prediction, average the results (regression) or take a majority vote (classification) across all trees.

Implications:

Because all trees are trained on similar (but not identical) datasets, and because the trees use all available variables at each split, they often find similar splits and end up structurally similar.
This similarity means the ensemble might not explore the full range of possible models (“model space”), and can get stuck in “local optima”—missing better solutions elsewhere in the model space.

Random Forests
How it works:

Like bagging, but with an added layer of randomness: at each split in each tree, only a random subset of predictors is considered as split candidates.
Each tree is still trained independently on a bootstrap sample.

Mathematical Mechanism:
If there are p predictors, at each split, randomly select m predictors (commonly m=p​ for classification, or m=p/3 for regression), and choose the best split among only those m.

Implications:

By restricting the set of variables eligible for splits, trees become more diverse: they don’t always split on the strongest predictor.
This decorrelation between trees means the average prediction is more stable and less sensitive to the peculiarities of the data.
The ensemble explores a broader range of models than bagging.

Boosting
How it works:

Uses the original dataset; does not sample data.
Builds trees sequentially—each tree is trained to predict the errors (residuals) of the combined previous trees.
Each new tree is “shrunk” (its predictions are weighted less strongly) before being added to the ensemble. This is often called a “slow” or “weak” learning approach.

Mathematical Mechanism:
At each step, the model is updated as:

$$
F_{m}(x) = F_{m-1}(x) + \nu \cdot h_{m}(x)
$$

Where:

- $F_{m}(x)$ is the ensemble after m trees,
- $h_{m}(x)$ is the new tree fit to current residuals,
- $\nu$ is a learning rate (shrinkage parameter, typically $0 < \nu < 1$).
Implications:

Boosting is highly effective at capturing complex patterns.
The sequential dependency means each tree “corrects” the errors of the ensemble so far.
Without proper regularization (like shrinkage or limiting tree depth), boosting can overfit—fit the training data too closely and perform poorly on new data.

BART (Bayesian Additive Regression Trees)
How it works:

Like boosting, BART fits trees sequentially, each trying to explain part of the signal not captured by the ensemble so far.
Unlike boosting, BART does not fit entirely new trees at each step. Instead, it perturbs (modifies) existing trees from the previous iteration, either by changing their structure (splitting/pruning) or by adjusting the values at the leaves.
The update process is stochastic and Bayesian: random proposals for modifying trees are made, with preference given to those that improve the fit to the residuals.

Mathematical Mechanism:
Let $K$ be the number of trees and $B$ the number of iterations. At each iteration, the prediction is:

$$
\hat{f}^{b}(x) = \sum_{k=1}^{K} \hat{f}_{k}^{b}(x)
$$

After discarding $L$ burn-in iterations, the final prediction is:

$$
\hat{f}(x) = \frac{1}{B-L} \sum_{b=L+1}^{B} \hat{f}^{b}(x)
$$

Where each $\hat{f}_{k}^{b}(x)$ is a tree updated by perturbing the previous tree for that position in the ensemble.

Implications:

BART’s random perturbation mechanism guards against overfitting and local minima by continually exploring new tree structures, rather than fitting residuals as closely as possible.
BART provides not only a point estimate but also a distribution of predictions, allowing for uncertainty quantification.
The process can be viewed as a Markov chain Monte Carlo algorithm sampling from the posterior distribution over possible ensembles.

Key Differences and Similarities

Bagging and Random Forests:
Grow trees independently using random samples (bagging), with random forests introducing additional randomness at each split.
Boosting:
Builds trees sequentially, each correcting the residuals of the ensemble so far, but risks overfitting without shrinkage.
BART:
Grows trees sequentially, but instead of fitting new trees, it perturbs existing ones in a Bayesian way, robustly exploring the model space and providing uncertainty measures.
