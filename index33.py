# Getters and Setters in python

# Getters in Python a method that I used to access the values of an object's properties.
# They are used to return the value of a specific property and are typically defined using the at the  @property Decorator

class MyClass:
    def __init__(self, value):
        self._value = value
        
    def show(self):
        print(f"Value is {self._value}")
        
    @property
    def value(self):
        return self._value
    
obj = MyClass(10)
obj.show()

# In this example, the MyClass class has a single property, _value which is initialised in the int method .
# the value method is Defined as gatter using the @property Decorator and is used to return the value of _value property.

# Setter Is important to note that the getter do not take any parameters and we cannot set the value through getter method. 
# For that we need Setter method which can be added by decorating method with @property_name.setter

class MyClass:
    def __init__(self, value):
        self._value = value
        
    @property
    def value(self):
        return self._value
    
    @value.setter
    def value(self, new_value):
        self._value = new_value
        
obj = MyClass(10)
obj.value = 20
print(obj.value)

# Python Decorater

# Python decorators are a powerful and versatile tool that allow you to modify the behaviour of functions and methods.
# They are a way to extend the functionality of a function or method without modifying the source code

# Add decorator is a function that takes another function as an argument and returns a new function that modifies the behaviour of original function.
# The new function is often referred to as a decorator function. 

# Syntax

# @decorator_function
# def my_function():
#     pass

# The @decorator_function notation is just shorthand for the following code.

def greet(fx):
    def mfx(*args, **kwargs):
        print("Good Morning")
        result = fx(*args, **kwargs)
        print("Thanks for using this function")
        return result
    return mfx 

@greet
def hello():
    print("hello world")

@greet
def add(a, b):
    print(a + b)

hello()
add(1, 2)

    

