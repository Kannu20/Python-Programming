# Hybrid Inheritance in Python

# Hybrid inheritance is a combination of multiple inheritance and single inheritance in Oops .
# it is a type of inheritance in which multiple inheritance is used to inherit the properties of multiple base classes into a single derived class,
# and single inheritance is used to inherit the properties of the derived class into a sub derived class.

# In Python hybrid inheritance can be implemented by creating a class hierarchy,
# in which a base class is inherited by multiple derived classes and one of the derived classes is further inherited by a sub derived class.



# Base class
class Device:
    def info(self):
        print("This is a device")

# Multilevel inheritance
class Phone(Device):
    def call(self):
        print("Calling feature")

class Camera(Device):
    def click(self):
        print("Camera feature")

# Hybrid inheritance (Multiple + Multilevel)
class SmartPhone(Phone, Camera):
    def smart_features(self):
        print("Smart features enabled")

# Object creation
obj = SmartPhone()

obj.info()           # from Device
obj.call()           # from Phone
obj.click()          # from Camera
obj.smart_features() # from SmartPhone


# Hierarchical Inheritance in Python

# Hierarchical inheritance is a type of inheritance in Oops where multiple subclasses inherit from a single base class.
# In other words a single base class acts as a parent class for multiple subclasses this is a way of establishing relationships between classes in a hierarchical manner.

# Parent class
class Person:
    def show_info(self):
        print("This is a person")

# Child class 1
class Student(Person):
    def role(self):
        print("I am a student")

# Child class 2
class Teacher(Person):
    def role(self):
        print("I am a teacher")

# Child class 3
class Employee(Person):
    def role(self):
        print("I am an employee")

# Objects
s = Student()
t = Teacher()
e = Employee()

# Access parent + own methods
s.show_info()
s.role()

t.show_info()
t.role()

e.show_info()
e.role()
