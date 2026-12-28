---
title: "Truncation"
tags:
  - data-science
  - cs50
  - c
maturity: seedling
source: index.rmd L7528-7546
---


```c
#include <cs50.h>
#include <stdio.h> 

int main(void)
{
    int x = get_int("x: ");
    int y = get_int("y: ");

    printf("%i\n", x / y);
}
```

- When working with integers in programming, using big integers with 64, 128, or 256 bits is possible, but it requires a language or library that can dynamically allocate memory, which many languages do not support by default 
- int returns int values only
- Potential solutions: format code with [[Data Science/CS50/C/Type Casting|type casting]] or modifying the program to handle decimal numbers
