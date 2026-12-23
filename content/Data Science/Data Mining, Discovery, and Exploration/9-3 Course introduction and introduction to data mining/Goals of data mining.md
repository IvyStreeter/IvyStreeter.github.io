---
title: "Goals of data mining"
tags:
  - data-science
  - data-mining-discovery-and-exploration
  - 9-3-course-introduction-and-introduction-to-data-mining
maturity: budding
source: index.rmd L7718-7730
---

The process of generating a model and using an algorithm to make predictions. 

Ex. Detecting phishing attacksL Build a model of phishing emails by examining emails with keywords or phrases. Apply model to each email to determine weights to certain words and apply that algorithm to determine if the email is phishing.

Typically the modeal is a statistical model to visualize the underlying distribution of the data.

Ex. If our data is a set of numbers, the modoel might be a gaussian distribution with parameters mean and standard deviation.

Data mining can be done with algorithms from machine learning, such as Bayes nets, support-vector machines, decisions trees, hidden Markov models, etc. This is often done in situations when we know little about the problem that is being solved. Sometimes we do not know the explination for what the model is doing.

A model is the answer to a complex query about the data like calculating the standard deviation and mean. The general approach to modeling can be described as either 1) summarizing the sata succinctly and approximately (PageRank or clustering), or 2) finding the most prominen features of the data and ignoring the rest (feature extraction, i.e., frequent itemset or similar items).
