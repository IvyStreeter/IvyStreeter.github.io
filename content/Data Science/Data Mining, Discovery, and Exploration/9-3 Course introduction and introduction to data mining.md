---
title: "9/3 Course introduction and introduction to data mining"
tags:
  - data-science
  - data-mining-discovery-and-exploration
source: index.rmd L7713-7849
---



## What is data mining?
The concept of data mining is the science of actionable knowledge discovery from inferences on massive datasets by uses of powerful hardware, programming systems, and algorithms to solve problems in science, commerce, healthcare, government, humanities, etc.


## Goals of data mining
The process of generating a model and using an algorithm to make predictions. 

Ex. Detecting phishing attacksL Build a model of phishing emails by examining emails with keywords or phrases. Apply model to each email to determine weights to certain words and apply that algorithm to determine if the email is phishing.

Typically the modeal is a statistical model to visualize the underlying distribution of the data.

Ex. If our data is a set of numbers, the modoel might be a gaussian distribution with parameters mean and standard deviation.

Data mining can be done with algorithms from machine learning, such as Bayes nets, support-vector machines, decisions trees, hidden Markov models, etc. This is often done in situations when we know little about the problem that is being solved. Sometimes we do not know the explination for what the model is doing.

A model is the answer to a complex query about the data like calculating the standard deviation and mean. The general approach to modeling can be described as either 1) summarizing the sata succinctly and approximately (PageRank or clustering), or 2) finding the most prominen features of the data and ignoring the rest (feature extraction, i.e., frequent itemset or similar items).


## Limitations
Response suspicious events was called TIA - Total Information Awareness, which was a program focused on mining all the data that they could find to track suspicious activity. Now, there's also a focus on information ingegration, relating and combining different data source into one to obtain insights is a key to solve important problems. However, with large data sets, you often can find interesting things but may be artifacts with no significance. 


## Bonferroni's Principle
Data, especially large data, there's an expected inherent stochastic variability. What this means is that if we look hard enough at the data assuming an assumption with significant features, there's a posibiility that it may be bogus. Bonferroni correction gives a statistically sound way to avoid most false positives. Informally, calculate the expected number of expected events assuming iid (independent identically distributed), if the expected is significantly larger than number of real events you expect to find, then this implies artifact of randomness. A larger observered than expected implies statistically significant.

Exercise 1.2.1 Using the information from Section 1.2.3, what would be the
number of suspected pairs if the following changes were made to the data (and all other numbers remained as they were in that section)?

(a) The number of days of observation was raised to 2000.
(b) The number of people observed was raised to 2 billion (and there were therefore 200,000 hotels).
(c) We only reported a pair as suspect if they were at the same hotel at the same time on three diﬀerent days.

```r
# a The number of days of observation was raised to 2000.
P_2people_sameHotel_sameDay <- 0.01*0.01
hotels = 100000
P_sameHotel_sameDay <- P_2people_sameHotel_sameDay/hotels
print(P_sameHotel_sameDay)

P_2people_sameHotel_twoDays <- P_sameHotel_sameDay^2
print(P_2people_sameHotel_twoDays)

# 1 billion people might be evil-doers
n = 1e9

Pairs_people  <-  (n^2)/2
print(Pairs_people)

# pairs of days
days  <- 1000
Pairs_days <- (days^2) / 2 
print(Pairs_days)

Expected_events <- Pairs_people * Pairs_days * P_2people_sameHotel_twoDays
print(Expected_events)

# pairs of days, raise to 2000
days  <- 2000
Pairs_days <- (days^2) / 2 
print(Pairs_days)

Expected_events <- Pairs_people * Pairs_days * P_2people_sameHotel_twoDays
print(Expected_events)

# The days increase observations from 5e5 to 1e6.

# b The number of people observed was raised to 2 billion (and there were therefore 200,000 hotels).

P_2people_sameHotel_sameDay <- 0.01*0.01
hotels = 200000
P_sameHotel_sameDay <- P_2people_sameHotel_sameDay/hotels
print(P_sameHotel_sameDay)

P_2people_sameHotel_twoDays <- P_sameHotel_sameDay^2
print(P_2people_sameHotel_twoDays)

# 1 billion people might be evil-doers
n = 2e9

Pairs_people  <-  (n^2)/2
print(Pairs_people)

# pairs of days
days  <- 1000
Pairs_days <- (days^2) / 2 
print(Pairs_days)

Expected_events <- Pairs_people * Pairs_days * P_2people_sameHotel_twoDays
print(Expected_events)

# There were 250,000 observations

# c We only reported a pair as suspect if they were at the same hotel at the same time on three diﬀerent days.


P_2people_sameHotel_sameDay <- 0.01*0.01
hotels = 100000
P_sameHotel_sameDay <- P_2people_sameHotel_sameDay/hotels
print(P_sameHotel_sameDay)

P_2people_sameHotel_twoDays <- P_sameHotel_sameDay^3
print(P_2people_sameHotel_twoDays)

# 1 billion people might be evil-doers
n = 1e9

Pairs_people  <-  (n^2)/2
print(Pairs_people)

# pairs of days
days  <- 1000
Pairs_days <- (days^3) / 6
print(Pairs_days)

Expected_events <- Pairs_people * Pairs_days * P_2people_sameHotel_twoDays
print(Expected_events)
```

Output:

```text
## [1] 1e-09
## [1] 1e-18
## [1] 5e+17
## [1] 5e+05
## [1] 250000
## [1] 2e+06
## [1] 1e+06
## [1] 5e-10
## [1] 2.5e-19
## [1] 2e+18
## [1] 5e+05
## [1] 250000
## [1] 1e-09
## [1] 1e-27
## [1] 5e+17
## [1] 166666667
## [1] 0.08333333
```

Exercise 1.2.2 Suppose we have information about the supermarket purchases of 100 million people. Each person goes to the supermarket 100 times in a year and buys 10 of the 1000 items that the supermarket sells. We believe that a pair of terrorists will buy exactly the same set of 10 items (perhaps the ingredients for a bomb?) at some time during the year. If we search for pairs of people who have bought the same set of items, would we expect that any such people found were truly terrorists?
```r
n <- 100000000
VisitsPerPerson <- 100
ItemsPerVisit <- 10
TotalItems <- 1000

P_TwoSameSet <- 1/ choose(1000, 10)
print(P_TwoSameSet)

Pairs_People  <- choose(100000000, 2)

Pairs_Visits  <- choose(100, 2)

Expected_Events <- Pairs_People * P_TwoSameSet * Pairs_Visits
Expected_Events
```

Output:

```text
## [1] 3.796369e-24
## [1] 9.396014e-05
```

The chances are pretty low.
