print("Program starting.\n")
print("check multiplicative persistence.")
Number=int(input("Insert an integer: "))
steps=0
while Number >= 10:
    Digits=str(Number)
    Result=1
    for digit in Digits:
        Result *= int(digit)
    print("*".join(Digits), "=", Result)
    Number = Result
    steps += 1
print("No more steps.\n")
print("This program took", steps, "step(s)")
print("\nProgram ending.")    
    