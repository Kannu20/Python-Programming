# Multilevel Inheritance in Python 
# Multi level inheritance is a type of inheritance in oops where a derived class inherits from another derived class.
# This type of innitence allows you to build a Iraqi of classes where 1 class builds upon another leading to a more specialised classes.

# In python multi level inheritance is achieved by using the class hierarchy the syntax of multi level inheritance is quite simple.

class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species
        
    def show_details(self):
        print(f"Name: {self.name}")
        print(f"Species: {self.species}")
        
class Dog(Animal):
    def __init__(self, name, breed):
        Animal.__init__(self, name, species="Dog")
        self.breed = breed
        
    def show_details(self):
        Animal.show_details(self)
        print(f"Breed: {self.breed}")
        
class GoldenRetriver(Dog):
    def __init__(self, name, color):
        Dog.__init__(self, name, breed="Golden Retriever")
        self.color = color
    def show_details(self):
        Dog.show_details(self)
        print(f"Color: {self.color}")
        
o = GoldenRetriver("tommy","Black")
o.show_details()
print(GoldenRetriver.mro())
