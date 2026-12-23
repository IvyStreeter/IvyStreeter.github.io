---
title: "Header Files"
tags:
  - data-science
  - cs50
  - c
maturity: budding
source: index.rmd L6855-6862
---


- At the top of a C program file, there is typically a line that includes a header file, which is a file that ends in .h and contains functionality that comes with the system or programming language, such as standard io.h, which is included using the line #include <stdio.h> 
- If a header file is not included at the top of the code, the program will not have access to the library, which is a collection of code written by someone else, and will result in an error, such as a call to an undeclared library function, when trying to compile the program 
- Contains the code for functions like printf, and including this file in a program allows the programmer to use these functions
- Correct filename is stdio.h, not studio.h, which is a common mistake 
- Manual pages were documented long ago for those more comfortable with programming. A user friendly version is available at manual.cs50.io as well as the original documentation
