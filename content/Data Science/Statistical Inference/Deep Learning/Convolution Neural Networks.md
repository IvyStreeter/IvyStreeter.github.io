---
title: "Convolution Neural Networks"
tags:
  - data-science
  - statistical-inference
  - deep-learning
maturity: budding
source: index.rmd L3822-4317
---


What Are CNNs and Why Are They Important?
Convolutional neural networks are a special kind of neural network that have achieved huge success in image recognition and classification, especially since around 2010. They have become the main tool for tasks that involve images, such as recognizing objects in photos, identifying faces, or even self-driving car vision systems.
The Data: Images as Arrays

An image in a computer is made up of tiny dots called pixels. Each pixel has a value that represents its color and brightness.
For color images, each pixel usually has three numbers corresponding to red, green, and blue components (these are called “channels”).
For example, an image might be 32 pixels wide and 32 pixels tall. For a color image, every pixel has three numbers (for the three colors), so the image data forms a three-dimensional array:

The first two dimensions are the spatial dimensions (height and width: 32 x 32).
The third dimension is the channel (color): 3 (one for each color).


This three-dimensional array is called a feature map in the context of neural networks.

Datasets

Large datasets like CIFAR100 contain tens of thousands of images, each labeled with a class (e.g., “dog,” “cat,” “car,” “tree,” etc.).
The CIFAR100 dataset, for instance, has 60,000 images, organized into 100 different classes, grouped into 20 superclasses (like “aquatic mammals,” “flowers,” etc.).
Usually, there is a split into a training set (used to teach the network) and a test set (used to see how well the network learned).


How Do CNNs Work?
CNNs are designed to recognize patterns in images. They do this by mimicking the way humans look at images: by detecting small details (like edges or colors) and then combining these to identify larger patterns (like eyes, ears, or wheels), and finally recognizing whole objects (like a tiger, a car, or a dog).
Step-by-Step Feature Detection

Low-level features: The network first looks for simple patterns—edges, corners, blobs of color. These are very basic building blocks.
High-level features: It then combines these simple patterns to detect more complex shapes—like parts of objects (e.g., an eye, an ear, a wheel).
Whole object detection: By combining the presence of these parts, the network can figure out what object is in the image.

Analogy
Think of how a child learns to draw a face: first, they learn to draw circles and lines (low-level features), then they arrange them to make eyes, mouth, ears (higher-level features), and finally, the whole face (object recognition).

The Architecture: Convolution and Pooling Layers
A CNN is built from two main types of layers:
1. Convolution Layers

These layers scan small regions of the image (often called “filters” or “kernels”) and look for patterns.
Each filter is like a little template that slides over the image and checks how much the template matches the underlying pixels.
The filter’s job is to detect a specific feature (like an edge or a spot of color) wherever it appears in the image.

Mathematical Operation (Generalized)

For each position in the image, the filter computes a weighted sum of the pixel values covered by the filter. If the pattern matches, the output is high; if not, it’s low.
The same filter is used across the whole image, which allows the network to find the same feature no matter where it appears.

2. Pooling Layers

These layers reduce the size of the image representation, while keeping the most important information.
The most common pooling operation is “max pooling,” which splits the image into small regions and takes the maximum value in each region.
Pooling makes the network more robust to small changes in the image (like slight shifts or distortions).


Building a Hierarchy of Features

By stacking many convolution and pooling layers, the network can build up a hierarchy:

Early layers find basic patterns.
Middle layers combine these into more complex features.
Final layers recognize entire objects.


The network can learn to recognize, for instance, a tiger by first detecting stripes, colors, shapes of eyes and ears, and then combining these clues to decide “this is a tiger.”

Example from the Text

The figure in the text shows how a cartoon image of a tiger might be recognized by a CNN:

The network finds small features (edges, spots, curves).
It combines them to make compound features (eyes, ears).
These compound features are used to decide that the image is a tiger.




Why Are CNNs Special?

Shared weights: Each convolution filter is used across the whole image, dramatically reducing the number of parameters compared to a fully-connected network.
Translation invariance: Because the same filter is used everywhere, the network can recognize the same object even if it appears in a different part of the image.
Efficiency: By only connecting each output to a small region of the input, CNNs are much more efficient for images than standard neural networks.


Generalization to Any Similar Problem

