---
title: "Functions"
tags:
  - data-science
  - cs50
  - c
maturity: budding
source: index.rmd L7134-7336
---


```c
#include <cs50.h>
#include <stdio.h> 

void meow(void) 
{
    {
        printf("meow\n");
    }

int main(void)
{
    for (int i = 0; i < 3; i++)
    {
        meow();
    }
}
```

void meow(void) means no input no output

- When creating and using a custom function, it should be placed before its usage in the code, or declared at the top of the file with a prototype to inform the compiler about the function's existence and usage. Improves readibility and compilers read top to bottom.

```c
#include <cs50.h>
#include <stdio.h> 

void meow(void);

int main(void)
{
    for (int i = 0; i < 3; i++)
    {
        meow();
    }
}

void meow(void) 

{
    printf("meow\n");
}
```

- Final version

```c
#include <cs50.h>
#include <stdio.h> 

void meow(int n);

int main(void)
{
    meow(3);
}

void meow(int n) 
{
    for (int i = 0; i < 3; i++)

    {
        printf("meow\n");
    }
}

```


- prompt the user for number of meows


```c
#include <cs50.h>
#include <stdio.h> 

void meow(int n);

int main(void)
{
    int n = get_int("Number: ");
    meow(n);
}

void meow(int n) 
{
    for (int i = 0; i < n; i++)

    {
        printf("meow\n");
    }
}

```

- Scope means that variables only exist within the scope in which they are created, typically inside the curly braces where they are defined, and using the same variable name in different scopes does not refer to the same variable (i.e., only in the curly braces where it was defined)
- You can declare the variable outside the scope and define it within a scope/ give it a Value
- do while, will loop while a question is true

```c
#include <cs50.h>
#include <stdio.h> 

void meow(int n);

int main(void)
{   
    int n;
    do
    {
      n = get_int("Number: ");
    } 
    while (n < 1);
    meow(n);
}

void meow(int n) 
{
    for (int i = 0; i < n; i++)

    {
        printf("meow\n");
    }
```


- What about a positive number.get_positive_int that solves the common problem of prompting the user for a positive number, which can be reused in other programs. This method cleans the code for legibility.

```c
#include <cs50.h>
#include <stdio.h> 

int get_positive_int(void);
void meow(int n);

int main(void)
{   
    int times = get_positive_int();
    meow(n);
}

int get_positive_int(void) 
{
    int n;
    do
    {
        n = get_int("Number: ");
    } 
    while (n < 1);
}

void meow(int n) 
{
    for (int i = 0; i < n; i++)

    {
        printf("meow\n");
    }
}

```


- The function get_positive_int is supposed to return an integer value, (as declared in the prototype denoted by int), and has no input, whereas the meow function has input but no output, instead producing a visual side effect by printing to the screen. This is sort of opposite of what we want, so we need to correct the code for this,

```c
#include <cs50.h>
#include <stdio.h> 

int get_positive_int(void);
void meow(int n);

int main(void)
{   
    int times = get_positive_int();
    meow(times); //fix this 
}

int get_positive_int(void) 
{
    int n;
    do
    {
        n = get_int("Number: ");
    } 
    while (n < 1);
    return n; //Here is the keyword
}

void meow(int n) 
{
    for (int i = 0; i < n; i++)

    {
        printf("meow\n");
    }
}


```
