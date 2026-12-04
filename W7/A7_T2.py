def main():
    print("Program starting.")

    user_input = input("Insert comma-separated integers: ")

    values = user_input.split(",")

    numbers = []

    for value in values:
        value = value.strip()

        try:
            number = int(value)
            numbers.append(number)

        except ValueError:
            print(f"Invalid value: {value}")

    if len(numbers) == 0:
        print("There are no values to analyze.")
    else:
        count = len(numbers)
        total = sum(numbers)

        if total % 2 == 0:
            result = "even"
        else:
            result = "odd"

        print(f"There are {count} integers in the list.")
        print(f"Sum of the integers is {total} and it's {result}.")

    print("Program ending.")


main()