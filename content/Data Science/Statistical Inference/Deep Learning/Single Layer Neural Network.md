---
title: "Single Layer Neural Network"
tags:
  - data-science
  - statistical-inference
  - deep-learning
maturity: budding
source: index.rmd L3543-3704
---


Input, Structure, and Output
A neural network processes an input vector of $p$ variables:

$$
X = (X_1, X_2, \ldots, X_p)
$$

and constructs a nonlinear prediction function:
$$
f(X)
$$

$$
f(X)
$$

to estimate or predict a response variable $Y$

What's unique about a neural network? While earlier models (trees, [[Data Science/Statistical Inference/Tree-Based Methods/Bagging, Random Forest, Boosting|boosting]], generalized additive models) also produce nonlinear predictions, a neural network is characterized by its specific architecture. The structure consists of layers of units: input, hidden, and output.

General Model
The neural network with a single hidden layer is described by:

$$
f(X) = \beta_0 + \sum_{k=1}^{K} \beta_k h_k(X)
$$

where $h_k(X)$ is the output or activation from the $k$th hidden unit.

But $h_k(X)$ itself is a nonlinear transformation of a linear combination of inputs:

$$
h_k(X) = g\left(w_{k0} + \sum_{j=1}^{p} w_{kj} X_j\right)
$$

where:

- $w_{k0}$ is a bias (intercept) term for unit k,
- $w_{kj}$ is the weight from input j to hidden unit k,
- $g(z)$ is a nonlinear activation function (specified in advance).

So, plugging this in, the model becomes:
$$
f(X) = \beta_0 + \sum_{k=1}^{K} \beta_k \, g\left(w_{k0} + \sum_{j=1}^{p} w_{kj} X_j\right)
$$

Step-by-Step Construction

1. Linear combination: For each hidden unit k, compute the weighted sum of the inputs plus a bias:

$$
    z_k = w_{k0} + \sum_{j=1}^{p} w_{kj} X_j
$$

2. Activation: Apply the activation function:
$$
    A_k = h_k(X) = g(z_k)
$$
3. Output layer: Output $f(X)$ is a linear combination of the activations:
$$
    f(X) = \beta_0 + \sum_{k=1}^{K} \beta_k A_k
$$

The activation function $g(z)$ introduces nonlinearity. Common choices:
Sigmoid (Logistic) Activation

$$
g(z) = \frac{e^z}{1 + e^z} = \frac{1}{1 + e^{-z}}
$$

- Smooth, S-shaped curve.
- Output between 0 and 1.
- Historically favored, especially for probability outputs.

ReLU (Rectified Linear Unit)

$$
g(z) = (z)_{+} = 
\begin{cases}
0 & \text{if } z < 0 \\
z & \text{otherwise}
\end{cases}
$$

Outputs zero for negative z, and linear for positive z.
Popular for modern deep neural networks due to efficiency and ease of optimization.

The Role of Nonlinearity

If g(z) is linear (e.g., g(z)=z), the entire network is a linear model of the inputs, no matter how many hidden units are used.
With nonlinear g(z):

The model can capture complex patterns, interactions, and nonlinearities.
The hidden units act as learned “basis functions” (see generalized additive models).

Explicit Example: Nonlinear Interaction
Suppose you have $p=2$ inputs, $X_1, X_2$, and $K=2$ hidden units with $g(z) = z^2$ (purely for illustration):
Let's denote weights:

$$
\begin{aligned}
\beta_0 &= 0 \\
\beta_1 &= \frac{1}{4} \\
\beta_2 &= -\frac{1}{4} \\
w_{10} &= 0, \quad w_{11} = 1, \quad w_{12} = 1 \\
w_{20} &= 0, \quad w_{21} = 1, \quad w_{22} = -1
\end{aligned}
$$

so: 

$$
h_1(X) = (0 + X_1 + X_2)^2 = (X_1 + X_2)^2
$$

$$
h_2(X) = (0 + X_1 - X_2)^2 = (X_1 - X_2)^2
$$

plut into the output:
$$
f(X) = \frac{1}{4}(X_1 + X_2)^2 - \frac{1}{4}(X_1 - X_2)^2 = X_1 X_2
$$

So, this network computes an interaction between features, a type of nonlinearity not directly available to linear models.


Fitting the Neural Network: Training

All parameters $\beta_0, ..., \beta_K, w_{10}, ..., w_{Kp}$ are learned from data.
For quantitative (regression) tasks, typically minimize the sum of squared errors:

$$
    \sum_{i=1}^{n} (y_i - f(x_i))^2
$$
For classification, other loss functions may be used (like cross-entropy).

Neural Network Terminology

Input layer: The original input features.
Hidden layer: Units that compute nonlinear transformations (activations) of linear combinations of the inputs.
Output layer: Produces the final output by combining the activations.
Weights: Parameters connecting inputs to hidden units $w_{kj}$, and hidden units to output $\beta_k$.

Biological Analogy

Hidden units are like “neurons”: if their activation $A_k$ is close to 1 (sigmoid), they “fire”; if close to 0, they are “silent”.

Application Example: Handwritten Digit Recognition

The MNIST dataset: Each image is a $28 \times 28$ grid of grayscale pixels ($p = 784$ input features).
Each pixel value is an integer from 0 (white) to 255 (black).
Neural networks excel at extracting complex patterns from such high-dimensional input data, learning multiple layers of nonlinear transformations to distinguish digits.

Why Nonlinear Activations Are Essential

Without nonlinearity: The output is just a linear function of the input, regardless of the number of hidden units.
With nonlinearity: The network can approximate highly complex functions, capture interactions, and fit intricate decision boundaries.
