# function in python

def calculateGmean(a, b):
    gmean = (a*b)/(a+b)
    print(gmean)
    
def isGreater(a, b):
    if(a>b):
        print("first no. is greater")
    else:
        print("second no. is greater")
    
a = 9
b = 8

isGreater(a,b)
# gmean1 = (a*b)/(a+b)
# print(gmean1)
calculateGmean(a, b)

c = 9
d = 21  

isGreater(c,d)
# gmean1 = (c*d)/(c+d)
# print(gmean1)
calculateGmean(c, d)

# Function Arguments in Python
def average(a = 9, b = 1):
    avg = (a + b) / 2
    print("avg is",avg)
    
average(b = 2)

# Default Arguments
# Default arguments are the arguments which assume a default value if a value is not provided in the function call for that argument.
# example
def name(fname, mname = "Kumar", lname = "Sharma"):
    print("Full name is", fname, mname, lname)
    
name("Ramesh", "Arora", "Gupta")

#keyword Arguments
# Keyword Arguments are the arguments which are passed to the function with key = value syntax.
# example
def student_info(name, age, grade):
    print("Name:", name)
    print("Age:", age)
    print("Grade:", grade)
student_info(age=15, name="John", grade="10th")
# Here, the arguments are passed in a different order, but since they are keyword arguments, the function works correctly.

# Required Arguments
# Required arguments are the arguments that need to be passed to the function in the correct positional order.
def multiply(x, y):
    result = x * y
    print("Multiplication result is", result)
    multiply(5, 4)  
    
# Varible-length Arguments
# Variable-length arguments allow you to pass a variable number of arguments to a function.
def sum_all(*args):
    total = 0
    for num in args:
        total += num
    print("Sum is", total)
    
sum_all(1, 2, 3, 4, 5)

#return statement
# return statement is used to exit a function and return a value from that function to the caller.
def square(num):
    return num * num
    

square_of_4 = square(4)
print("Square of 4 is", square_of_4)
