---
title: "SVM with More than Two classes"
tags:
  - data-science
  - statistical-inference
  - support-vector-machines
maturity: budding
source: index.rmd L3269-3367
---


SVMs With More Than Two Classes
Binary Versus Multi-Class Classification
Until now, the discussion of support vector machines (SVMs) has focused exclusively on binary classification—distinguishing between two classes (for example, “yes” vs. “no”, “disease” vs. “no disease”, “cat” vs. “dog”). In binary SVM, a single separating hyperplane is learned, separating the two classes as well as possible (with a margin).
However, in many real-world problems, you must classify observations into one of $K$ classes, where $K > 2$. For example, classifying images as “cat”, “dog”, or “rabbit” means $K = 3$.
The Challenge
SVMs are naturally constructed for two-class separation. There is no single hyperplane that can, in general, simultaneously separate more than two classes. Thus, to use SVMs for multi-class problems, we must adapt the approach.
Two Main Approaches: One-Versus-One and One-Versus-All


## One-Versus-One Classification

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


## One-Versus-All Classification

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
