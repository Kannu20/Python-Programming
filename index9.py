# Break and continue statements in Python

#continue statement example
print("Using continue statement:")
for i in range(12):
    if(i == 10):
        print("Skip the iteration")
        continue
    print(" 5 x", i, "=", 5 * i)
   
#break statement example
print("\nUsing break statement:")
for i in range(12):
    if(i == 10):
        print("break the iteration")
        break
    print(" 5 x", i, "=", 5 * i)