Although CNNs are best known for image recognition, the same principles can be applied to any data that has a spatial or sequential structure (for example, audio signals, time series, or even text).
The key is the ability to detect local patterns and then build up more complex understanding through a hierarchy of layers.


Summary of Key Concepts and Mathematical Steps

Input: An image is represented as a 3D array (height x width x channels).
Convolution layers: Slide filters over the image, detect local patterns.
Pooling layers: Reduce the size of the representation, keep important features.
Hierarchical learning: By stacking layers, learn increasingly complex features.
Final classification: Use the learned features to assign the image to a class (like “tiger” or “car”).
Training: Adjust the filters and other weights to improve accuracy on labeled images.


## Convolution Layer

What Is a Convolution Layer?
The Big Picture
A convolution layer is a fundamental building block in convolutional neural networks (CNNs), which are used to process images and other data with a grid-like structure. The main role of a convolution layer is to look for patterns or features (like edges, lines, textures, or shapes) in small regions of an image, and to do this across the whole image.
Convolution Filters: Pattern Detectors

The convolution layer is made up of many convolution filters (also called “kernels”).
What is a filter? Think of a filter as a small square or rectangle of numbers. Each filter is like a tiny template that is designed to detect a specific pattern in part of the image.

For example, one filter might detect horizontal edges (like the boundary between a tiger’s stripe and its fur), another might detect vertical edges, and others might look for corners or spots.


How does a filter work? The filter is slid (or “scanned”) over the image, one small patch at a time.

In each position, the filter checks how much the local region of the image matches the pattern encoded in the filter.



The Convolution Operation: Multiply and Add

At each position, the filter and the corresponding patch of the image are multiplied element-wise (each number in the filter is multiplied by the corresponding number in the image patch).
All these products are then added up to get a single number for that location.
This process is called a convolution.

Example (Generalized):
Imagine you have a small image patch and a filter, both as tiny grids of numbers. If the numbers in the image patch and the numbers in the filter “match up” (meaning the pattern is present), the result will be a large number (high score). If they don’t match up, the result will be smaller.
This multiplication-and-adding is done for every position in the image, so that for every location, we get a score that tells us how much the pattern in the filter is present there.
Output: The Convolved Image (Feature Map)

After the filter has scanned the entire image, we get a new “image” (called a feature map or convolved image) that shows where the filter’s pattern was found most strongly.
If you have multiple filters, you get multiple feature maps, each highlighting a different kind of pattern in the original image.


Mathematical Example (Accessible Explanation)
Suppose you have an image represented as a grid of numbers (imagine a 4x3 matrix for simplicity):

$$
\begin{bmatrix}
a & b & c \\
d & e & f \\
g & h & i \\
j & k & l
\end{bmatrix}
$$

And you have a filter that is a smaller grid, say 2x2:
$$
\begin{bmatrix}
\alpha & \beta \\
\gamma & \delta
\end{bmatrix}
$$

To apply the filter:

1. Place the filter on the top-left of the image.
2. Multiply corresponding numbers together and add them up:
     - For the top-left 2x2 patch: $a\alpha + b\beta + d\gamma + e\delta$
3. Move the filter one step to the right, and repeat for the next 2x2 patch: $b\alpha + c\beta + e\gamma + f\delta$
4. Continue this process for every possible location where the filter fits in the image.
5. The result is a new, smaller grid (the “convolved image”), where each value represents how much the filter's pattern was found at that spot.

The size of the convolved image is smaller than the original, because the filter can only be centered on regions where it fully fits within the image.

Why Is This Useful?

Highlighting features: If a region of the image is similar to the filter’s pattern, the result at that location will be high. This means the filter has “found” its pattern there.
Detecting local patterns everywhere: By scanning the filter across the whole image, the convolution layer can detect where patterns like edges, corners, or textures occur, no matter where they are in the image.


Multiple Filters, Multiple Channels

In practice, images have multiple color channels (red, green, blue), so each filter actually has weights for each channel.
If you use K different filters, you get K output “feature maps”—think of these as new layers of information that capture different patterns.


Applying Nonlinearity

After the convolution, it’s common to apply a nonlinear activation function (like ReLU, which outputs the value itself if it’s positive or zero otherwise) to the result. This helps the network capture more complex patterns.


Summary (No Steps Skipped)

