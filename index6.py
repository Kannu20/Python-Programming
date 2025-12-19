# if else condition statements in python

# if-else Statements
# Sometimes the programmer needs to check the evaluation of certain expression(s), whether the expression(s) evaluate to True or False. If the expression evaluates to False, then the program execution follows a different path than it would have if the expression had evaluated to True.

# Based on this, the conditional statements are further classified into following types:

# if
# if-else
# if-else-elif
# nested if-else-elif.
# An if……else statement evaluates like this:
# if the expression evaluates True:
# Execute the block of code inside if statement. After execution return to the code out of the if……else block.\

# if the expression evaluates False:
# Execute the block of code inside else statement. After execution return to the code out of the if……else block.

# Example:
applePrice = 210
budget = 200
if (applePrice <= budget):
    print("Alexa, add 1 kg Apples to the cart.")
else:
    print("Alexa, do not add Apples to the cart.")

# Output:
# Alexa, do not add Apples to the cart.

# Assignment 2
import time
timestamp = time.strftime('%H:%M:%S')
hour = int(time.strftime('%H'))
print("Current Hour:", hour)

if(hour>=0 and hour<12):
    print("Good Morning Kannu!")
elif(hour>=12 and hour<16):
    print("Good Afternoon Kannu!")
elif(hour>=16 and hour<20):
    print("Good Evening Kannu!")
else:
    print("Good Night Kannu!")
    
# if else statment in one 

# There is also a shorthand syntax for the if-else statement that can be used when the condition being tested is simple and the code block to be executed are short.

a = 303
b = 303

print("A") if a > b else print("=") if a==b else print("B")