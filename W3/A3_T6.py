print("Program starting.")
print("Welcome to the unit converter program!")
print("Follow the menu instruction below.\n")
print("Options:")
print("1 - Length")
print("2 - Weight")
print("0 - Exit")
Choice =input("Your choice: ")
# LENGTH
if Choice == "1":
    print()
    print("Length options:")
    print("1 - Meters to Kilometers")
    print("2 - Kilometers to Meters")
    print("0 - Exit")
    Length_choice = input("Your choice: ")
    if Length_choice == "1":

        Meters =float(input("Insert meters: "))
        Kilometers = Meters / 1000
        kilometers =round(Kilometers, 1)
        print(f"{Meters} m is {Kilometers} km")
    elif Length_choice =="2":
        Kilometers =float(input("Insert kilometers: "))
        Meters = Kilometers * 1000
        Meters =round(Meters, 1)
        print(f"{Kilometers} km is {Meters} m")
    elif Length_choice == "0":
        print("Exiting...")
    else:
        print("Unknown option")
# WEIGHT
elif  Choice == "2":
    print()
    print("Weight options:")
    print("1 - Grams to pounds:")
    print("2 - Pounds to grams")
    print("0 - Exit")
    Weight_choice =input("Your choice: ")
    if Weight_choice == "1":
        Grams =float(input("Insert grams:"))
        Pounds =Grams * 0.00220462
        Pounds =round(Pounds, 1)
        print(f"{Grams} g is {Pounds} lb")
    elif Weight_choice =="2":
        Pounds =float(input("Insert pounds:"))
        Grams =Pounds * 453.59237
        Grams =round(Pounds, 1)
        print(f"{Pounds} lb is {Grams} g")
    elif Weight_choice =="0":
        print("Exiting...")
    else:
        print("Unknown option.")
# EXIT
elif Choice == "0":
    print("Exiting...")
#UNKNOWN
else:
    print("Unknwon option")
print("\nProgram ending.")

    
