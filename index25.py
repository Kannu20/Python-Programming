# How Importing In Python Works

# Importing in pattern is the process of floating code from python module into the current script.
# This allows you to see the functions and variables defined in the module in your current scripts, As well as any additional module that the imported module may depend on.

# To import a module in python we use the import statement followed by the name of the module.
# For example to import the math module which contains a variety of mathematical functions we would use the following statement.

import math

# Once M module is imported we can use any of the functions and the variables defined in the module by using the notation.
# For example to use the SQRT function from the math module we would write.
result = math.sqrt(9)
print(result)

# From keyword

# We can also import specific functions or variables from M module using the from keyword.
# For example to import only the squatty function from the math module.

from math import sqrt, pi

result = math.sqrt(16) * pi
print(result)

# Importing Everything

# It is also possible to import all functions and variables from A module using * wildcard.
# However this is generally not recommended as it can lead to confusion and make it harder to understand where specific functions and variables are coming from.

from  math import *

result = sqrt(9)
print(result)

print(pi)

# Python also allows you to rename important module using The as keyword.
# This can be useful if you want to use a shorter or more descriptive name for a module, or if you want to avoid naming conflicts and other modules or variables in Your code.

import math as m

result = m.sqrt(9)
print(result)

print(m.pi)

# The dir function

# Finally Python has a building function called dir That you can use to view the names of all the functions and variables defined in a module.
# This can be helpful for Exploring and understanding the contents of new module.

import math

print(dir)

# if __name__ == "__main__" in Python 

# The if__name__ == "__main__" Idiom is a common pattern used in python scripts to determine whether the script is being run directly or being imported as a module into another script.
# In python the __name__ Variable is a built in variable that is automatically set to the name of the current module. When a python script is run directly, the __name__ Variable is set to the string __main__ When the script is imported as a module into another script , The __name__ variable is set to the name of the module.

def welcome():
    print("hey you are welcome")
    
print(__name__)
if __name__ == "__main__":
    welcome()
    
# In this example the main function contains the core that should be run when the script is run directly.
# The if statement at the bottom check whether the __name__ variable is equal to __main__ . If it is the main function is called.
