print("Program starting.\n")
print("Options:")
print("1 - Celsius to Fahrenheit")
print("2 - Fahrenheit to Celsius")
print("0 - Exit")
Choice=input("Your choice: ")
if Choice == "1":
    Celsius = float(input("Insert the amount of Celsius: "))
    Fahrenheit = Celsius * 1.8 + 32
    Fahrenheit = round(Fahrenheit, 1)
    print(f"{Celsius} degree celcius equals to {Fahrenheit} degree fahrenheit")
elif Choice == "2":
    Fahrenheit = float(input("Insert the amount of Fahrenheit: "))
    Celsius = (Fahrenheit - 32) / 1.8
    Celsius = round(Celsius, 1)
    print(f"{Fahrenheit} degree fahrenheit equals to {Celsius} degree celsius")
elif Choice == "0":
    print("Exiting...")
else:
    print("Unknown option.")
print("\nProgram ending.")

