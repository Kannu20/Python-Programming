# For and while loop with else in python

# As we learn before the else is used along with the if statement 
# python allows the else keyword to be used with the for and while loop too, the else block appear After the body of the loop. 
# The statement in the else Block will be executed after all iteration are completed ,
# The programme exists the loop only after the else broke is executed.

# for counter in sequence:
    #Stament inside for loop block
# else:
    #Stament inside else block
    
for i in range(6):
    print(i)
    
else:
    print("sorry no i")
    
for k in range(6):
    print(k)
    if k == 4:
        break    #Now else statement does not print
    
else:
    print("sorry no k")
    
print("While loop With else")

j = 0
while j<6:
    print(j)
    j = j+1
    
else:
    print("sorry no j")
    
j = 0
while j<6:
    print(j)
    j = j+1
    if j == 5: #Same Statement does not print
        break
else:
    print("sorry no j")
    
