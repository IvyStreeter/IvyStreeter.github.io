---
title: "agree.c"
tags:
  - data-science
  - cs50
  - c
maturity: seedling
source: index.rmd L6967-7052
---


```
bool 
char 
double 
float 
int 
long 
string 
``` 

```c

#include <cs50.h>
}
#include <stdio.h> 

int main(void) 
{
    char c = get_char("Do you agree? (y/n) ");
    if (c == 'y')
    {
        printf("Agreed\n");
    }
    else if (c == 'n')
    {
        printf("Not agreed\n");
    }
}

```

- Use single quotes for single chars
- Use double quotes for strings
- get_char, prompts the user again and again until a single char is entered, and it ignores inputs that are too long, such as "YES" 

```c
#include <cs50.h>
#include <stdio.h> 

int main(void) 
{
    char c = get_char("Do you agree? (y/n) ");
    if (c == 'y')
    {
        printf("Agreed\n");
    }
    else if (c == 'Y')
    {
        printf("Agreed\n");
    }
    else if (c == 'n')
    {
        printf("Not agreed\n");
    }
        else if (c == 'N')
    {
        printf("Not agreed\n");
    }
}

```

- The improved program still has limitations, but redundent

```c
#include <cs50.h>
#include <stdio.h> 

int main(void) 
{
    char c = get_char("Do you agree? (y/n) ");
    if (c == 'y' || c == 'Y')
    {
        printf("Agreed\n");
    }
    else if (c == 'n' || c == 'N')
    {
        printf("Not agreed\n");
    }
}
```

- Use ||, meaning "or", to expand on conditionals without being redundant. && is to for "and".
