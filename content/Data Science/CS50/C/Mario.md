---
title: "Mario"
tags:
  - data-science
  - cs50
  - c
maturity: seedling
source: index.rmd L7347-7422
---


```c
#include <cs50.h>
#include <stdio.h> 

int main(void)
{
    for (int row = 0; row < 3; row++)
    {
        for (int col = 0; col < 3; col++)
        {
          printf("#");
        }
      printf("\n");
    }
}
```

Here's the next version of the bricks with a constant n

```c
#include <cs50.h>
#include <stdio.h> 

void print_row(int n);

int main(void)
{
    // Constant n
    const int n = 3;
    for (int i = 0; i < 3; i++)
    {
        print_row(n);
    }
}

void print_row(int n)
{
    for (int i = 0; i < n; i++)
    {
        printf("#");
    }
    printf("\n");
}
```

Here's the final version modulized with input from user

```c
#include <cs50.h>
#include <stdio.h> 

void print_row(int bricks);

int main(void)
{
    // Constant n
    const int n = 3;
    for (int i = 0; i < 3; i++)
    {
        print_row(i + 1);
    }
}

void print_row(int bricks)
{
    for (int i = 0; i < bricks; i++)
    {
        printf("#");
    }
    printf("\n");
}
```
