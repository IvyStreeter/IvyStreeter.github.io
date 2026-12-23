---
title: "When to Use Deep Learning"
tags:
  - data-science
  - statistical-inference
  - deep-learning
maturity: budding
source: index.rmd L4869-4975
---

Deep Learning: Where It Excels
Deep learning (using neural networks with many layers) has been very successful, especially in:

Image recognition (like identifying objects in photos, scanning X-rays, or reading handwriting).
Speech and language tasks (like translating text, generating speech, or summarizing documents).
Time series forecasting (predicting things that change over time, like weather or stock prices).

These successes are often reported in the news and scientific journals.

The Big Question: Should We Always Use Deep Learning?
With all the hype, it’s tempting to think we should use deep learning for every data problem. But the text argues that we shouldn’t discard older, simpler tools just because deep learning is popular.
To explore this, the authors revisit a classic regression problem: predicting the salary of a baseball player based on their past year’s performance.

The Example: Salary Prediction
Here’s the setup, generalized:

Goal: Predict a target value (like salary) using information from the past (performance stats, age, etc.).
Data: Each data point (player) has multiple features (variables).
Split: The data is split into a training set (to build the model) and a test set (to see how well the model works on new data).


Three Types of Models Compared
1. Linear Regression

What is it? A simple model that finds the best straight-line relationship between the input variables and the target.
How many “knobs” (parameters) does it have? One for each variable plus one for the overall level (the intercept).
How does it work? Adds up the variables, each multiplied by a learned weight.

2. Lasso Regression

What is it? A linear regression with a twist: it tries to set as many weights as possible to zero, keeping only the most important variables (feature selection).
Why? To avoid overfitting and make the model simpler and easier to interpret.
How is it tuned? Uses cross-validation: tries different levels of "push towards zero" and picks the best one on unseen data.

3. Neural Network

What is it? A much more flexible model with many “hidden” units (neurons) and nonlinear transformations (like ReLU, which outputs zero for negative numbers and the input itself for positive numbers).
How many parameters? Can have dozens, hundreds, or thousands of parameters, depending on its size.
How does it work? Each input is sent through layers of calculations, allowing the model to learn complex patterns.

TSV_TABLE{"value":"Model"}	{"value":"# Parameters"}	{"value":"Mean Absolute Error"}	{"value":"Test Set $R^2$"}
{"value":"Linear Regression"}	{"value":"few"}	{"value":"low"}	{"value":"high"}
{"value":"Lasso"}	{"value":"fewer"}	{"value":"lowest"}	{"value":"still high"}
{"value":"Neural Network"}	{"value":"many"}	{"value":"slightly higher"}	{"value":"still high"}
END_TSV_TABLE

All three models gave similar performance on the test data.
The simpler models were much easier and faster to fit.
The neural network needed much more tuning and trial-and-error to get reasonable results.


Interpretation and Simplicity

Linear models are easy to understand: you can look at the coefficients and see how much each variable contributes to the prediction.
Lasso regression helps even more by dropping unimportant variables (making the model “sparse”).
Neural networks are often called a “black box” because it’s hard to see what’s going on inside—hard to interpret which inputs matter most.


Occam’s Razor Principle
Occam’s razor says that when you have several ways to do something equally well, you should pick the simplest.

Simpler models are easier to explain, less likely to break if the data changes, and faster to use.


Selection Bias Warning

If you choose your best model by checking which one worked best on your training data, you might fool yourself. Always check the model’s performance on new (test) data that wasn’t used for model selection.


When Deep Learning is Really Useful

Large Datasets: Deep learning shines when you have huge amounts of data (thousands or millions of examples).
Complex Relationships: When the relationship between input and output is very complicated or nonlinear.
Interpretability Not Needed: If you don’t care about being able to explain exactly how the model works.


Practical Recommendations

Try the simple models first. If they work just as well, use them—they’re easier to explain, faster, and less likely to break.
Use deep learning when:

You have lots of data.
The problem is very complex (like image or speech recognition).
You don’t need to explain every prediction.


Always compare performance and complexity. Only use more complex models if they really give better results.


TSV_TABLE{"value":"Concept"}	{"value":"Explanation"}	{"value":"Why It Matters"}
{"value":"Linear regression"}	{"value":"Fits a straight-line relationship between variables and target"}	{"value":"Simple, interpretable, quick to fit"}
{"value":"Lasso"}	{"value":"Linear regression with variable selection"}	{"value":"Simplifies the model, avoids overfitting"}
{"value":"Neural Network"}	{"value":"Flexible, can capture complex relationships"}	{"value":"Needs more data, harder to interpret, more complex"}
{"value":"Occam’s razor"}	{"value":"Prefer the simplest model that works"}	{"value":"Reduces risk of overfitting, easier to explain"}
{"value":"Selection bias"}	{"value":"Picking a model based on the same data used for fitting"}	{"value":"Can give overly optimistic results"}
END_TSV_TABLE

Generalized Scenario
Whenever you need to predict an outcome (like price, score, or risk) from a set of features:

Start simple: Try linear or lasso models.
Compare performance: If a simple model works well, use it.
Try more complex models if needed: If the simple models aren’t good enough and you have lots of data, try a neural network or other advanced tool.
Balance accuracy, simplicity, and interpretability: Pick the model that gives the best tradeoff for your needs.
