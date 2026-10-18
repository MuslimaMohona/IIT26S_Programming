print("Program starting.\n")
Starting_Value=int(input("Insert starting value: "))
Stopping_Value=int(input("Insert stopping value: "))
print("\nStarting while-loop:")
while True:
    print(Starting_Value, end=" ")
    Starting_Value += 1
    if Starting_Value > Stopping_Value:
        break
print("\n\nProgram ending.")