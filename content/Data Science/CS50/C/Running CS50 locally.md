---
title: "Running CS50 locally"
tags:
  - data-science
  - cs50
  - c
maturity: budding
source: index.rmd L6751-6791
---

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
