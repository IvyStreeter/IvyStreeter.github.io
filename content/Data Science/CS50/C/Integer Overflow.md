---
title: "Integer Overflow"
tags:
  - data-science
  - cs50
  - c
maturity: seedling
source: index.rmd L7510-7515
---


- Integer overflow is a fundamental problem with computers where if you count high enough, things will just start to break, especially when using languages like C or C++ that do not anticipate this issue, and it occurs because there is a finite amount of memory 
- When using a limited number of bits, such as 32 bits or even just three bits, you will eventually overflow, and this can be demonstrated with a simple example of counting in binary using three bits, where attempting to count to 8 results in an overflow and wrapping back to 0 
- One way to avoid integer overflow is to use a longer data type, such as a long, which is typically 64 bits and can count much higher than an int, but it is still finite and will eventually overflow if you need a 65th bit that the computer has not allocated.
