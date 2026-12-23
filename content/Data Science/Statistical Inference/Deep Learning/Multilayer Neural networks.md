---
title: "Multilayer Neural networks"
tags:
  - data-science
  - statistical-inference
  - deep-learning
maturity: budding
source: index.rmd L3705-3821
---


Why More Layers?

A single hidden layer with enough units can approximate any function, but using more layers makes learning complex functions much more efficient and practical.
Modern neural networks (“deep learning”) often use many hidden layers, each with many units.

Example: Handwritten Digit Recognition (MNIST)
Each image is $28 \times 28 = 784$ pixels, so the input vector has 784 numbers (each pixel's gray level).
The output is a class label: which digit (0-9) the image represents.
The output is represented using one-hot encoding: a vector of 10 entries, with a 1 in the position for the correct digit and 0 elsewhere.
Example: Network Architecture

Input layer: 784 units (one per pixel).
First hidden layer: 256 units. Each unit computes a nonlinear function of a weighted sum of all 784 inputs.
Second hidden layer: 128 units. Each unit computes a nonlinear function of a weighted sum of all 256 outputs from the previous layer.
Output layer: 10 units (one per digit).

Mathematical Representation


First hidden layer:

$$
  A_k^{(1)} = g\left(w_{k0}^{(1)} + \sum_{j=1}^{p} w_{kj}^{(1)} X_j\right)
$$


for $k = 1, ..., 256$
Second hidden layer:

$$
  A_\ell^{(2)} = g\left(w_{\ell 0}^{(2)} + \sum_{k=1}^{256} w_{\ell k}^{(2)} A_k^{(1)}\right)
$$

for $\ell = 1, ..., 128$

Output layer:
$$
  Z_m = \beta_{m0} + \sum_{\ell=1}^{128} \beta_{m\ell} A_\ell^{(2)}
$$

for $m = 0, ..., 9$ (one per digit).

These Zm​ values are then passed through a softmax function to convert them to probabilities:
$$
  f_m(X) = \frac{e^{Z_m}}{\sum_{\ell=0}^9 e^{Z_{\ell}}}
$$

$$
  f_m(X) = \frac{e^{Z_m}}{\sum_{\ell=0}^9 e^{Z_{\ell}}}
$$

This guarantees all outputs are between 0 and 1 and sum to 1, so they can be interpreted as class probabilities.

4. Training and Loss for Classification


For classification, the loss function used is the cross-entropy (also called negative log-likelihood for multinomial logistic regression):

$$
  -\sum_{i=1}^{n} \sum_{m=0}^{9} y_{im} \log(f_m(x_i))
$$

Here, $y_{im}$ is 1 if observation $i$ is of class m, 0 otherwise; $f_m(x_i)$ is the predicted probability for class m on observation $i$.


The goal is to choose weights and biases to minimize this loss over all the training data.

5. Regularization: Preventing Overfitting
Neural networks can have a huge number of parameters (weights and biases), sometimes more than the number of training observations. This flexibility can cause overfitting: the model fits the training data perfectly but performs poorly on new, unseen data.
Two Types of Regularization


Ridge Regularization (L2 penalty):

Adds a penalty proportional to the sum of the squares of all the weights.
Encourages the network to keep weights small, which helps generalize better to new data.



Dropout Regularization:

During training, randomly “drops out” (sets to zero) a random subset of units on each update.
Forces the network to not rely too heavily on any single path through the network, improving robustness.

6. Example Applications and Datasets
MNIST

A classic dataset of handwritten digits (0–9), each image is 28×28 pixels.
The input vector has 784 features (pixel values).
The output is one of 10 classes, encoded as a one-hot vector.

CIFAR100

A dataset of colored images from everyday life, with 100 different classes (such as animals, vehicles, objects, etc.).
Each class might have images of different sizes, content, etc.
Neural networks are powerful enough to learn to distinguish many complex classes from raw pixel data.

7. Model Complexity and Parameter Counting

Neural networks can be very large. For example, the example network described has over 235,000 parameters (weights and biases), which is far more than the number of parameters in a typical logistic regression model.
If you have 60,000 training images and 235,000+ parameters, you must be careful to use regularization, or the network will “memorize” the training data instead of learning general patterns.

8. Summary of Mathematical Steps

Forward pass: Input is passed through each layer, applying linear transformations and then nonlinear activation functions.
Output: Final layer produces either a number (regression) or class probabilities (classification, via softmax).
Loss calculation: Compute error using squared error (regression) or cross-entropy (classification).
Training: Adjust weights and biases to minimize the loss, using optimization algorithms like [[Data Science/Deep Learning/9-12 Gradient Descent and Back Propagation|gradient descent]].
Regularization: Add penalties or use dropout to prevent overfitting.

9. Generalization to Any Problem

The described structure (input layer, several hidden layers, output layer; weights, biases, activations; nonlinear activation functions; cross-entropy or squared-error loss; regularization) can be adapted to any input/output problem.
For images, the input is all pixel values; for tabular data, it’s numerical or categorical features; for text, it can be word or character encodings.
