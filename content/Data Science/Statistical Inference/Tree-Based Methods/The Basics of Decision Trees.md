---
title: "The Basics of Decision Trees"
tags:
  - data-science
  - statistical-inference
  - tree-based-methods
maturity: budding
source: index.rmd L555-940
---


Decision Trees are applicabile to both Regression and Classification problems.


## Regression Trees

Decision trees are a class of predictive modeling algorithms that partitions the predictor space (the set of all possible values of the input variables) into distinct and non-overlapping regions, using a sequence of decision rules based on the values of the input variables.

Each rule is based on the value of one input variable, and each split divides the data into two branches according to whether the rule is true or false.

In regression, the goal is to predict a numerical (continuous) response variable. The decision tree algorithm recursively splits the predictor space into regions by finding the value and variable that best separates the data to minimize prediction error. At each split (internal node), the data is divided based on whether the value of a particular predictor variable is less than or greater than/equal to a threshold. We can also use decision trees for predition.


## Prediction via Strartification of the Feature Space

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


### Pruning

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


## Classification Trees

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


## Trees Versus Linear Models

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



## Advantages and Disadvantages of Trees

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
Single trees may not capture subtle relationships between variables that more flexible or ensemble methods (like [[Data Science/Statistical Inference/Tree-Based Methods/Bagging, Random Forest, Boosting|random forests]], boosting, or even well-tuned linear models) can exploit.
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
