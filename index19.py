# Exception Handling in python

# Exceptional handling is a process Of responding to unwanted and unexpected Events when a computer programme runs.
# Exception handling deals with these events to award the programm or system crashing and without this process exception would disrupt the normal operation of programm.

# Python has many building exceptions that are raised when year programm encounter an error (something in the programme goes wrong).
# When these exceptions occur the python interpreter stops the current process and passes it to the calling process until it is handled.
# If not handled the programm will crash.

# try:
#     #Statment which could genrate
# except:
#     #solution of generated exception

a = input("enter a no.")
print(f"Multiplication table of {a} is: ")

try:
    for i in range(1, 11):
        print(f"{int(a)} X {i} = {int(a)*i}")
except:
    print("Invalid Input")

print("some line of code")