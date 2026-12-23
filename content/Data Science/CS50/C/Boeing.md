---
title: "Boeing"
tags:
  - data-science
  - cs50
  - c
maturity: seedling
source: index.rmd L7516-7521
---


- A real world issue with [[Data Science/CS50/C/Integer Overflow|integer overflow]] occured with the Boeing 787 airplane. It could lose all electrical power after 248 days due to the generator control units going into failsafe mode, which was caused by a software counter overflow. 
- The software counter overflow occurred because Boeing used a 32-bit integer to count tenths of seconds, and after 248 days, the counter would overflow, causing the plane's systems to malfunction 
- The solution is to reboot the plane. This resets all variables back to their original values, giving the system more time before the counter would overflow again, and this solution was used until the actual software issue was fixed.
