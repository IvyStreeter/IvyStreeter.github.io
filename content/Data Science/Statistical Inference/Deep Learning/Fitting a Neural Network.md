---
title: "Fitting a Neural Network"
tags:
  - data-science
  - statistical-inference
  - deep-learning
maturity: budding
source: index.rmd L4976-5438
---


What Does "Fitting a Neural Network" Mean?

Neural network: A model inspired by the brain, made up of layers of "neurons" (units) connected by "weights" (parameters).
Fitting: Adjusting the parameters (weights and biases) so the neural network does a good job predicting the correct output (target) for each input in your data.


The Structure of a Simple Neural Network
Suppose you have:

Inputs: Several features for each data point (could be measurements, scores, etc.).
Hidden layer: A group of units, each doing a calculation based on the inputs.
Output: The final prediction from the network.

The Parameters
Weights ($w_{kj}$): Numbers that control how much each input influences each unit in the hidden layer.
Biases ($w_{k0}$, $\beta_0$): Extra numbers added to each unit's calculation, giving the model more flexibility.
Output weights ($\beta_k$): Each hidden unit's output is multiplied by a weight before being added up for the final prediction.

The Prediction Formula
The neural network makes a prediction for each input $x_i$ using:
$$
f(x_i) = \beta_0 + \sum_{k=1}^K \beta_k \, g\left(w_{k0} + \sum_{j=1}^p w_{kj} x_{ij}\right)
$$

Let's break this down:

- $x_{ij}$: The $j$-th feature of the $i$-th data point.
- $p$: The number of input features.
- $K$: The number of hidden units.
- $g(\cdot)$: An activation function (like ReLU or sigmoid), which adds nonlinearity.
- $\sum_{j=1}^p w_{kj} x_{ij}$: Weighted sum of inputs for the k-th hidden unit.
- $w_{k0}$: Bias for the $k$-th hidden unit.
- $\beta_k$: How much the k-th hidden unit's output contributes to the final prediction.
- $\beta_0$: Final bias added to the prediction.

General scenario:
Think of each hidden unit as a "mini-expert" looking at all the inputs and producing a signal. The network combines all these mini-experts' signals to make its final prediction.

The Training Objective: Minimizing Error
We want our predictions to be as close as possible to the real values for all data points. We measure this with the mean squared error (MSE):

$$
\frac{1}{2} \sum_{i=1}^{n}(y_i - f(x_i))^2
$$

- $y_i$: The true answer for data point i.
- $f(x_i)$: The neural network's prediction for i.
- $n$: Number of data points.

The goal is to find the values of all the weights and biases that make this error as small as possible.

Why Is Fitting Hard?

The error function can have many hills and valleys (it is "non-convex"), so there can be many possible "best" (minimum) points.

Local minimum: A point that is lower than all nearby points, but not necessarily the lowest possible.
Global minimum: The lowest point overall.


Neural networks have many parameters, making the landscape even more complicated.
The solution you find depends on where you start (your initial guess for the parameters).


How Is Fitting Done? [[Data Science/Deep Learning/9-12 Gradient Descent and Back Propagation|Gradient Descent]]
The Gradient Descent Algorithm

Start with an initial guess for all weights and biases (collectively called θ0).
Calculate the error (how far off the predictions are from the actual answers).
Change the parameters a tiny bit in the direction that makes the error go down (this is “going downhill”).
Repeat steps 2–3 until you can’t reduce the error any more or you detect overfitting.

In math:

$$
R(\theta) = \frac{1}{2} \sum_{i=1}^{n} (y_i - f_\theta(x_i))^2
$$

At each step, update θ to a new value that lowers $R(\theta)$.

Visual analogy:
Imagine you're on a hilly landscape (the error surface). Gradient descent is like walking downhill, always taking the steepest step down, until you reach a valley (minimum error).

Challenges: Local vs. Global Minimum

