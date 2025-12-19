import os

if(not os.path.exists("data")):
    os.mkdir("data")
    
for i in range(0, 20):
    os.mkdir(f"data/Day{i+1}")


# local and global variable

# Before we dive into the differences between their local and global variable let's first recall what a variable is in python.

# A variable is a named location in memory that stores a value.
# In Python we can assign values to variable using the assignment operator =.

# A local variable is a variable that is defined within a function and is only accessible within that function.
# It is created when the function is called and is destroyed when the function returns

# On the other hand, a global variable is a variable that is defined outside of a function and is accessible from within any function in our code.

x = 10 #global variable

def my_function():
    y = 5 #local variable
    
    print(y)

my_function()
print(x)
#print(y) # This will cause an error because Y is a local variable and it's not accessible outside of the function.

# The Global Keyword
# A global keyword is used to declare that a variable is a global variable and should exist from the global scope.
x = 12 
def my_fun():
    global x 
    x = 4
    y = 5 #local variable
    
    print(y)

my_fun()
print(x) # If I will not use a global keyword then print X print the value of X is 12 because X is defined as a global variable and to change the value of the global variable we use global keyword.