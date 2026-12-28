---
title: "Loops cat.c"
tags:
  - data-science
  - cs50
  - c
maturity: seedling
source: index.rmd L7053-7133
---


```c
#include <cs50.h>
#include <stdio.h> 

int main(void) 
{
    printf("meow\n");
    printf("meow\n");
    printf("meow\n");
}
```

- Use loops to reduce redundancy

```c
#include <cs50.h>
#include <stdio.h> 

int main(void) 
{
    print i = 3;
    while (i > 0)
    {
        printf("meow\n");
        i --;
    }
}


```

- Alternatively, count up, which is more conventional.

```c
#include <cs50.h>
#include <stdio.h> 

int main(void) 
{
    int i = 0;
    while (i < 3)
    {
        printf("meow\n");
        i++;
    }
}

```

- So commonly used there's another way to express this with "for"

```c
#include <cs50.h>
#include <stdio.h> 

int main(void) 
{
    for (int i = 0; i < 3; i++)
    {
        printf("meow\n");
    }
}

```

Bad code, meow forever
```c
#include <cs50.h>
#include <stdio.h> 

int main(void) 
{
    while (true)
    {
        printf("meow\n");
    }
}
```
