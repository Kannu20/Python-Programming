# Finally clause in python

# The finally code block is also a part of exception handling when we handle exception using the try and except block we can include a finally block at the end.
# The finally block is always executed, so It is generally used for doing the concluding tasks like closing file resources or closing database connection or may be ending the programm execution with add delightful message.

# Syntax
# try:
    #statements which could generate
    #exception
# except:
    #solution of generated exception
# finally:
    #block of cod which is going to execute in any situation
    
def func1():
    try:
        l = [1, 5, 6, 7]
        i = int(input("Enter the index: "))
        print(l[i])
        return 1
    except:
        print("Some error occurred")
        return 0
    finally:
        print("I am always executed")
        
x = func1()
print(x)

#Raising Custom Error In Python

# In python, we can raise custom errors by using the raise keyword.

salary = int(input("Enter salary amount: "))
if not 2000 < salary < 5000:
    raise ValueError("Not a valid salary")

# Defining Custom Exceptions

# In Python, we can Define custom exception by creating a new class that is derived from the building exception class.


# class CustomError(Exception):
#     pass
# try:
    #code
    
# except CustomError:
    #code