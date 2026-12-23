---
title: "Document Classification"
tags:
  - data-science
  - statistical-inference
  - deep-learning
maturity: budding
source: index.rmd L4318-4868
---


What Is Document Classification?
Document classification is a process where we train a computer to look at a piece of text (like a review, email, tweet, or news article) and decide what kind of document it is or what it’s about. For example, the computer could figure out whether a review is positive or negative (sentiment analysis), or what topic a news article is about.
Example Scenario (Generalized)
Imagine you have lots of customer reviews for a product. You want a program to automatically decide if each review is positive ("I love this!") or negative ("I hate this!"), instead of reading them all yourself.

The Challenge With Text

Text is messy: People use different words, slang, make spelling mistakes, or write reviews of different lengths.
We need to turn text into numbers: Computers work with numbers, so we need a way to convert words into a format a computer can understand and use to make predictions.


Featurization: Turning Text into Numbers
Featurize means to create a set of "features" (predictors) from the text. Think of features as ingredients in a recipe: each ingredient has a quantity, and the combination determines the final dish (or, for us, the classification).
The Bag-of-Words Model
This is the most basic and common way to featurize text:

Dictionary: Make a list of the most common words in your collection of documents (like the top 10,000 words).
Feature Vector: For each document, make a list that is as long as the number of words in the dictionary.

Each position in the list represents a word.
If the word is present in the document, put a 1 in that position; if it’s not, put a 0.


Binary Vector: Because we only care about presence/absence (1 or 0), this is called a binary feature vector.

Example (No Real Values)
Suppose your dictionary is ["dog", "cat", "happy", "sad"]. For the review "I am happy with my dog", your feature vector would look like:

"dog": 1 (present)
"cat": 0 (not present)
"happy": 1 (present)
"sad": 0 (not present)

So, your document becomes [1, 0, 1, 0].

Dealing With Document Length

Reviews can be short or long. By using the bag-of-words, every document gets a vector of the same length (equal to the dictionary size), regardless of how many words are in the review.
Sometimes, very rare words or words not in the dictionary are marked as "unknown" (UNK).


The Feature Matrix (Big Table of Numbers)

If you have 25,000 reviews and use the top 10,000 words in your dictionary, you get a big table (called a "matrix") with 25,000 rows (one for each review) and 10,000 columns (one for each word).
Each entry is 1 if the word is in that review, or 0 if it isn’t.
Sparse Matrix: Most entries are 0, because most reviews use only a small number of words from the dictionary. This makes the matrix "sparse," and there are special ways to store it efficiently.


What Models Are Used?
Two main types of models are mentioned:


Lasso Logistic Regression

A mathematical model for predicting if something is in one category or another (for example, positive or negative).
Uses a technique called "regularization" to avoid overfitting (memorizing the training data rather than learning general rules).
In the plot, the x-axis shows $-\log(\lambda)$, which is related to how much regularization is used. A higher $\lambda$ means more regularization.
Neural Network (Two Hidden Layers)

A model inspired by the brain, with layers of "neurons" that learn to recognize patterns in the data.
The x-axis in the neural network plot shows "epochs," which are the number of times the model has seen all the training data.



Both types of models try to find patterns between the presence or absence of words and the sentiment (positive or negative) of the review.

Accuracy and Overfitting

Accuracy: The fraction of documents the model correctly classifies.
Overfitting: When a model does very well on the training data but not on new, unseen data.
Both models in the example achieve about 88% accuracy on test data, even though their training accuracy (how well they fit known data) can be higher.


Mathematical Formulas Explained
Logistic Regression for Two Classes
The formula given is:

$$
\log \left(\frac{\operatorname{Pr}(Y=1 \mid X)}{\operatorname{Pr}(Y=0 \mid X)}\right) = Z_{1} - Z_{0}
$$

- This formula calculates the "log-odds" of the document being in class 1 (for example, positive) versus class 0 (negative).
- $\operatorname{Pr}(Y=1 \mid X)$ means the probability that the sentiment is positive, given the features $X$ (the presence/absence of words).
- $Z_1$ and $Z_0$ are scores the model calculates for each class.
- The bigger $Z_1$ compared to $Z_0$, the more likely the document is positive.

Expanded, it becomes:
$$
= (\beta_{10} - \beta_{00}) + \sum_{\ell=1}^{K_2} (\beta_{1\ell} - \beta_{0\ell}) A_{\ell}^{(2)}
$$
Here, $\beta_{10}$ and $\beta_{00}$ are coefficients (numbers the model learns).
The sum adds up contributions from each "hidden" feature the model finds.

