---
title: "cTest practice programs"
tags:
  - data-science
  - cs50
  - code
draft: true
---

C practice programs from the `cTest/` folder of the old repo (sources only; compiled binaries not copied). These were not on the published site.

## Makefile

```makefile
CC = gcc
CFLAGS = -lcs50

# Default target: compile the executable with the same name as the .c file (without extension)
%: %.c
	$(CC) $< -o $@ $(CFLAGS)
```

## Mario.c

```c
#include <cs50.h>
#include <stdio.h> 

void print_row(int spaces, int bricks);

int main(void)
{
    // Prompt user for input
    int spaces;
    do
    {
        spaces = get_int("What is the spaces of the pyramid? ");
    } 
    while (spaces < 1 || spaces > 8);


    // Print a pyramid of that spaces
    for (int i = 0; i < spaces; i++)
    {
        print_row(spaces, i + 1);
    }
 
}


void print_row(int spaces, int bricks)
{
    for (int i = 0; i < (spaces - bricks); i++)
    {
        printf(".");
    }

    for (int j = 0; j < bricks; j++)
    {
        printf("#");
    }
    printf("..");
        for (int j = 0; j < bricks; j++)
    {
        printf("#");
    }
    printf("\n");
}
```

## agree.c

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

## calculator.c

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

## cash-less.c

```c
#include <cs50.h>
#include <stdio.h> 

int calculate_change(int cents);

int main(void)
{
    // Prompt user for change owed, in cents
    int cents;
    do
    {
        cents = get_int("Change owed: ");
    } 
    while (cents < 0);

    // Calculate quarters
    int coins = calculate_change(cents);

    // Subtract value from cents
    printf("This many coins: %i \n", coins);
}

// Calculate quarters 
int calculate_change(int cents)
{
    // subtract quarters 
    int coins = 0;

    // Calculate quarters
    coins += cents / 25;
    cents = cents % 25;

    // calculate dimes
    coins += cents / 10;
    cents = cents % 10;

    // calulate nickels
    coins += cents / 5;
    cents = cents % 5;

    // calculate pennies
    coins += cents;

    // Sum
    return coins;
}
```

## cat.c

```c
#include <cs50.h>
#include <stdio.h> 

int get_positive_int(void);
void meow(int n);

int main(void)
{   
    int times = get_positive_int();
    meow(times);
}

int get_positive_int(void) 
{
    int n;
    do
    {
        n = get_int("Number: ");
    } 
    while (n < 1);
    return n;
}

void meow(int n) 
{
    for (int i = 0; i < n; i++)

    {
        printf("meow\n");
    }
}
```

## compare.c

```c
#include <cs50.h>
#include <stdio.h> 

int main(void) 
{
    int x = get_int("What's x? ");
    int y = get_int("What's y? ");
    
    if (x < y)
    {
        printf("x is less than y\n");
    }
    else if (x > y)
    {
        printf("x is greater than y\n");
    }
    else
    {
        printf("x is equal to y\n");
    }
}
```

## credit.c

```c
#include <cs50.h>
#include <stdio.h> 

long step_function(long CreditNo);

int main(void)
{
    long CreditNo;
    do
    {
        CreditNo = get_long("Credit Card Number: ");
    }
    while (CreditNo < 0);

    // Hans Peter Luhn algorithm
    long test = step_function(CreditNo);

    printf("This many coins: %ld \n", test);

    return 0;
}

long step_function(long CreditNo) 
{
    // digit by 2, starting with the number’s second-to-last digit, and then add those products’ digits together.

    // Negative step function
    long result = 0;

    for (long n = CreditNo / 10; n> 0; n/=100) {
    int digit = n %10;
    result += digit;
    }

    return result;

    // Add the sum to the sum of the digits that weren’t multiplied by 2.
}



// If the total’s last digit is 0 (or, put more formally, if the total modulo 10 is congruent to 0), the number is valid!
```

## helloworld.c

```c
#include <cs50.h>
#include <stdio.h>

int main(void) 
{
    string answer = get_string("What's your name? ");
    printf("Hello, %s\n", answer);
}


```
