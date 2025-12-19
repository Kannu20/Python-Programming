# Constructor In Python

# A constructor is a special method in a class used to create And initialise an object of a class.
# There are different types of constructor, constructor is invoked automatically when an object of a class is created.
# A constructor is a unique function that gets automatically when an object is created of a class.
# The main purpose of a constructor is to initialise or assign values to the data members of that class.
# It cannot return any value other than none

# Syntax of Python Constructor

# def __init__(self):
     #intializations
     
# Initiate one of the reserved functions in python in object oriented programming it is known as constructor.

# There are two types of constructor

# 1. Parameterized constructor
# 2. Default Constructor

# Parameterized Constructor in Python

# When the constructor accept Arguments With self it is known as parameterized constructor.
# These arguments can be used inside the class to assign the value to the data members.
     
class Person:
    
    def __init__(self, n, o):
        print("Hey i am a person")
        self.name = n
        self.occ = o
        
    def info(self):
        print(f"{self.name} is a {self.occ}")
        
a = Person("Harry", "Developer")
b = Person("Divya","HR")

a.info()
b.info()

# Default Parameterized

# When the constructor does not accept any arguments from the object and has only one argument self in the constructor it is known as default constructor.

class Details:
    def __init__(self):
        print("animal crab belong to the group")
obj1 = Details()
        