Limitations of the Bag-of-Words Model


Ignores context: It only cares whether a word is present, not what words are next to it.


Bag-of-n-grams: To add some context, we can count pairs (2-grams), triples (3-grams), etc., of words that appear together.

Example: "not good" (negative) is different from "good" (positive).



Sequence models: More advanced models look at the order of all words, not just which words are present.

TSV_TABLE{"value":"Concept"}	{"value":"Simple Explanation"}	{"value":"Why It Matters"}
{"value":"Bag-of-Words"}	{"value":"Turn each document into a list of 1s and 0s for each word"}	{"value":"Lets the computer handle text as numbers"}
{"value":"Sparse Matrix"}	{"value":"Most entries are 0, only a few are 1"}	{"value":"Efficient to store and process"}
{"value":"Lasso Logistic Regression"}	{"value":"A model that predicts categories and avoids overfitting"}	{"value":"Finds the most important words"}
{"value":"Neural Network"}	{"value":"Model inspired by the brain, with layers that find patterns"}	{"value":"Can learn complex relationships"}
{"value":"n-grams"}	{"value":"Pairs or groups of words that appear together"}	{"value":"Adds some context to the analysis"}
END_TSV_TABLE

General Scenario (No Specific Values)

Gather a set of documents (like reviews), each labeled by their type or sentiment.
Build a dictionary of common words (or word pairs).
For each document, record whether each word (or word pair) in the dictionary is present.
Organize the data in a big table (matrix), where each row is a document, and each column is a word.
Train a model (such as logistic regression or a neural network) on this data.
Use the model to predict the label of new documents, based on which words they contain.



## Reccurent Neural networks

What Are Recurrent Neural Networks (RNNs)?
Key Idea

Many types of data are sequential: the order of the data matters.
RNNs are a type of neural network designed specifically to work with sequential data.

Why Does Sequence Matter?
Think of things like:

Sentences or reviews: The meaning depends on the order of words.
Weather data: Today’s temperature depends on previous days.
Stock prices: Tomorrow’s price is related to past prices.
Speech/music/handwriting: Each sound or letter depends on what came before.


Examples of Sequential Data

Text: Reviews, articles, tweets—RNNs can help figure out the sentiment or meaning by looking at the order of words.
Weather/time series: Predicting future weather using past measurements.
Finance: Predicting future stock prices from past prices.
Audio: Recognizing speech or music by analyzing sequences of sounds.
Handwriting: Turning handwritten digits or words into digital text (optical character recognition).


How Does an RNN Work?
The Structure

The input is a sequence: $X = \{X_1, X_2, ..., X_L\}$
    - Each $X_\ell$ is a part of the sequence (e.g., a word, a time step).
The RNN processes each item in the sequence one at a time, in order.
At each step, it keeps track of what it has seen so far (its "memory").

Schematic


At each time step $\ell$, the RNN:

Takes the current input $X_\ell$.
Combines it with its previous "memory" or activation $A_{\ell-1}$.
Produces a new activation $A_\ell$.
Optionally, outputs a prediction $O_\ell$.



Usually, only the final output $O_L$ is used (e.g., overall sentiment for a review).
Diagram Explanation

The left side of the diagram is a compact way to show the entire network.
The right side “unrolls” the network to show what happens at each step.

Mathematical Details
Representing the Sequence

Each input $X_\ell$ can be a vector, such as a "one-hot" encoding (a way to represent words using 0s and a single 1).
The sequence is processed one step at a time: $X_1$, then $X_2$, etc.

The Hidden Layer (Activations)
At each time step $\ell$, the RNN computes a new activation value for each hidden unit in the network:
$$
A_{\ell k} = g \left( w_{k0} + \sum_{j=1}^{p} w_{kj} X_{\ell j} + \sum_{s=1}^{K} u_{ks} A_{\ell-1,s} \right)
$$
Let's break this down:

- $k$ indexes the hidden units (there are $K$ of them).
- $w_{kj}$: weights connecting the input $X_{\ell}$ (with $p$ features) to the hidden unit.
- $u_{ks}$: weights connecting the previous hidden activations to the current ones.
- $g(\cdot)$: activation function, like ReLU, which adds non-linearity (makes the network more powerful).
- $w_{k0}$: bias term (extra number added in).
- $X_{\ell j}$: the jth component of the input at step $\ell$.
$A_{\ell-1, s}$: the sth hidden activation at the previous step.

