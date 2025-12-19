# Tuples in Python
# A tuple is a collection which is ordered and unchangeable. 
# In Python, tuples are written with round brackets.
# Irrelevant to lists, tuples use parentheses instead of square brackets. 
# It stores multiple items in a single variable.

tup = (1, 2, 3, 4, 5)
print("Tuple:", tup)
print(type(tup))

if 2 in tup:
    print("2 is present in the tuple")
tup2 = tup[1:4]
print("Sliced Tuple:", tup2)

# Operations on tuples in Python
# A tuple supports various operations like concatenation, repetition, and membership testing.

# count method
# This method returns the number of times a specified value appears in the tuple.

tuple = (0, 1, 2, 3, 2, 4, 2)
res = tuple.count(2)

print("The count of 2 in the tuple is:", res)

# index method
# This method searches the tuple for a specified value and returns the position of where it was found.

res1 = tuple.index(4, 0, 7)
print("The index of the tuple is:", res1)

res = tuple.index(2, 2, 6)
print("The index of the tuple is:", res)

res = len(tuple)
print("The length of the tuple is:", res)