The convolution layer is a pattern detector, scanning for specific features in an image.
Each filter is a small matrix of numbers, designed to find a particular local pattern.
The filter is slid across the image, and at each location, the corresponding values are multiplied and summed.
The output is a new image (feature map) showing where the pattern was detected.
Many filters can be used at once, each producing its own feature map.
This process is the foundation of how CNNs “see” and interpret image data.


## Pooling layers

What Is a Pooling Layer?
A pooling layer is a special type of layer used in convolutional neural networks (CNNs) to make the information from an image more manageable and to help the network focus on the most important features. Pooling layers take a large image or feature map and summarize it, creating a smaller version that keeps only the most significant information.

Why Do We Need Pooling?

Reduce size: Images and feature maps can be very large. By shrinking them, pooling makes computations easier and faster, and helps prevent the network from overfitting (memorizing details that are not important).
Preserve important features: Pooling keeps the most important features while discarding less relevant or redundant information.
Location invariance: Pooling helps the network recognize features even if they move a little in the image. For example, a cat’s eye might be in a slightly different spot in two pictures, but pooling helps the network still recognize it.


What Is Max Pooling?
Max pooling is the most common kind of pooling. Here’s how it works:

Divide the image into blocks: The image (or feature map) is divided into non-overlapping small blocks, usually 2x2 squares.
Find the maximum in each block: For each block, look at all the numbers (which might represent brightness, color, or the presence of a feature) and keep only the largest number.
Create a new, smaller image: The collection of these maximum values forms a new, smaller image.


Step-by-Step Example
Suppose you have this 4x4 grid of numbers (could be pixel values or feature activations):

$$
\begin{bmatrix}
1 & 2 & 5 & 3 \\
3 & 0 & 1 & 2 \\
2 & 1 & 3 & 4 \\
1 & 1 & 2 & 0
\end{bmatrix}
$$

Let’s apply max pooling with 2x2 blocks:
Block 1 (top-left):
$$
\begin{bmatrix}
1 & 2 \\
3 & 0
\end{bmatrix}
$$

Maximum is 3.
Block 2 (top-right):

$$
\begin{bmatrix}
5 & 3 \\
1 & 2
\end{bmatrix}
$$

Maximum is 5.
Block 3 (bottom-left):

$$
\begin{bmatrix}
2 & 1 \\
1 & 1
\end{bmatrix}
$$

Maximum is 2.
Block 4 (bottom-right):

$$
\begin{bmatrix}
3 & 4 \\
2 & 0
\end{bmatrix}
$$

So, after max pooling, the output is a 2x2 grid:
$$
\begin{bmatrix}
3 & 5 \\
2 & 4
\end{bmatrix}
$$

What Does This Achieve?

Compression: The original 4x4 grid becomes a 2x2 grid—a much smaller summary.
Highlighting important features: If any value in a block is large (for example, if a certain edge or pattern is detected strongly in that area), that value will be preserved in the summary.
Location invariance: It doesn’t matter exactly where the large value is within the block; as long as it’s there, it will be kept. So if a feature shifts a little within the block, it’s still recognized.


Other Types of Pooling
While max pooling is most common, there are other pooling methods:

Average pooling: Takes the average of all the values in the block.
Min pooling: Takes the minimum value in the block.
But max pooling tends to work best for most image tasks, as it preserves the strongest responses.


Why Is Pooling Important in Neural Networks?

Faster computation and less memory: Smaller images/feature maps mean the next layers have less work to do.
Helps generalization: By summarizing, pooling prevents overfitting to tiny details, helping the model recognize features even if they are not in exactly the same place in every image.
Used after convolution: Typically, pooling is applied after convolution layers to further distill the detected features.


Summary (No Steps Skipped)

A pooling layer reduces the size of an image or feature map by summarizing local regions (blocks).
Max pooling keeps the largest value in each block.
This makes the data smaller, more manageable, and helps the network focus on the most important features, with some tolerance for small shifts or changes in position.
The process is repeated for every block, creating a new, smaller summary image or feature map.


## Architecture of a convolution neural network

What is a Convolutional Neural Network (CNN)?
A convolutional neural network (CNN) is a type of machine learning model that is especially good at recognizing patterns in images. For example, it could look at a picture and recognize if it is a cat, a dog, or a car.

The Structure of a CNN
1. Input Layer

This is where the image goes into the network.
Images are made up of pixels, and in color images, each pixel has three numbers (one for red, one for green, one for blue).
For a standard color image, think of it as a 3D block: height × width × number of colors (channels).

