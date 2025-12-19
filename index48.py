# Requests module in python

# The python requests module is an http library that enables developers to send sttp requests in python .
# This module enables you to send http requests using python code and makes it possible to interact with apis and web services.

# pip install requests

import requests

# response = requests.get("https://www.google.com")
# print(response.text)

from bs4 import BeautifulSoup

url = "https://www.google.com"

# data = {
#     "title": "kannu",
#     "body": "bhai",
#     "userId": 22,
# }

# headers = {
#     'Content-type' : 'application/json;charset=UTF-8',
# }

# response = requests.post(url, headers=headers, json=data)
# print(response.text)

#  bs4

# There is another module called beauti....h is used for web scrapping in python.
r = requests.get(url)
soup = BeautifulSoup(r.text, 'html.parser')
print(soup.prettify())

for heading in soup .find_all("h2"):
    print(heading.text)
    

# Generators in Python

# Generators in Python are a special type of function that allow you to create an iterable sequence of values.
# A generator function returns a generator object which can be used to generate the values one by one as we iterate over it generators are a powerful tool for working with Large or complex data sets as they allow you to generate the values on the family rather than having to create and store the entire sequence in memory.

# Creating a Generator

# In Python we can create a generator by using yield statement in the function.
# The yield statement returns a value from the generator and suspends the execution of the function until the next value is requested.

def my_generator():
    for i in range(5):
        yield i
        
gen = my_generator()
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))


# Benefits of generators

# Generators offer several benefits over other types of sequences such as list tuples and sets. 
# one of the main benefits of generators is that they allow you to generate the values on the fly rather than having to create and store the entire sequence in memory.
# This makes generators a powerful tool for working with large or complex data sets as we can generate the values as we need them rather than having to store the mall in memory at once.

# Another benefit of generator is that they are lazy which means that the values are generated only when they are requested. 
# This allows you to generate the values in a more efficient and more friendly manner as we don't have to generate all the values up front.

