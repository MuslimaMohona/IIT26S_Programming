print("Program starting.")
print ("Insert two integers.")
First_integer=int(input("Insert first integer: "))
Second_integer=int(input("Insert second integer: "))
print("Comparing inserted integers.")
if First_integer == Second_integer: 
    print("Integers are the same")
elif First_integer > Second_integer:
    print("First integer is greater")
else:
    print("Second integer is greater")
print("\nAdding integers together")
Sum=First_integer + Second_integer
print(f"{First_integer} + {Second_integer} = {Sum}\n")
print("Checking the parity of the sum...")
if Sum % 2 == 0:
    print("The sum is even.")
else:
    print("The sum is odd.")
print("Program ending.")
