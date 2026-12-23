---
title: "calculator.c"
tags:
  - data-science
  - cs50
  - c
maturity: seedling
source: index.rmd L7423-7509
---


```c
#include <cs50.h>
#include <stdio.h> 

int main(void)
{
    int x = get_int("x: ");
    int y = get_int("y: ");

    int z = x + y;

    printf("%i\n", z);
}
```


- We can eliminate the variable "z" and directly print the result of the addition, which simplifies the code and reduces the chance of bugs


```c
#include <cs50.h>
#include <stdio.h> 

int main(void)
{
    int x = get_int("x: ");
    int y = get_int("y: ");

    printf("%i\n", x + y);
}
```

- You can simplify the code, however, it is important to consider the design and readability of the code, as well as the potential for future changes or additions to the program. This is an example of bad code design:

```c
#include <cs50.h>
#include <stdio.h> 

int main(void)
{
    printf("%i\n", get_int("x: ") + get_int("y: "));
}
```


Doubling calculation
```c
#include <cs50.h>
#include <stdio.h> 

int main(void)
{
    int x = get_int("x: ");

    printf("%i\n", x * 2);
}
```

But what if we want to write a proper program

```c
#include <cs50.h>
#include <stdio.h> 

int main(void)
{
    int dollars = 1;
    while (true)
    {
        char c = get_char("Here's $%i. Double it and give it to the next person?\n", dollars);
        if (c == 'y')
        {
            dollars *= 2;
        }
        else
        {
            break;
        }
    }
    printf("Here's $%i\n", dollars);
}
```

- However, the code eventually encounters a problem where the number becomes too large to be stored, due to the limited number of bits available to store integers, typically 32 bits, which can only count up to 4 billion, due to interger overflow
