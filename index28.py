# Lambda functions in python

# In Python a lambda function is a small anonymous function without a name.
# It is defined using the Lambda keyword and has the following syntax.

# lambda arguments : expression

# Lambda function are often used in situations where a small function is required for a short period of time.
# They are commonly used as arguments to higher-order function such as map, filter or reduce.


def double(x):
    return x * 2

double = lambda x: x * 2
cube = lambda x: x * x * x
avg = lambda x, y, z: (x + y + z) / 3  
print(double(2))
print(cube(5))
print(avg(3, 5, 10))


# Maps , filter and reduce in python

# In Python the map philtre and reduce functions are built in functions that allow you to apply a function to a sequence of element and return a new sequence.
# These functions are known as higher order functions as they take other functions as argument.

# map

# The map function applies a function to each element in a sequence and returns a new sequence containing the transformed elements.

 
# map(function, iterable)

def cube(x):
    return x * x * x

print(cube(2))

l = [1, 2, 4, 6, 5, 3]

newl = list(map(cube, l))
print(newl)

# Filter 
# The filter function filters a sequence of elements based on a given predicate (A function that returns a boolean value) and returns a new sequence containing only the element that made the Predicate.
# The filter function has no following syntax.

# filter(predicate, iterable)

def filter_function(a):
    return a>2

newnewl = list(filter(filter_function, l))
print(newnewl)

# reduce

# A reduced function is a higher order function that applies a function to a sequence and written a single value.
# It is a part of the functools Module in python and has the following syntax.

# The function argument is a function that takes In two arguments and returns a single value.
# The iterable argument is a sequence of elements such as a list or tuple.

# Their reduce function applies the function to the first two elements in the itraven and then applies the function to the result and the next element, and so on. 
# The reduced function returns the final result.

from functools import reduce

numbers = [1,2,3,4,5]

def mysum(x, y):
    return x + y

sum = reduce(mysum, numbers)

print(sum)