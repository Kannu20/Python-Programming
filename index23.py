#Enumerate Function in Python

# The enumerate function is a built in function in python that allows you to loop over a sequence (such as a list double or a string) and get the index and value of each element in the sequence at the same time.
# The inner rate function returns at tuple containing the index and value of each element in the sequence.
# We can use the for loop to unpack these tables and assign them to variables.

marks = [100, 80, 98, 89, 86]

for index, mark in enumerate(marks):
    print(mark)
    if(index == 3):
        print("kannu, awesome")
        
print("end\n")
# Changing the start index
# By default the enumerate function Starts the index at zero but we can specify a different starting index by passing it as an argument to enumerate function;
# The enumerate function is often used when you need to look over a sequence and perform some action with Both the index and value of each element. For example We might use it to loop over a list of strings and print the index and value of each string in a formmatted way

for index, mark in enumerate(marks, start=89):
    print(mark)
    if(index == 3):
        print("kannu, awesome")