---
title: "C"
tags:
  - data-science
  - cs50
source: index.rmd L6748-7606
---




## Running CS50 locally
1. Download the CS50 Library from https://github.com/cs50/libcs50/releases
2. 1b. Extract/unzip the downloaded zipped folder
3. Open Terminal and change directory to the unzipped CS50 library folder. For example if folder is on desktop and the folder is named libcs50-10.1.0 , then terminal command should be: cd desktop/libcs50-10.1.0
4. Still in terminal after changing directory, then run the command: sudo make install
5. After installation, close terminal, go to visual studio and write your C program #include <cs50.h>

```
export DYLD_LIBRARY_PATH=/usr/local/lib
g++ cppTest/helloworld.cpp -o cppTest/helloworld -lcs50

\\ if in same directory
./FileName
```
link to set up.
https://stackoverflow.com/questions/76893704/how-can-i-include-the-cs50-h-file

Better yet, add this to your profile so you don't need to set it up every time you open a new terminal window. Add the following line to your ~/.bash_profile or ~/.zshrc file:

Configure the c_cpp_properties.json file to inclute the path to the CS50 library (header file).

```
            "includePath": [
                "${workspaceFolder}/**",
                "/usr/local/include/"
            ],
```

Not discussed in this lecture, but make default make settings do not work on my local computer. Create a Makefile in the directory with my C programs with the following content.

```
CC = gcc
CFLAGS = -lcs50

# Default target: compile the executable with the same name as the .c file (without extension)
%: %.c
	$(CC) $< -o $@ $(CFLAGS)
```

Then by make command, the executable will be created with the same name as the .c file, and it will link to the cs50 library.


## Source code

- Programmers in the real world write source code, which is a little English-like but has its own patterns and special syntax, and this is what software developers and engineers do, but computers only understand zeros and ones, also known as binary system 
- Computers use patterns of bits to represent not only numbers, letters, colors, images, and sounds but also fundamental functionality such as printing, playing, and loading, and these patterns are built into devices like Macs, PCs, and phones 
- The process of translating source code into machine code that computers understand is done using a compiler, a special program that takes source code as input and produces machine code as output, and the course will focus on a compiler that supports the C language 
- Visual Studio Code for CS50: The tool used for CS50 problem sets is Visual Studio Code, or VS Code for short, which is a popular industry standard tool that can be accessed through a cloud-based version at cs50.dev, requiring a free GitHub account to sign in 
- The cloud-based version of VS Code has CS50-specific features pre-installed, and users can download the software for free onto their Mac or PC later in the term to program offline, although it is suggested to wait until they are comfortable with the cloud-based environment 
- The VS Code interface includes tabs for code at the top right, a terminal window at the bottom for a command line interface, a File Explorer at the top left, and an activity bar with icons for various features, including a CS50-specific chat bot 
- VS Code automatically highlights and colorizes code to draw attention to different ideas in the program, and it allows users to use their keyboard more efficiently than their mouse or trackpad 
- The terminal window in VS Code is a command line interface, abbreviated as CLI, where users can type commands to run programs, which may feel like a step backwards initially but will provide more power and efficiency 
- The graphical user interface, abbreviated as GUI, in VS Code includes buttons, icons, and menus, and it is built into the software along with the command line interface 
- The activity bar in VS Code includes a duck icon, which is a CS50-specific chat bot that users can ask questions to throughout the process, and it can be accessed by logging in to the cloud-based version of VS Code 
- The command line interface in VS Code will be introduced and used, allowing users to type commands to run programs and providing more efficiency and power beyond the graphical user interface 
- The use of VS Code will involve a combination of graphical and command line interfaces, providing users with a comprehensive programming environment 
- Hello, World: The problem sets each week are where students will learn how to program, with the lectures introducing concepts, ideas, and primitives to get started, and it is through actually doing the problem sets that muscle memory and practice will come 
- To get started with programming, the code will be written in a terminal window, and the file will be named with a dot C extension by convention, such as hello.c, with attention to details like lowercase letters and no spaces 
- When writing code in C, it is important to be precise, as computers are not forgiving, and mistakes like miscapitalization, misspelling, or adding too many spaces can occur, but muscle memory will come with practice 
- The program will be typed out in VS Code, including lines like include stdio.h, int main void, and printf, with curly braces and proper punctuation, and this code will be automatically saved by VS Code or can be saved manually with control or Command S 
- The written code will be displayed in the Code tab, with color coding, and a visual icon will indicate that the file exists in the account, which is stored in a cloud container, similar to iCloud or Google Drive 


## From Scratch to C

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




## Header Files

- At the top of a C program file, there is typically a line that includes a header file, which is a file that ends in .h and contains functionality that comes with the system or programming language, such as standard io.h, which is included using the line #include <stdio.h> 
- If a header file is not included at the top of the code, the program will not have access to the library, which is a collection of code written by someone else, and will result in an error, such as a call to an undeclared library function, when trying to compile the program 
- Contains the code for functions like printf, and including this file in a program allows the programmer to use these functions
- Correct filename is stdio.h, not studio.h, which is a common mistake 
- Manual pages were documented long ago for those more comfortable with programming. A user friendly version is available at manual.cs50.io as well as the original documentation


## Hello, You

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


## Terminal Commands

```
cd
cp 
ls 
mkdir 
mv 
rm 
rmdir

mv hello.c old.c
mv old.c hello.c 

cp hello.c backup.c
rm backup.c

mv hello.c .. 
```

