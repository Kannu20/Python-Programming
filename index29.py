# 'is' vs '==' in Python

# In Python, is and == Are both comparison operators that can be used to cheque if two values are equal.
# However there has some important differences between the two that we should be aware of.

# The is operator compares the identity of 2 objects while == Operator compares the values of the objects.
# This means that is will only return true if the object being compared are the exact same Object in memory, 
# while ==  Will return true if the objects have the same value.

a = [1, 2, 3]
b = [1, 2, 3]

print(a == b) # True

print(a is b) # False

# In this case A and B are two separate lists that have the same value so == return true however A and B are not the same object in the memory so its written false.

c = 4
d = 4
print(c is 4)