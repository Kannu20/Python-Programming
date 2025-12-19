# Introduction to list in Python

# A list is a collection which is ordered and changeable. In Python, lists are written with square brackets.

list1 = [10, 20, 30, 40, 50]
list2 = ["apple", "banana", "cherry"]
print("List1:", list1)
print("List2:", list2)

print(type(list1))

# list index
# list indexing starts from 0
print(list1[0])  # Accessing first element
print(list2[1])  # Accessing second element

# for negative number indexing is show by length of list - index
print(list1[-1]) # Accessing last element(Negative indexing)
print(list2[-3]) # Accessing second last element

# Accessing list items
# We can access list items by using its index with square brackets.

# Range of indexes
# range of indexes is done by specifying where to start and where to end the range.
print(list1[1:4])  # Accessing elements from index 1 to 3

# jumping index
# it is also possible to specify the step value (jumping index) while accessing the range of indexes.
# example:
print(list1[0:5:2])  # Accessing elements from index 0 to 4 with a step of 2

# list comprehension
# list comprehsension is a concise way to create lists. In which we can create a new list based on existing lists.
squares = [x**2 for x in range(6)]
print("Squares:", squares)

# list methods in Python

# list.sort()  # Sorts the list in ascending order

l = [5, 2, 9, 1, 5, 6]
l.sort()
print("Sorted list:", l)
l.reverse()  # Reverses the order of the list
print("Reversed list:", l)

l.append(10)  # Adds an element at the end of the list
print("Appended list:", l)

copied_list = l.copy()  # Creates a copy of the list
print("Copied list:", copied_list)

l.insert(2, 15)  # Inserts an element at a specified position
print("List after insertion:", l)

m = [12, 14, 16]
k = l + m  # Concatenates two lists
print("Concatenated list:", k)