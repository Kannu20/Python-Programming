# Walrus Operator in Python

# The voters operator is a new addition to python 3.8 and allows you to assign a value to a variable within an expression.
# This can be useful when we need to use a value multiple times in a loop but don't want to repeat the calculation.

# The whole dress operator is represented by the := Syntax and can be used in variety of contexts including while loop and if statements.

num = [1, 2, 3, 4, 5]

while(n := len(num)) > 0:
    print(num.pop())
    
# walrus operator
# Assigns values to variable as part of a large expression


happy = True
print(happy)

print(happy := True)

foods = []   # list

while (item := input("What food do you like?: ")) != "quit":
    foods.append(item)

print(foods)

# Shutil Module in Python

# Shutil Module in Python
# Shutil is a Python module that provides a higher level interface for working with file and directories.
# The name "shutil" is short for shell utility. 
# It provides a convenient and efficient way to automate tasks that are commonly performed on files and directories. 
# In this repl, we'll take a closer look at the shutil module and its various functions and how they can be used in Python.

# Importing shutil
# The syntax for importing the shutil module is as follows:

# import shutil

# Functions
# The following are some of the most commonly used functions in the shutil module:

# shutil.copy(src, dst): This function copies the file located at src to a new location specified by dst. If the destination location already exists, the original file will be overwritten.

# shutil.copy2(src, dst): This function is similar to shutil.copy, but it also preserves more metadata about the original file, such as the timestamp.

# shutil.copytree(src, dst): This function recursively copies the directory located at src to a new location specified by dst. If the destination location already exists, the original directory will be merged with it.

# shutil.move(src, dst): This function moves the file located at src to a new location specified by dst. This function is equivalent to renaming a file in most cases.

# shutil.rmtree(path): This function recursively deletes the directory located at path, along with all of its contents. This function is similar to using the rm -rf command in a shell.

# Examples
# Here are some examples of how you can use the shutil module in your Python code:

import shutil
# Copying a file
shutil.copy("src.txt", "dst.txt")
# Copying a directory
shutil.copytree("src_dir", "dst_dir")
# Moving a file
shutil.move("src.txt", "dst.txt")
# Deleting a directory
shutil.rmtree("dir")

# As you can see, the shutil module provides a simple and efficient way to perform common file and directory-related tasks in Python. 
# Whether you need to copy, move, delete, or preserve metadata about files and directories, the shutil module has you covered.

# In conclusion, the shutil module is a powerful tool for automating file and directory-related tasks in Python. Whether you are a beginner or an experienced Python developer, the shutil module is an essential tool to have in your toolbox.