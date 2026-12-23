---
title: "Type Casting"
tags:
  - data-science
  - cs50
  - c
maturity: seedling
source: index.rmd L7547-7595
---



```c
#include <cs50.h>
#include <stdio.h> 

int main(void)
{
    int x = get_int("x: ");
    int y = get_int("y: ");

    printf("%f\n", (float) x / y);
}
```

- To format a float to a specific number of significant digits, the printf function can be used with a syntax that includes numbers in between the percent sign and the letter, such as ".5" to format the number to five significant digits 

```c
#include <cs50.h>
#include <stdio.h> 

int main(void)
{
    int x = get_int("x: ");
    int y = get_int("y: ");

    printf("%.3f\n", (float) x / y);
}
```

- Formatting floats in printf %.#f

```c
#include <cs50.h>
#include <stdio.h> 

int main(void)
{
    int x = get_int("x: ");
    int y = get_int("y: ");

    printf("%.50f\n", (float) x / y);
}

```

- [[Data Science/CS50/C/Floating-Point Imprecision|Floating-point imprecision]] is due to the way computers represent numbers with binary. This leads to small errors in calculations, and this imprecision can be observed when calculating simple divisions, such as 1 divided by 3, which results in a long string of digits that may not be entirely accurate 