- cp for copy
- mkdir for make directory
- mv for move
- rm for remove
- rmdir for remove directory, which can be used to manage files and folders 


## Types

cd50 library
```
get_char // %c 
get_double // %d ?
get_float // %f
get_int // %i
get_long // %li
get_string // %s
```


## Conditionals

```
if (x < y)
{
    printf("x is less than y\n");
}
else
{
    printf("x is not less than y\n");
}
```

less code is more

```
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
```



## Variables and compare.c

```
int counter = 0;
counter = counter + 1;
counter += 1;
counter++; // only works for incrementing by 1
counter--; // only works for decrementing by 1
``` 

- Bad code wastes computing time. Make the code simple and it will be efficient.


## agree.c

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


## Loops cat.c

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


## Functions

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


## Correctness, Design, Style

- Correctness is the most important aspect of programming, as it refers to whether the code does what it is supposed to do, and without it, the code is pointless 
- Design is a qualitative aspect of programming that involves structuring the code in a way that makes it better, similar to getting feedback on an English essay, and it can be improved with tools like "design50" 
- Style is a purely aesthetic aspect of programming that refers to how the code looks, whether it is nicely printed, and whether other people can read and understand it, with tools like "style50" available to evaluate it 
- The CS50 programming environment provides tools to evaluate the quality of code in terms of correctness, design, and style, including a command line tool called "check50" that checks for correctness, and "style50" and "design50" tools that provide feedback on style and design 
- Testing code is an important aspect of programming, not just for grading, but also in the real world, where colleagues or oneself would write tests to ensure that systems are designed correctly, with tools like "check50" available to help find mistakes 
- The "design50" tool, available in VS Code, provides qualitative advice on how to improve code, and users can also ask humans for feedback on their code, making it easier to improve design and style 
- After ensuring correctness, design, and style, users can move on to solving real-world problems, starting with simple ones, and can use the tools and feedback provided to improve their coding skills 


## Mario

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



## calculator.c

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


## Integer Overflow

- Integer overflow is a fundamental problem with computers where if you count high enough, things will just start to break, especially when using languages like C or C++ that do not anticipate this issue, and it occurs because there is a finite amount of memory 
- When using a limited number of bits, such as 32 bits or even just three bits, you will eventually overflow, and this can be demonstrated with a simple example of counting in binary using three bits, where attempting to count to 8 results in an overflow and wrapping back to 0 
- One way to avoid integer overflow is to use a longer data type, such as a long, which is typically 64 bits and can count much higher than an int, but it is still finite and will eventually overflow if you need a 65th bit that the computer has not allocated.


## Boeing

- A real world issue with integer overflow occured with the Boeing 787 airplane. It could lose all electrical power after 248 days due to the generator control units going into failsafe mode, which was caused by a software counter overflow. 
- The software counter overflow occurred because Boeing used a 32-bit integer to count tenths of seconds, and after 248 days, the counter would overflow, causing the plane's systems to malfunction 
- The solution is to reboot the plane. This resets all variables back to their original values, giving the system more time before the counter would overflow again, and this solution was used until the actual software issue was fixed.


## Pacman

- The original Pac-Man game from the 1980s had a limitation of only 255 levels due to its use of 8 bits, which can represent 256 values, but since counting starts at 0, it can only go up to 255 
- When skilled players reached level 256, the game exhibited unusual behavior, such as fruit overwriting other elements on the screen, because the game's makers did not anticipate anyone reaching that level and did not allocate sufficient memory or implement a condition to handle this scenario 



## Truncation

```c
#include <cs50.h>
#include <stdio.h> 

int main(void)
{
    int x = get_int("x: ");
    int y = get_int("y: ");

    printf("%i\n", x / y);
}
```

- When working with integers in programming, using big integers with 64, 128, or 256 bits is possible, but it requires a language or library that can dynamically allocate memory, which many languages do not support by default 
- int returns int values only
- Potential solutions: format code with type casting or modifying the program to handle decimal numbers


## Type Casting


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

- Floating-point imprecision is due to the way computers represent numbers with binary. This leads to small errors in calculations, and this imprecision can be observed when calculating simple divisions, such as 1 divided by 3, which results in a long string of digits that may not be entirely accurate 


## Floating-Point Imprecision

- The issue of floating-point imprecision is similar to the problem of overflow, where the limited number of bits used to represent numbers can lead to mistakes in code, and using a finite number of bits means that only a limited number of patterns and thus a limited number of floating point values can be represented 
- The use of a finite number of bits to represent numbers means that computers can only represent a limited number of real numbers, which is a challenge because there are infinitely many real numbers in the world, and this limitation can be mitigated by using more bits, such as switching from float to double 

- A historical example of a similar problem is the Y2K problem, where computers were using only two digits to represent years, which caused concerns about what would happen when the year 2000 arrived, but the world was able to update its systems in time to avoid major issues 
- A similar problem is looming on the horizon, where computers have been using 32-bit integers to keep track of time, which will eventually max out and cause clocks to overflow on January 19, 2038, potentially causing problems, but this can be solved by using more bits 
- The solution to these problems is to use more bits, which is now more feasible due to the increased availability of storage, and this can be achieved by throwing both hardware and software at the problem 
- The problem of floating-point imprecision and overflow is not limited to floating-point numbers, but also applies to other areas, such as keeping track of time, and it is essential to be aware of these limitations to avoid mistakes in code and to find solutions to these problems 