Big picture: Each hidden activation at step $\ell$ combines information from the current input and the hidden activations from the previous step.
The Output
At each step, you can compute an output:
$$
O_{\ell} = \beta_0 + \sum_{k=1}^{K} \beta_k A_{\ell k}
$$

- $\beta_0$: output bias term.
- $\beta_k$: weights for each hidden activation.

Usually, only the final output $O_L$ (after the last element in the sequence) is used for prediction.
Weight Sharing

The same weights ($\mathbf{W}, \mathbf{U}, \mathbf{B}$) are used at every step. This is called weight sharing.
This allows the RNN to process sequences of any length, reusing what it has learned at each step.


Training the RNN

The goal is to adjust the weights ($\mathbf{W}, \mathbf{U}, \mathbf{B}$) to minimize the difference between the predictions and the actual values.
For regression (predicting numbers), the loss for a single example is:
$$
(Y - O_L)^2
$$


where $Y$ is the true value, and $O_L$ is the prediction at the end of the sequence.

For a dataset with n examples, the total loss is:

$$
\sum_{i=1}^{n} (y_i - o_{iL})^2
$$

where $y_i$ is the true value for the ith sequence, and $o_{iL}$ is its predicted value.
Why Use RNNs?

RNNs remember what has happened before in a sequence, which helps them make better predictions about what comes next or the overall meaning.
They are suited to tasks where order and context are crucial (unlike models that treat each data point independently).


When Are Intermediate Outputs Used?

Sometimes, you want an output at every step (for example, translating each word in a sentence to another language).
Other times, only the final output is needed (like predicting if a review is positive or negative after reading the whole thing).


Generalized Scenario

You have a dataset where the order of items matters (e.g., words in a review, daily temperatures, notes in music).
You represent each item in the sequence as a vector (for example, a "one-hot" vector for a word).
An RNN processes each item in order, updating its "memory" at each step.
At the end, the RNN uses all the information it has seen to make a prediction (or, if needed, makes predictions at each step).
The RNN is trained by adjusting its weights to make its predictions as close as possible to the correct answers, over many examples.



### Sequential Models for Document Classification

