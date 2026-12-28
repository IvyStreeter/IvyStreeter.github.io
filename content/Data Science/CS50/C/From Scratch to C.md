---
title: "From Scratch to C"
tags:
  - data-science
  - cs50
  - c
maturity: budding
source: index.rmd L6812-6854
---


- The idea is to compare Scratch programs with their equivalent in C, using the example of a "Hello, world" program, and understanding that the syntax may seem overwhelming at first, but there is a rhyme and reason to how Scratch was designed 
- In Scratch, there is a function called "say" that takes an input or argument, which is provided in a white oval, and the equivalent in C is the word "print", or more specifically "printf", which allows for formatting text in various ways 
- The input or argument in C is surrounded by double quotes, and not single quotes, and it can include escape sequences such as "\n" to indicate a new line, which is essential for telling the computer exactly what to do 
- The backslash "n" in C is an escape sequence that indicates a new line, and it is necessary to include it at the end of a "printf" statement to move the prompt to the next line, which is considered good practice 

```c
#include <stdio.h>

int main(void) 
{
    printf("hello, world\n");
    return 0;
}
```

Output:

```text
## /opt/homebrew/opt/llvm/bin/clang -I"/Library/Frameworks/R.framework/Resources/include" -DNDEBUG   -I/opt/homebrew/opt/llvm/include    -fPIC  -falign-functions=64 -Wall -g -O2  -c cf6956931781.c -o cf6956931781.o
## /opt/homebrew/opt/llvm/bin/clang -dynamiclib -Wl,-headerpad_max_install_names -undefined dynamic_lookup -L/Library/Frameworks/R.framework/Resources/lib -L/opt/homebrew/opt/llvm/lib -Wl,-rpath,/opt/homebrew/opt/llvm/lib -o cf6956931781.so cf6956931781.o -F/Library/Frameworks/R.framework/.. -framework R
```

- If the backslash "n" is omitted, the prompt will appear on the same line as the output, which may look confusing and is not the intended behavior of the program 

output:
```
hello, world$
```

- In programming, it is essential to tell the computer exactly what to do, and using escape sequences like "\n" is a way to do that, rather than relying on physical line breaks in the code, which can be confusing for the computer 
- The use of functions like printf is similar to f of x notation in mathematics, where f is a function, x is an argument or input, and the output is a side effect, which is something that happens on the screen, visually 
- In C, there are several escape sequences, including backslash n for a new line and backslash r, which moves the cursor to the beginning of the line, and to print an actual double quote, it needs to be escaped to avoid confusion 

```
\n
\r
\"
\'
\\
```


- The computer reads code top to bottom, left to right, and needs precise instructions, so when printing a quotation mark, it should be escaped to be displayed literally on the screen 
- To print a literal backslash, it is necessary to use backslash backslash, as the backslash is used as a special character to indicate escape sequences, and this convention was developed to solve problems that humans encountered in the past 
- The concept of side effects from functions will be contrasted with other types of outputs from functions, and the use of single quotes in other contexts will be discussed later 
