# Recursion in Python
# Recursion is a programming technique where a function calls itself in order to solve a problem.
# In Python, a recursive function is defined as a function that calls itself within its own definition.
def factorial(num):
    if (num == 1 or num == 0):
        return 1
    else:
        return (num * factorial(num - 1))
number = 5
print(f"The factorial of {number} is {factorial(number)}")
# Example of recursive function to calculate Fibonacci series
def fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)
terms = 10
print("Fibonacci series:")
for i in range(terms):
    print(fibonacci(i), end=" ")
    