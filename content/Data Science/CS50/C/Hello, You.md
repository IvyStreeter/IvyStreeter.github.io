---
title: "Hello, You"
tags:
  - data-science
  - cs50
  - c
maturity: seedling
source: index.rmd L6863-6885
---


- Use cs50.h to make our life easier to get user input until the training wheels are taken off

example get_string function: 
```c
#include <cs50.h>
#include <stdio.h>

int main(void) 
{
    string answer = get_string("What's your name? ");
    printf("Hello, %s\n", answer);
}
```


- A semicolon is required at the end of the line of code to complete the statement 

- Printf can take multiple inputs, inputs are separated by commas, with no need for multiple parentheses or ovals, and it is a good practice to separate arguments with single spaces 
- Functions in C, like in math class, follow a pattern of function name, parentheses, and inputs separated by commas, and each statement in C should end with a semicolon, as seen on lines 6 and 7 of the code 
- Besides running a program, there are other commands that can be run in the terminal window, such as "ls", and the user can interact with the program by entering input, like "What's your name?", and the program will respond accordingly 