For example, a 32 × 32 color image has shape 32 (height) × 32 (width) × 3 (channels).




2. Convolution Layer

This is the main building block of a CNN.
Imagine a small window (called a filter or kernel) sliding over the image and looking at a few pixels at a time.
Each filter looks for a specific pattern, like edges or textures.
The result of applying one filter is a new 2D image called a “feature map.” If you use several filters, you get several feature maps, stacked together as a 3D block.

Example:

If you have 6 filters and each filter scans a 32 × 32 image, you get 6 new 32 × 32 images (feature maps).
The number of filters = number of output “channels.”

Analogy:

Filters in CNNs are like different colored glasses, each highlighting a different feature in the image.


3. Pooling Layer

This layer reduces the size of the feature maps, making the network faster and helping it focus on the most important information.
The most common pooling method is "max-pooling," which keeps the largest number in each small region.
For example, a 2 × 2 max-pool looks at every 2 × 2 block and only keeps the biggest number from each block.
This reduces the height and width by half (so a 32 × 32 feature map becomes 16 × 16 after 2 × 2 pooling).

Why Pooling?

It makes the network smaller and more efficient.
It helps the network be less sensitive to small changes in the image (like if an object moves a little).


4. Repeating Layers

It’s common to repeat convolution and pooling layers several times.
After each pooling, the image gets smaller, but we often use more filters to capture more complex patterns.


5. Flattening

After several convolution and pooling layers, the 3D block of numbers (feature maps) is flattened into a long list.
This step is like unrolling the block into a single row.


6. Fully Connected Layer

This layer works like a traditional neural network.
Each number from the flattened list connects to every “neuron” in this layer.
The last fully connected layer outputs one number for each class (for example, 100 numbers if there are 100 categories to choose from).


7. Output Layer and Softmax

The final layer uses a function called “softmax” to turn the output numbers into probabilities.
For example, if there are 100 categories, the softmax function makes sure the output numbers add up to 1 and represent the likelihood of the image being in each category.

Formula for Softmax:
If the last layer gives numbers $z_1, z_2, ..., z_{100}$, the softmax probability for class $j$ is:

$$
\text{softmax}(z_j) = \frac{e^{z_j}}{\sum_{k=1}^{100} e^{z_k}}
$$

- $e$ is a mathematical constant (about 2.718).
- This formula makes the biggest $z_j$ turn into the highest probability.

Data Augmentation

Sometimes, to help the network learn better, we make small changes to the training images (like rotating, shifting, or adding blur).
This creates new, slightly different images from the original ones but keeps the same label.
It helps the network not get fooled by small changes and “regularizes” the learning, making it perform better on new images.


Common Scenario Generalized
Imagine you want a computer to tell if a photo is of a dog or a cat. You use a CNN:

The image goes in.
The network uses filters to scan for features (like fur, ears, noses).
After several steps of reducing and combining features, the network makes a guess—dog or cat.

This is the same process, regardless of whether you are classifying animals, vehicles, or any other objects in pictures.



## Data Augmentation

What is Data Augmentation?

Data augmentation is a powerful trick used when training computer models to recognize images.
The idea is simple: you take each original training image and create many new, slightly altered versions of it.
These changes are made in such a way that a human would still recognize the object in the image, but the computer now has more examples to learn from.

Why Do We Augment Data?

The goal is to increase the variety of images available for training, without needing to actually collect more real-world data.
This helps the model learn to recognize objects even if they look a bit different, which is important because objects in real life can appear in many ways (different positions, lighting, or sizes).

How is it Done?

Distortions (changes) commonly used include:

Zoom: Making the object appear closer or farther.
Shift: Moving the image left, right, up, or down.
Shear: Skewing the image diagonally.
Rotation: Rotating the image by small angles.
Flip: Flipping the image horizontally (like seeing a mirror image).


For example, if you have a picture of a cat, you can create new training images by flipping it, zooming in, or rotating it slightly.

What’s the Benefit?

Prevents Overfitting: If your model only ever sees perfect, unaltered images, it may learn to memorize those exact examples and not generalize to new, unseen images. Augmentation helps the model learn the important features that define an object, not just memorize.
Regularization: In machine learning, regularization is a strategy to prevent overfitting. Data augmentation acts as a kind of regularization by “fattening” the cloud of training data, meaning the model sees many variations of each example, making it more robust.
No Need to Store All Images: Instead of saving all the new, altered images, we can create them “on the fly” (in real time) during training, which saves computer memory.

