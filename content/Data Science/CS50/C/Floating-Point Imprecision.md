---
title: "Floating-Point Imprecision"
tags:
  - data-science
  - cs50
  - c
maturity: budding
source: index.rmd L7596-7606
---


- The issue of floating-point imprecision is similar to the problem of overflow, where the limited number of bits used to represent numbers can lead to mistakes in code, and using a finite number of bits means that only a limited number of patterns and thus a limited number of floating point values can be represented 
- The use of a finite number of bits to represent numbers means that computers can only represent a limited number of real numbers, which is a challenge because there are infinitely many real numbers in the world, and this limitation can be mitigated by using more bits, such as switching from float to double 

- A historical example of a similar problem is the Y2K problem, where computers were using only two digits to represent years, which caused concerns about what would happen when the year 2000 arrived, but the world was able to update its systems in time to avoid major issues 
- A similar problem is looming on the horizon, where computers have been using 32-bit integers to keep track of time, which will eventually max out and cause clocks to overflow on January 19, 2038, potentially causing problems, but this can be solved by using more bits 
- The solution to these problems is to use more bits, which is now more feasible due to the increased availability of storage, and this can be achieved by throwing both hardware and software at the problem 
- The problem of floating-point imprecision and overflow is not limited to floating-point numbers, but also applies to other areas, such as keeping track of time, and it is essential to be aware of these limitations to avoid mistakes in code and to find solutions to these problems 
