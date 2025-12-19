# Single Inheritance in Python 

# Single inheritance is a type of inheritance where a class inherits properties and behaviour from a single parent class. 
# This is the simplest and the most common form of inheritance.

# Syntax

# The syntax for single inheritance in python is straightforward and easy to understand. 
# To create a new class that inherits from a parent class simply specify the parent class in the class definition Inside the parenthesis.

# class ChildClass(ParentClass):
    # class body
    
class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species
    
    def make_sound(self):
        print("Sound made by the animal")
        
class Dog(Animal):
    def __init__(self, name, breed):
        Animal.__init__(self, name, species="Dog")
        self.breed = breed
        
    def make_sound(self):
        print("Bark!")
        
d = Dog("Dog", "Doggerman")
d.make_sound()

a = Animal("Dog", "Dog")
a.make_sound()

# The Dog class Inherits all the attributes and the behaviour of the animal class, including the __init__ method and the make_sound method.
# additionally the dog class has its own __init__ method that adds a new attributes of for the breed of the dog and it also overrides the make sound method to specify the sound of Dog makes.

# Single inheritance is a powerful tool in python that allows you to create new classes based on existing classes.
# It allows you to use code extend it to fit your needs and make it easier to manage complex systems.
# Understanding single inheritance is an important step in becoming proficient in object oriented programming in python.


# Multiple Inheritance in python

# Multiple inheritance is a powerful feature Oops that allows a class to inherit attributes and methods from multiple parent classes. 
# This can be useful in situations where a class needs to inherit functionality from multiple sources.


# Syntax

# class ChildClass(ParentClass1, ParentClass2, ParentClass3):
    #class body
    
# In this example the childclass inherit attribute and method from all three parent class parentclass 1, parentclass 2, parentclass 3. 
# It's important to note that in case of multiple inheritance python Follows a method resolution order MRO to resolve conflict between methods or attributes from different parent classes the mrm determines the order in which parent classes are searched for attributes and methods

# without mro
class A:
    def show(self):
        print("Class A")

class B:
    def show(self):
        print("Class B")

class C(A, B):
    pass
class D(B, A):
    pass

obj = C()
obj.show()

obj = D()
obj.show()

# with mro.
class A:
    def show(self):
        print("A")

class B:
    def show(self):
        print("B")

class C(A, B):
    pass

print(C.mro())

obj = C()
obj.show()
