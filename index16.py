# Sets in Python
# A set is an unordered collection of unique items. 
# Sets are mutable, meaning you can add or remove items after creation.
# In Python, sets are defined using curly braces {} or the set() function. Sets are unchangeable, meaning that the items themselves cannot be changed, but you can add or remove items from the set.

s = {1, 2, 3, 4, 5}
print("Initial set:", s)

X = {} # This creates an empty dictionary, not a set
X = set() # Correct way to create an empty set


info = {"apple", 19, 5.6, True}
for value in info:
    print(value)
    
# Sets Methods in Python

# Joining Sets
# Sets can be joined using the union() method or the update() method.
set1 = {"apple", "banana", "cherry"}
set2 = {"orange", "kiwi", "melon"}
set3 = set1.union(set2)
print("Union of set1 and set2:", set3)
set1.update(set2)
print("Set1 after update with set2:", set1)

# Intersection Update is a method that keeps only the items that are present in both sets.
setA = {"apple", "banana", "cherry"}
setB = {"google", "microsoft", "apple"}
setA.intersection_update(setB)
print("SetA after intersection update with SetB:", setA)

# Symmetric Difference and Symmetric Difference Update prints the items that are in either set, but not in both. 
# Symmetric Difference Update removes the items that are present in both sets. 
# And Symmetric Difference returns a new set with the symmetric difference of two sets.

setX = {"apple", "banana", "cherry"}
setY = {"google", "microsoft", "apple"}
setZ = setX.symmetric_difference(setY)
print("Symmetric difference between setX and setY:", setZ)
setX.symmetric_difference_update(setY)
print("SetX after symmetric difference update with setY:", setX)

# Difference and Difference Update is a method that returns the items that are only in the first set, and not in both sets. 
# and Difference Update removes the items that are present in both sets from the first set.
setM = {"apple", "banana", "cherry"}
setN = {"google", "microsoft", "apple"}
setO = setM.difference(setN)
print("Difference between setM and setN:", setO)
setM.difference_update(setN)
print("SetM after difference update with setN:", setM)

# Disjoint sets are sets that have no elements in common. These can be checked using the isdisjoint() method. if item is present in both sets, it will return False, otherwise it will return True.

setP = {"apple", "banana", "cherry"}
setQ = {"apple", "microsoft", "facebook"}
setT = {"google", "microsoft", "facebook"}
print("Are setP and setQ disjoint?", setP.isdisjoint(setQ))
print("Are setP and setT disjoint?", setP.isdisjoint(setT))

# isSuperset is a method that checks whether all items of the set exists in the specified set. it returns True if all items are present, otherwise it returns False.
setD = {"apple", "banana", "cherry", "orange"}
setE = {"banana", "cherry"}
print("Is setD a superset of setE?", setD.issuperset(setE))

# remove() method removes the specified item from the set.
# discard() method also removes the specified item from the set.
# The difference is that remove() will raise an error if the item to remove does not exist and discard() will not raise an error.

setD.remove("banana")
print("SetD after removing 'banana':", setD)
setD.discard("cherry")
print("SetD after discarding 'cherry':", setD)

# pop() method removes a random item from the set, and returns the removed item.
removed_item = setD.pop()
print("Removed item using pop():", removed_item)
print("SetD after pop():", setD)

# del() method can be used to delete the entire set.
del setP
# print(setP) # This will raise an error because setP has been deleted

# clear method is used to clear all items in the set and print empty set.
setE.clear()
print("Set E after clearing :", setE)

# add() method is used to add item in the existing set.
setE.add("banana")
print("SetE after adding: ", setE)