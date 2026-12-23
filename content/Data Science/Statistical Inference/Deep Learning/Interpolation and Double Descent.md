---
title: "Interpolation and Double Descent"
tags:
  - data-science
  - statistical-inference
  - deep-learning
maturity: budding
source: index.rmd L5439-5544
---


1. Bias-Variance Trade-off and the Classic “U-shape”
What is the bias-variance trade-off?

In machine learning, the bias-variance trade-off is a fundamental concept:

Bias is the error from making strong assumptions in your model (e.g., assuming a straight line when the true relationship is curved).
Variance is the error from a model being too sensitive to small fluctuations in the training data (i.e., it “wiggles” too much).


The best models are usually in the middle: not too simple (high bias, low variance) and not too complex (low bias, high variance).

Visualizing the trade-off:

Imagine plotting model flexibility (how complex the model is) on the x-axis, and error on new data (test error) on the y-axis.
Test error typically forms a U-shape:

Too simple: error is high (left side—high bias).
Just right: error is low (bottom of the U).
Too complex: error goes up again (right side—high variance).


Training error (error on the data used to fit the model) always goes down as flexibility increases—it never goes up.


2. Interpolating the Training Data

Interpolation means creating a model that fits the training data perfectly—training error is exactly zero.
Traditionally, this was considered bad, because the model could be just memorizing the training data, leading to very high test error (bad predictions for new data).


3. The Double Descent Phenomenon
What is double descent?

Recent research found that in certain cases, making your model even more flexible (even past the point where it can perfectly fit the training data) can sometimes make the test error go down again after a brief spike.
This is called double descent:

The test error curve goes down (left side of the U), then up (the classic rise in the U-shape), then down again (the “second descent”) as the model gets even more complex.



Why is it called “double descent”?

Because the test error first descends, then ascends, then descends again, instead of following a single U-shape.


4. Illustration with a Generalized Example
Suppose you want to predict a value Y based on some input X. Here's a generalized version of the scenario:
You collect some data: pairs of inputs $X$ and outputs $Y$.
You fit a model to this data using a method called a spline, which lets you adjust how “wiggly” the curve is (the number of wiggles or “degrees of freedom”).

Degrees of freedom ($d$): How many “knobs” the model has to fit the data—higher d means more wiggles.

Low degrees of freedom (small $d$): The fitted curve is smooth and may miss some details in the data.
Degrees of freedom equals the number of data points ($d = n$): The curve fits every data point exactly—zero training error (interpolates the data).
Degrees of freedom greater than number of data points ($d > n$): There are many ways to fit the data exactly, and the chosen solution is the “smoothest” one according to a mathematical rule (minimum-norm).

5. What Happens to Training and Test Error?

Training error: Drops to zero when the model becomes flexible enough to fit all data points (interpolation).
Test error:

Follows a U-shape for low to moderate flexibility.
Spikes up when interpolation is first reached—model becomes extremely “wiggly” and unstable.
Drops again when flexibility is increased even further and a “smooth” solution is chosen from among the many possible fits.



Visual summary from the figures:

With moderate flexibility, the model is not too wiggly and generalizes well.
At the interpolation threshold (model is just flexible enough to memorize the data), the model becomes unstable and test error spikes.
With even more flexibility, the model can interpolate smoothly, and test error can go down again.


6. Why Does This Happen?

At the interpolation threshold (model just fits the data), there’s often only one way to fit all points, and it’s usually very wild and unstable.
With even more flexibility, there are many ways to fit the data, so you can pick the smoothest one, which tends to generalize better.


7. Application to Neural Networks and Deep Learning

This “double descent” is not just for splines—it can happen in neural networks too.
When neural networks have a huge number of parameters (many layers, many units), they can fit the training data exactly (zero error).
Surprisingly, in some cases, these highly flexible networks still perform very well on new data (test set)—especially in “high signal-to-noise” problems (the pattern in the data is strong and clear).


8. Key Takeaways and Warnings

Double descent does not break the classic bias-variance trade-off; it just shows that the relationship between flexibility and error can be more complicated than a simple U-shape.
Most regularized methods do not show double descent: Regularization (like ridge or lasso) prevents the model from interpolating the data, so you don’t see this phenomenon.
Zero training error can sometimes be good (as with “[[Data Science/Statistical Inference/Support Vector Machines/index|support vector machines]]” or well-regularized neural networks), but it depends on the details—especially the signal-to-noise ratio.
In practice: It is usually safer and more reliable to use regularization, early stopping, and other techniques to avoid overfitting, rather than relying on double descent.
The shape of the error curve can depend on how you measure “flexibility”. Depending on your choice of x-axis (e.g., number of parameters, basis functions, etc.), the error curve may not always look like a U or double descent.


10. Final Summary

The classic wisdom is to avoid models that fit the training data perfectly, because they tend to perform poorly on new data (overfitting).
Double descent shows there are special cases (especially with neural networks and splines) where making the model even more flexible can make test error go down again, provided the model picks a smooth solution among many possible fits.
Regularization, early stopping, and smoothness constraints are better-understood and safer ways to get good test error, and are widely used in practice.
The bias-variance trade-off is still important and should always be kept in mind. Double descent is a fascinating phenomenon, but not a rule to replace the basics of model selection and regularization.
