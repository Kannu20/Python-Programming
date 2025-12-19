# Library Management System

class Library:
    def __init__(self):
        self.noBooks = 0
        self.books = []
        
    def addBook(self, book):
        self.books.append(book)
        self.noBooks = len(self.books)
        
    def showInfo(self):
        print(f"The library has {self.noBooks} books")
        for book in self.books:
            print(book)
        
l1 = Library()
l1.addBook("Harry Potter")
l1.addBook("Harry Potter")
l1.addBook("Harry Potter")
l1.showInfo()

# Class Method

# In python classes are way to define custom data types that can store data and define functions that can manipulate that data.
# One type of function that can be defined within a class is called a method In this blog post we will explore what python class method are why they are useful and how to use them.


# A class method is a type of method that is bound to the class and not the instance of the class.
# In other word It operates on the class as a whole rather than on a specific instance of the class.
# @classmethod decorator Followed by a function definition the first argument of the function is always 'cls' which represent the class itself.

#  Why Python Use Class Methods

# Class methods allow you to work with the class itself, not an object.
# They are used when you want to change class-level data or create objects in a controlled way.
# They support alternative constructors (e.g., creating an object from different inputs).
# They help keep your code organized, reusable, and scalable.

class Employee:
    company = 'Apple'
    def show(self):
        print(f"The name is {self.name} and company is {self.company}")
    @classmethod
    def changeCompany(cls, newCompany):
        cls.company = newCompany
        
e1 = Employee()
e1.name = "kannu"
e1.show()
e1.changeCompany("Tesla")
e1.show()
print(Employee.company)
    
        