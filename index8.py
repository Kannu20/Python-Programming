# Introduction to Loops
# Sometimes a programmer wants to execute a group of statements a certain number of times. This can be done using loops. Based on this loops are further classified into following main types;

# for loop
# while loop
# The for Loop
# for loops can iterate over a sequence of iterable objects in python. Iterating over a sequence is nothing but iterating over strings, lists, tuples, sets and dictionaries.

# Example: iterating over a string:
name = 'Kanishak'
for i in name:
    print(i, end=", ")

# Output:
# A, b, h, i, s, h, e, k,

# Example: iterating over a list:
colors = ["Red", "Green", "Blue", "Yellow"]
for x in colors:
    print(x)

# Output:
# Red
# Green
# Blue
# Yellow

# Similarly, we can use loops for lists, sets and dictionaries.

# range():
# What if we do not want to iterate over a sequence? What if we want to use for loop for a specific number of times?

# Here, we can use the range() function.

# Example:
for k in range(5):
    print(k)

# Output:
# 0
# 1
# 2
# 3
# 4
# Here, we can see that the loop starts from 0 by default and increments at each iteration.

# But we can also loop over a specific range.

# Example:
for k in range(4,9):
    print(k)

# Output:
# 4
# 5
# 6
# 7
# 8

for j in range(10, 500, 200):
    print(j)
    
# while loop in python

# The while loop in python is used to execute a block of code repeatedly as long as the given condition is true.

i = int(input("Enter a number:"))
print(i)
while(i<30):
    i = int(input("Enter a number :"))
    print(i)
print("Done with the loop!")

count = 5
while(count>0):
    print("Count is:", count)
    count -= 1
else:
    print("Counting completed!")

# Do while loop
# do {
#     loop body
# }while(condition);

# Do while loops are not natively supported in Python. However, we can simulate a do-while loop using a while loop with a break statement.

# example:
i = 0
while True:
  print(i)
  i = i + 1
  if(i%100 == 0):
    break