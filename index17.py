# Dictionary in Python
# Dictionaries are odered collection of data items, They stored multiple items in a single variable. Dictionary item are key-value pairs that are seperated by commas and enclosed with curly brackets
# examples of creating and manipulating dictionaries
person = {'name': 'Alice', 'age': 30, 'city': 'New York'}

print(person["name"])
print(person["city"])

# Accessing Dictionary items

info = {'name':'kannu', 'age':20, 'eligible': True}
print(info['name'])
print(info.get('eligible')) 

#Accessing multiple values
# By the help of this we can print all the values in the dictionary using values() method.
print(info.values())

# Accessing Key Values

print(info.items())
for key, value in info.items():
    print(f"the value corresponding to the key {key} is {value}")
    
    
#Dictionary Method

# Dictionary uses serveral built in methods for manipulation, They are listed below.

# Update()

# The update method updates the value of the key and provide to if the item already exists in the dictionary else it creates a new key value pair

print(info)
info.update({'age':22})
info.update({'DOB':2005})
print(info)

#Removing Items From Dictionary
# There are a few method that ca use to remove items from dictionary

# Clear()
# The clear method removes all the items from the list

info.clear()
print(info)

# pop()
# The pop method removes the key value pair whose key is passed as a parameter

info = {'name':'kannu', 'age':20, 'eligible': True}
info.pop('eligible')
print(info)

# popitem()

# The pop item method removes the last key value pair from the dictionary.

info.popitem()
print(info)

# del()
# We can also use the Dell keyword to remove a dictionary item
# If key is not provided then the delete keyword will delete the whole dictionary.
del info['name']
print(info)

info = {'name':'kannu', 'age':20, 'eligible': True}