Analogy

Imagine teaching someone to recognize apples. If you only show them one photo of an apple, they might not recognize an apple from a different angle or with a bite taken out. But if you show them apples of all shapes, sizes, and colors, they’ll be able to recognize any apple in real life.



## Results Using a Pretrained Classifier

What is a Pretrained Classifier?

Instead of training a model from scratch (which takes a lot of time and data), we can use a model that has already been trained on a huge collection of images, such as the “ImageNet” dataset.
This model (like “resnet50”) has learned to recognize thousands of different objects.
We can use this model to classify new images, even ones it’s never seen before.

How Does Classification Work?

When you give the model a new image, it tries to guess what’s in the image by assigning probabilities to different possible categories.
For example, for an image of a flamingo, the model might say:

Flamingo: 83%
Spoonbill: 17%
White stork: 0%


These numbers mean the model is most confident the image is a flamingo, but there’s a chance it could be a spoonbill.

Example Table Explanation
The following table is an example of how a classifier might output its guesses:

TSV_TABLE{"value":"Image Label"}	{"value":"Model’s Top Guess (probability)"}	{"value":"Second Guess (probability)"}	{"value":"Third Guess (probability)"}
{"value":"flamingo"}	{"value":"flamingo (0.83)"}	{"value":"spoonbill (0.17)"}	{"value":"white stork (0.00)"}
{"value":"hawk"}	{"value":"kite (0.60)"}	{"value":"great grey owl (0.09)"}	{"value":"robin (0.06)"}
{"value":"hawk (zoomed out)"}	{"value":"fountain (0.35)"}	{"value":"nail (0.12)"}	{"value":"hook (0.07)"}
{"value":"dog"}	{"value":"Tibetan terrier (0.56)"}	{"value":"Lhasa (0.32)"}	{"value":"cocker spaniel (0.03)"}
{"value":"cat"}	{"value":"Old English sheepdog (0.82)"}	{"value":"Shih-Tzu (0.04)"}	{"value":"Persian cat (0.04)"}
{"value":"Cape weaver"}	{"value":"jacamar (0.28)"}	{"value":"macaw (0.12)"}	{"value":"robin (0.12)"}
END_TSV_TABLE

The model gives its best guesses for each image. Sometimes it gets confused, especially if the image is unusual (like zoomed out or a rare viewpoint).

Why Use Pretrained Models?

Efficiency: They save a huge amount of time and resources, since training from scratch on millions of images is expensive.
[[Data Science/Deep Learning/Transfer Learning, Fine Tuning, Augmentation|Transfer Learning]]: You can use the knowledge from a pretrained model for new tasks. For example, you can use the early layers (which have learned basic shapes and textures) and only retrain the final layers for your specific problem. This process is called weight freezing: you “freeze” (don’t change) the early layer weights, and only update the last layers during training on your smaller dataset.

Analogy

Think of a pretrained model like a student who has already studied a lot of subjects. If you want them to specialize in one new subject, you don’t need to teach them everything from the beginning—just the extra details for that subject.


Step-by-Step General Scenario (No Specific Values Needed)

Start with a set of labeled images (cats, dogs, birds, etc.).
Apply data augmentation to multiply your training images by creating altered versions (rotations, flips, zooms, shifts).
Train a CNN (or use a pretrained one) to learn to recognize patterns in these images.
For new images, the model predicts the probability for each possible label (for example, “dog: 70%, cat: 25%, rabbit: 5%”).
If using a pretrained model, you can “freeze” most of the layers (don’t update them) and only train the last few layers on your own data.
The output can be used for many purposes (classifying photos, detecting objects, etc.).


Key Terms and Concepts Explained

Data Augmentation: Creating new training examples by altering existing ones.
Overfitting: When a model memorizes the training data instead of learning to generalize.
Regularization: Techniques to prevent overfitting. Data augmentation is one type.
Pretrained Classifier: A model trained on a huge, diverse dataset, ready to be reused for new tasks.
Weight Freezing: Keeping the early layers of a model unchanged and only training the last layers on new data.
Probability Output: The model's confidence in each possible label for a given image.
