# Inheritance in Python

# When a class derives from another class the child class will inherit all the public and protected properties and methods from the parent class.
# In addition it can have its own properties and methods this is called as inheritance.


class Employee:
    def __init__(self, name, id):
        self.name = name
        self.id = id
        
    def showDetails(self):
        print(f"the name of employee: {self.id} is {self.name} ")

class Programmer(Employee):
    def showLanguage(self):
        print("The default language is python")   
    
    
e1 = Employee("Rohan Das", 400)
e1.showDetails()
e2 = Programmer("kannu", 2432)
e2.showLanguage()

# Types of Inheritence

# Single inheritance 
# Multiple inheritance 
# Multi level inheritance
# Hierarchical inheritance
# Hybrid inheritance

#Access Specifier and Modifier

# Excess specifier or excess modifier in python programming are used to limit the access of class variables and class methods outside of class while implementing the concepts of inheritance.

# Types 

# Public access modifier 
# Private access modifier 
# Protected access modifier.

# Public access modifier 

# All the variables and methods in python are by default public any instance variable in a class followed by the self keyword
# self.var_name are public accessed.


class Employee:
    def __init__(self):
        self.name = "Kanishak"

a = Employee()
print(a.name)

# Private access Modfier

# By definition private members of class Variables or methods are those members which are only accessible inside the class we cannot use private member outside a class.

# In Python there is no strict concept of private access modifier like in some other programming language however a convention has been established to indicate that a variable methods should be considered Private by prefixing its name with a double under score(__).
# This is known as a weak internal use indicator and it is convention only not a strict rule.
# Code outside the class can still access these private variables and methods but it is generally understood that there should not be accessed or modified

class BankAccount:
    def __init__(self, balance):
        self.__balance = balance  # private attribute

    def __secret_method(self):  # private method
        return "Class ke andar hi access hoga!"

    def show_balance(self):
        return self.__balance


acc = BankAccount(5000)

print(acc.show_balance())     # ✔ Works
# print(acc.__balance)          # ❌ Error: private variable
print(acc._BankAccount__balance) 

# Name mangling

# Name mangling in python is a technique used to protect class private and super class private attributes from being accidentally overwritten by subclasses. 
# Names of class private and super class private attributes are transformed by the addition of a single leading underscore and a double leading underscore respectively

# Protected Access Modifier

# In Oops The term protected is used to describe a member of a class that is intended to be exist only by the class itself and its subclasses.
# In python the convention for indicating that a member is protected is to prefix its name with a single underscore(_). For example if a class has a method called _my _method It is indicating that the method should only be accessed by the class itself and its subclasses.
# It's important to note that this single _is just a naming convention and does not actually provide any protection or restrict access to the member. 
# This index we followed to make a variable protected is to write variable naming followed by a single (_) i.e _varname
 
class Employee:
    def __init__(self, name, salary):
        self._salary = salary   # protected attribute
        self.name = name

    def show_salary(self):
        return self._salary


class Manager(Employee):
    def increase_salary(self, amount):
        self._salary += amount  # accessing protected member in subclass


emp = Employee("John", 40000)
mgr = Manager("Alice", 70000)

print(emp._salary)  # 😬 Allowed but NOT recommended
mgr.increase_salary(5000)
print(mgr.show_salary())  # Proper usage
