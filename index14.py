# String Formatting in 
# String formatting in Python allows you to create dynamic strings by embedding variables and expressions within string literals. 
# There are several ways to format strings in Python, including the old-style `%` formatting, the `str.format()` method, and f-strings (formatted string literals) introduced in Python 3.6.


txt = "For only {price:.2f} dollars!"
print(txt.format(price = 49))

# f-string in Python
# f-string is a way to embed expressions inside string literals, using curly braces {}.
# And the string is prefixed with the letter 'f' or 'F'. 
# Then the expressions inside the curly braces are evaluated at runtime and formatted using the specified format.

name = "John"
age = 30
print(f"My name is {name} and I am {age} years old.")

# Docstring in Python
# A docstring is a special type of string that is used to document a module, class, method, or function in Python.

def square(num):
    """This function returns the square of a number."""
    print(num**2)
square(5)
print(square.__doc__)

# Python Comments Vs Docstrings
# Comments are used to explain code and are ignored by the interpreter, while docstrings are used to document code and can be accessed at runtime. Additionally, comments are created using the '#' symbol, while docstrings are created using triple quotes (""" or ''').
#example of comment
# This is a comment
def add(a, b):
    """This function returns the sum of two numbers."""
    print(a + b)
add(3, 5)
print(add.__doc__)