Sometimes you might get stuck in a "local minimum" (a valley that's not the lowest possible).
If you're lucky (or have a good starting point), you reach the "global minimum" (lowest valley).


Strategies to Make Fitting Work Better


Slow Learning:

Take small steps (small changes to parameter values) to avoid skipping over the lowest points.
Stop the process before the model starts fitting the noise in the data (overfitting).



Regularization:

Add a penalty to the error for having large weights or too many nonzero weights.
Two common types:

Lasso regularization: Pushes some weights to zero (simplifies the model).
Ridge regularization: Penalizes large weights (keeps them small).






Step-by-Step: Gradient Descent for Neural Networks

Initialize parameters:
Start with random values for all weights and biases ($\theta^0$), set $t = 0$.
Iterate:

Compute the error.
Calculate in which direction a small change will reduce the error the most ($\delta$).
Update parameters:$\theta^{t+1} = \theta^t + \delta$.
Repeat until the error doesn't go down anymore.

Illustration (from Figure 10.17)

The error function $R(\theta)$ can have multiple dips.
Gradient descent will take you from your starting point to the nearest dip.
Sometimes this is the global minimum (the lowest dip), sometimes it's just a local minimum (not as low as possible).



## Backpropagation

The Big Picture: Why Backpropagation?
When training a neural network, our goal is to find the set of parameters (weights and biases, collectively called $\theta$) that make the model's predictions as close as possible to the real answers for all examples in the training data. We measure "closeness" using a function called the objective or loss (for example, mean squared error, $R(\theta)$). The lower this number, the better our model is doing.
But how do we actually adjust the parameters to make this number smaller?

The Gradient: Our Direction Finder

The gradient is a mathematical tool that tells us, at any set of parameter values, which direction will make the objective (error) rise the fastest.
Since we want to reduce the error, we go in the opposite direction of the gradient.

Mathematically:

$$
\nabla R(\theta^m) = \left. \frac{\partial R(\theta)}{\partial \theta} \right|_{\theta = \theta^m}
$$

- $\nabla R(\theta^m)$: The gradient of $R$ at the current guess for parameters $\theta^m$.
- This is a vector: for each parameter in $\theta$, the gradient tells you how much increasing or decreasing that parameter will change the loss.

Updating the Parameters: Gradient Descent
To improve the model, we move from our current parameters $\theta^m$ to new parameters $\theta^{m+1}$ by taking a small step in the direction that most reduces the error:
$$
\theta^{m+1} \leftarrow \theta^{m} - \rho \nabla R(\theta^m)
$$

- $\rho$ (rho): The learning rate—a small number that controls how big a step we take.
If the learning rate is too big, we might "overshoot" the minimum; if it’s too small, learning will take a long time.

Why Does This Work?

If you imagine the error function as a landscape of hills and valleys, the gradient always points uphill.
By moving in the opposite direction, you go downhill, reducing the error.
If the gradient is zero (flat), you are at a minimum—hopefully the lowest (global minimum), but possibly just a local dip.


Calculating the Gradient: Chain Rule and Backpropagation
The Chain Rule

The objective function depends on the parameters in a complicated, layered way because of how neural networks are built.
To compute how changing any parameter affects the output, we use the chain rule from calculus, which breaks down the effect into steps, layer by layer.

Example: Calculating Derivatives
Suppose we have:

$$
R_i(\theta) = \frac{1}{2}\left(y_i - \beta_0 - \sum_{k=1}^K \beta_k g(w_{k0} + \sum_{j=1}^p w_{kj} x_{ij})\right)^2
$$

We want to know:

How does the loss change if we adjust $\beta_k$ (the output weight)?
How does the loss change if we adjust $w_{kj}$ (a hidden layer weight)?

1.  With respect to $\beta_k$:
$$
\frac{\partial R_i(\theta)}{\partial \beta_k} = -(y_i - f_\theta(x_i)) \cdot g(z_{ik})
$$

- $y_i - f_\theta(x_i)$: The residual (difference between true value and predicted value).
- $g(z_{ik})$: The output of the k-th hidden unit for input $i$.

2. With respect to $w_{kj}$:
$$
\frac{\partial R_i(\theta)}{\partial w_{kj}} = -(y_i - f_\theta(x_i)) \cdot \beta_k \cdot g'(z_{ik}) \cdot x_{ij}
$$

-$g'(z_{ik})$ : The derivative of the activation function (how sensitive it is at that point).
- $x_{ij}$: The j-th input for the i-th example.

These formulas show how the "blame" for an error gets distributed backwards through the network, from the output layer to each hidden unit, and then to each input connection.

The Backpropagation Algorithm: What’s Really Happening

Forward pass: Compute the predictions for all examples in the data using current parameter values.
Compute error: Measure how far off each prediction is (the residual).
Backward pass (Backpropagation):

Use the chain rule to pass the residuals backward through the network.
Calculate, for each parameter, how much changing it would have reduced the error.
This tells you the gradient for each parameter.


Update parameters: Take a small step for each parameter in the direction that most reduces the error.


Why Is This Called Backpropagation?

“Backpropagation” means propagating (passing) the error backward through the network, so every parameter gets its share of the blame (and can adjust itself to reduce future errors).


Why Is This Efficient?

Even for large networks, the chain rule lets us efficiently and systematically compute all the gradients with a small number of calculations—much faster than if we tried to do each one from scratch.


Generalized Scenario
Suppose you have any prediction problem (could be images, text, numbers, etc.):

Build a neural network model.
For each batch of training data, use backpropagation to figure out how to adjust each parameter to reduce the errors.
Repeat the process, gradually improving performance.





## Regulaization and Stochastic Gradient Descent

Gradient Descent in Practice

Gradient Descent is a process where the neural network slowly adjusts its parameters (weights and biases) to make better predictions.
It does this by repeatedly looking at how much its predictions differ from the correct answers (the error or loss), then nudging the parameters to reduce this error.

But in real life, especially with large datasets and big neural networks, some challenges arise:

1. Minibatches and Stochastic Gradient Descent (SGD)

When you have a huge amount of data, it's inefficient to look at every single example for every tiny adjustment to the parameters.
Instead, you can randomly pick a small group of examples (called a minibatch) and use just these to estimate how to update the parameters.
Doing this repeatedly, with new random minibatches each time, is called Stochastic Gradient Descent (SGD).

"Stochastic" means "random"—the updates are based on random samples.
This is now the standard approach for training deep neural networks.



Why use minibatches?

Faster updates: You don't have to wait to process all your data before making each tiny improvement.
Memory efficient: You only need to load a small part of the data at any time.
Adds a bit of randomness: This can help the model avoid getting stuck in a bad local minimum (a suboptimal solution).

General scenario:
Imagine you have thousands of photos for training an image classifier. Instead of adjusting your model after looking at every photo, you look at a handful (say, 128) at a time, learn from them, then move on to the next handful.

2. Regularization: Preventing Overfitting

Overfitting is when a model gets too good at matching the training data, but performs poorly on new, unseen data.
Regularization adds rules or penalties to the learning process so the model doesn’t become too complex or memorize the data.

Types of Regularization
a. Ridge Regularization (L2)

Adds a penalty term to the loss function: $\lambda \sum_j \theta_j^2$
Encourages the weights to stay small.
$\lambda$ is a tuning parameter that controls how strong the penalty is.

b. Lasso Regularization (L1)

Adds a penalty based on the sum of the absolute values of the weights.
Tends to push some weights all the way to zero, making the model simpler and easier to interpret.

c. Dropout

Randomly "drops out" (temporarily removes) some neurons during each training step.
Forces the network to not rely too heavily on any single connection, making it more robust.

See Figure 10.19:
On the left, every neuron is always connected.
On the right, some neurons (grey) are ignored in each training round, chosen at random.
d. Early Stopping

While training, watch how well the model does on a separate "validation" set (data not used for training).
If the validation error starts to increase (even as the training error keeps going down), stop training! This means the model is starting to overfit.


3. Training in Epochs

Epoch: One full pass over the entire training dataset.
In practice, you do many epochs, checking after each one how well the model is doing on the validation data.

Example:
If you have 48,000 training examples and use minibatches of 128, you’ll do about 375 minibatch updates in one epoch.

4. Putting It All Together: The Loss Function with Regularization
When training with regularization, the objective (loss) function might look like:

$$
R(\theta; \lambda) = \text{Loss from predictions} + \lambda \times \text{Penalty on weights}
$$

For example, in classification:
$$
R(\theta ; \lambda) = -\sum_{i=1}^{n} \sum_{m=0}^{9} y_{im} \log(f_m(x_i)) + \lambda \sum_j \theta_j^2
$$

The first part measures how well the model predicts the correct class (using log-likelihood).
The second part (multiplied by $\lambda$) discourages large weights.

5. Why These Tricks Matter

Minibatch SGD: Makes learning scalable and efficient for massive datasets.
Regularization (ridge, lasso, dropout, early stopping): Keeps models from becoming overly complex, improving their ability to generalize to new data.
Validation set: Used to decide when to stop training and how to set parameters like $\lambda$, without "cheating" by looking at the test set.

Generalized Scenario
If you’re training a neural network for any problem (speech recognition, image classification, forecasting, etc.):

Use minibatches to update parameters quickly and efficiently.
Apply regularization techniques (ridge, lasso, dropout, early stopping) to keep the model from overfitting.
Monitor performance on a validation set to decide when to stop and how to tune parameters.
Repeat over multiple epochs to improve the model.







## Dropout Learning

What is Dropout?
Dropout is a technique used in training neural networks to help the model generalize better and avoid "overfitting." Overfitting happens when a model becomes too specialized to the training data and fails to perform well on new, unseen data.

How Does Dropout Work?

When training a neural network, each layer has several "units" (neurons).
In dropout, for each training example (each time you feed data into the network while learning), you randomly turn off (drop out) a certain fraction (ϕ) of these units.
"Turning off" a unit means it does not participate in that round of learning: it acts as if it is not there at all for that training example.

Key Points:

Random selection: The units to drop out are picked at random, and this is done differently for every example during training.
Fraction dropped: If, for example, ϕ=0.5, then half the units in the layer are dropped out at each step.


Why Do We Use Dropout?

Prevents over-specialization: If the same units always work together, they can form "shortcuts"—relying on each other too much and not learning to work alone.
Forces robustness: Because a unit can't count on others always being there, it has to learn features that are useful on their own.
Regularization: Like other forms of regularization (such as ridge or lasso), dropout helps the network avoid fitting the training data too perfectly, improving its ability to generalize.


What Happens to the Remaining Units?

The units that are not dropped out are still active and contribute to the network's output.
To make up for the missing units, the outputs of the remaining units are scaled up by a factor of $\frac{1}{1-\phi}$.
For example, if half the units are dropped out ($\phi = 0.5$), the surviving units are each doubled in strength for that training step.

How is Dropout Implemented?

In practice, dropout is done by setting the outputs (activations) of the dropped units to zero during the forward pass.
This is done only during training. When making predictions on new data (testing), all units are used, but their outputs are scaled down to account for the training procedure.


Visual Example (Generalized)
Imagine a neural network as a team of people working together on a task:

Normally, everyone is always present.
With dropout, for each new project (training example), you randomly tell some people to stay home.
The people who show up have to work harder (their output is scaled up), and over time, everyone learns to be flexible and not rely too much on any single team member.

Generalized Scenario
If you are training a neural network (for images, text, forecasting, etc.):

For every training example, randomly pick some neurons to ignore (drop out).
The remaining neurons work harder to "cover" for the missing ones (by scaling up their outputs).
This random dropping out happens every time you show the network a new training example.
When you use the model for real predictions, all neurons are used, but their outputs are scaled down appropriately.




## Network Tuning

What is Network Tuning?
Network tuning refers to the process of adjusting various parts of a neural network and its training procedure to get the best possible results. This is also called "hyperparameter tuning," because most of these settings are not learned by the model itself—they are chosen by the person training the model.

Key Choices in Network Tuning
1. Number of Hidden Layers and Units per Layer

Hidden layers: These are layers between the input and the output. More layers can allow the network to learn more complex patterns.
Units per layer: Each layer contains several units (neurons). More units allow the network to capture more information at each layer.

Modern practice:
It’s now common to use many units per layer, sometimes even hundreds or thousands, because regularization techniques (like dropout or L2/L1 penalties) help prevent the network from becoming too complex and overfitting.

2. Regularization Tuning Parameters

Dropout rate ($\phi$): What fraction of units to randomly drop out during training. Common values are between 0.2 and 0.5, but it depends on the problem.
Lasso (λ, L1 regularization): Controls how strongly to push weights towards exactly zero, which can make the model simpler.
Ridge (λ, L2 regularization): Controls how strongly to keep weights small, which helps prevent the model from becoming overly flexible.

These values can be set differently for each layer to tailor the regularization to different parts of the network.

3. Details of Stochastic Gradient Descent (SGD)

Batch size: How many training examples you use to compute each update to the network. Small batch sizes make updates noisier but can help the model escape bad local minima.
Number of epochs: How many times you go through the entire training set. More epochs give the model more opportunities to learn, but too many can lead to overfitting.
Data augmentation: Techniques to artificially expand the training data by creating slightly altered versions (for example, rotating images, adding noise, etc.). This can help the model generalize better.


Why Do These Choices Matter?

Each of these settings can have a big impact on how well the model learns and how well it performs on new, unseen data.
There’s no one-size-fits-all answer—what works best depends on the data and the problem.


The Process of Tuning

Set initial values for all parameters (number of layers, units, regularization, etc.).
Train the network and evaluate its performance on a validation set (data not used for training).
Adjust the parameters (for example, try different dropout rates or batch sizes) and retrain.
Repeat until you find a combination that gives good results without overfitting.

This process often involves a lot of trial and error.

What Happens If You Tune Carelessly?

If you make the network too big and don’t use enough regularization, it will overfit—memorize the training data but fail on new data.
If you make it too small, it won’t have enough capacity to learn the patterns in the data.
If you tune too much based on the validation set, you can even start to overfit to that set!


Example (Generalized Scenario)
Imagine you’re building a neural network to classify images or predict sales:

You can choose to have 2 or 3 hidden layers, with dozens or hundreds of units per layer.
You set a dropout rate (how many neurons to ignore during each training step).
You pick a batch size (how many images/sales to use per update).
You train for a certain number of epochs (passes through the data).
You try different values for these choices, watching to see which combination gives the best performance on unseen data.
If you get great results on training but poor on new data, you increase regularization or decrease network size.
If your results are poor everywhere, you try making the network bigger, training longer, or tweaking the learning rate.


Tuning a neural network is a careful balancing act:

You want it big and powerful enough to learn patterns, but not so big it memorizes everything.
You use regularization, dropout, and careful training practices to keep it under control.
You experiment, measure, and adjust, always checking performance on data the model hasn’t seen before.