Sequential Models for Document Classification: The Big Idea
We want a computer to read a document (like a movie review) and predict something about it (like whether it's positive or negative). The earlier approach, the bag-of-words, ignored word order. Now, we want to use the actual sequence of words as they appear to make our prediction.

The Dimensionality Challenge: Why Not Just Use One-Hot Vectors?
One-hot encoding is a way to represent each word as a long list (vector) of 0s and a single 1. For example, if your dictionary contains 10,000 words, the word "cat" might be represented by a vector where the 4,512th entry is 1, and the rest are all 0. Every word gets its own spot in this long list.
Problem: This is very inefficient.

Each word is a huge list of mostly zeros.
With a big dictionary, it takes a lot of memory and computation.


Solution: Word Embeddings
Instead of one-hot vectors, we use embeddings to represent each word as a much shorter list of numbers (for example, a list of 50 or 100 numbers instead of 10,000). These numbers capture information about the meaning and usage of the word.
Embedding Space

Every word is mapped to a location in a lower-dimensional space (embedding space).
Similar words (like synonyms) end up close to each other in this space.
Each word's embedding is a vector of real numbers (not just 0s and 1s), and none are typically zero.

How Embeddings Are Used

We construct a big matrix $\mathbf{E}$, where each column represents one word in the dictionary, and each row represents one of the embedding dimensions.

The shape of $\mathbf{E}$: $m \times D$ (where m is the number of embedding dimensions, and $D$ is the dictionary size).
To get the embedding for a word, you look up its column in $\mathbf{E}$.

Where Do Embeddings Come From?
There are two main ways:

Learned During Training: The neural network learns the best embeddings for your specific task.
Pretrained Embeddings: You use a set of embeddings that were learned from a huge amount of text before, such as word2vec or GloVe. These embeddings can be kept fixed (weight freezing) or further adjusted during your training.


Practical Representation

Now, every document is represented as a sequence of embedding vectors (one for each word in the document).
If documents are of different lengths:

We pick a maximum length $L$.
Documents shorter than $L$ get padded (filled up) at the beginning with zeros, so all documents have the same length.

Feeding Into an RNN

Each document becomes a sequence of vectors: $X = \{X_1, X_2, ..., X_L\}$, with each $X_\ell$ an embedding vector.
The RNN reads these vectors one at a time, from the first word to the last.


The RNN Model
Structure

The RNN keeps a "hidden state" or memory as it moves through the sequence.
At each word, it updates its memory based on the current word and what it remembers from the previous words.
After reading the whole document, the RNN uses its final memory to make a prediction (like the sentiment).

Parameters

Embedding matrix E: Each word's embedding.
Weight matrices $\mathbf{W}, \mathbf{U}, \mathbf{B}$: Control how the RNN processes the sequence.

- $\mathbf{W}$: Connects input to hidden layer.
- $\mathbf{U}$: Connects previous hidden state to current hidden state.
- $\mathbf{B}$: Output layer weights.



The number of parameters depends on the embedding size, the number of hidden units, and the dictionary size.

Model Training and Performance

The model is trained to minimize the difference between its predictions and the true labels (using a loss function like squared error or cross-entropy).
More advanced RNNs, like LSTM (Long Short-Term Memory) networks, solve problems with remembering information from earlier in long sequences.
LSTM keeps two types of memory: short-term and long-term, allowing the model to remember important information for longer.


Results and Improvements

Simple RNNs can be outperformed by more advanced models like LSTM.
LSTM can improve accuracy, but they are slower to train.
The best models combine good embeddings, enough hidden units, and proper training.

Generalized Example (No Specific Values)
Suppose you want to classify any sequence where order matters (not just text—could be DNA, actions, etc.).

Build a dictionary of all possible items (words, actions, etc.).
Assign each item an embedding (a short vector of numbers).
For each input sequence, turn it into a list of embedding vectors.
Feed the sequence, one embedding at a time, into an RNN.
The RNN updates its memory each step, then uses its final state to make a prediction.
Train the RNN to minimize error on many labeled examples.


### Time Series Forecasting

1. What is Time Series Forecasting?
Time series refers to any data collected over time—such as daily stock trading volumes, temperatures over months, or website visits by the hour. The key thing is that the order of the data matters: what happens today depends on what happened yesterday (and maybe days before that).

2. Types of Data and Variables
In the example, three types of daily statistics are tracked:

Trading volume: How much is traded each day, relative to a recent average.
Return: How much a value (like a stock index) changes from one day to the next.
Volatility: How much prices move around, measured day by day.

Each day is represented by a group of these measurements.

3. Why is This Different from Other Problems?
Most data problems assume that each example is independent. In time series, this is not true:

Autocorrelation: Values close in time often look similar (for example, trading volume today probably looks a lot like yesterday).
Lag: The effect of a past value on the current value, measured by how many days apart they are.

This means that yesterday’s (or previous days’) values are useful for predicting today’s.

4. How Do We Build the Input for a Model?
To predict the value at a certain time (say, today), we use:

The values from the last several days (how many is a parameter you choose, called the lag).
All the types of measurements for each of those days.

Each prediction is based on a mini-sequence: a short stretch of recent days’ data, not the entire series at once.
Generalized Example:
Say you want to predict tomorrow’s temperature. You might use measurements from the last week (temperature, humidity, wind) as your input.

5. How Does the Model Learn?
For every day (after the first few used for the lag), you create a pair:

Input: The lagged window of past days’ data.
Target: The value you want to predict (for example, today’s trading volume).

You repeat this for each day in your dataset, creating many input/target pairs for training.

6. RNN Forecaster
An RNN (Recurrent Neural Network) is a model that is designed to learn from sequences—making it ideal for time series.

It processes each day’s data in order, keeping a kind of “memory” of what it has seen.
It can use not only the main variable you care about (like trading volume), but also other variables (like return and volatility) from the past.

Structure:

Input: A sequence of vectors (one for each day in the lag window, each containing all the variables for that day).
Output: The predicted value for the next day.


7. How Do We Evaluate the Model?
A common way to measure how well the model predicts is the $R^2$ (R-squared) statistic, which measures how much of the variation in the data the model can explain. Higher is better, with 1 being perfect.

8. Comparison With Other Models
a. Autoregression (AR)

A traditional, simpler method is autoregression: predicting today's value as a weighted sum of previous days' values.
The formula for an order-$L$ AR model (using the last L days) is:
$$
\hat{v}_t = \hat{\beta}_0 + \hat{\beta}_1 v_{t-1} + \hat{\beta}_2 v_{t-2} + \cdots + \hat{\beta}_L v_{t-L}
$$

- $\hat{\beta}_0$ is like a baseline, and each $\hat{\beta}_i$ tells how much the value from i days ago matters.
You can also add in lagged versions of other variables (like return or volatility) as extra predictors.

b. Feedforward Neural Network

Another model is a regular neural network that just takes all the lagged values as a single input vector ("flattening" the sequence), rather than stepping through them in order.
This model can capture more complex (nonlinear) relationships.


9. How Do These Models Compare?

All three types—AR, RNN, and feedforward neural network—can perform pretty well on time series forecasting.
The RNN and feedforward neural net can sometimes capture more complex patterns than AR, especially if the relationships are nonlinear.
However, the difference in performance might not be huge for some problems, depending on the data.


10. Improving the Models
Adding Day-of-Week Effects

Trading patterns often depend on the day of the week (e.g., more trades on Mondays or Fridays).
You can add a day_of_week variable to the model.

This is done by one-hot encoding: creating a set of binary (0 or 1) variables, one for each possible day.


This extra information helps all models do better, because it gives them a regular pattern to learn from.

Using LSTM (Long Short-Term Memory)

LSTM is a special type of RNN that remembers information for longer periods.
Using LSTM can sometimes lead to small improvements, especially when the effects of past days last a long time.


11. Practical Considerations

Picking how many past days (lag length) to use is important. Too few may miss important history; too many may add noise.
All these models need to be carefully trained and evaluated, often using separate data for testing (not used in training) to see if they generalize well.


### Summary of RNNs

Only the Beginning

The examples shown (like document classification and time series) are just the start. RNNs are powerful tools for handling any data where order matters.


There Are Many Advanced Variations of RNNs
1. Convolutional Networks for Sequences

Sometimes, instead of using an RNN, we can use a [[Data Science/Statistical Inference/Deep Learning/Convolution Neural Networks|convolutional neural network]] (CNN) designed for sequences.
In this approach, the sequence (like a row of word embeddings) is treated like a one-dimensional image.
A convolution filter (a small sliding window) moves along the sequence, looking for important patterns—like phrases or groups of words—regardless of where they appear.
This helps the model learn to recognize specific combinations of words or short sequences that are important for the task.

Analogy:

It's like scanning a sentence for a particular phrase or structure, no matter where it shows up.


2. Stacking Hidden Layers

The simple RNN described earlier had just one hidden layer (one memory being updated at each step).
Stacked RNNs: You can add more hidden layers, creating a deeper network.

The output of one layer (the sequence of activations, $A_\ell$​) becomes the input to the next hidden layer.


This allows the model to learn more complex and abstract patterns in the sequence.
Analogy:

Think of each layer as a different level of understanding, where each layer builds on what the previous one learned.


3. Bidirectional RNNs

In the standard RNN, the sequence is read from start to finish, using only the past to predict the future.
Bidirectional RNNs read the sequence both forwards and backwards.

They can use information from both earlier and later in the sequence to make better predictions.



Example:

Understanding the meaning of a word in a sentence often depends on both the words before and after it.


4. Sequence-to-Sequence ([[Data Science/Deep Learning/Sequence Analysis, Seq2Seq Models and Machine Translation|Seq2Seq]]) Models

Sometimes, you want your model to output a sequence, not just a single value.

Example: Translating a sentence from one language to another.


Seq2Seq models use two RNNs:

Encoder: Reads the input sequence and summarizes it into a "hidden state".
Decoder: Uses this hidden state to generate the output sequence (word by word).


The hidden units in these models are thought to capture the meaning of the whole input sequence, so they can generate meaningful outputs in a different order or language.


Why These Variations Matter

These enhancements let RNNs tackle more complicated problems, like:

Understanding the meaning of a document.
Translating languages.
Summarizing text.
Generating music or captions.




Training and Using RNNs Is Hard — But Software Helps

Training RNNs (finding the best settings for all their internal numbers) involves lots of calculations and can be slow even for powerful computers.
Luckily, modern software (like TensorFlow, PyTorch, [[Data Science/Deep Learning/9-19 Keras|Keras]]) handles most of the complexity for you.
This makes it possible for many people to use these powerful models without being experts in the math or programming behind them.


Everyday Use: Real-World Applications

Many tools you use daily, like Google Translate, use advanced versions of RNNs (and their descendants).
These models are built and trained by teams of experts, using huge amounts of data and computational power.
As a result, you get accurate translations and other language tools, even though the underlying models are incredibly complex.

Generalized Scenario
Imagine you want to solve any problem where the input is a sequence (words, actions, measurements) and the output could be a single result (like sentiment) or another sequence (like a translated sentence). By choosing and combining different RNN variations, you can build a model that:

Learns from the order and context of items.
Understands meaning across the whole sequence.
Can generate outputs that are also sequences, not just single labels.
