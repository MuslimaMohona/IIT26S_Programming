def main():
    print("Program starting.")

    numbers = []

    print("Collect positive integers.")

    while True:
        number = int(input("Insert positive integer (negative stops): "))

        if number < 0:
            break

        if number > 0:
            numbers.append(number)

    if len(numbers) == 0:
        print("There are no integers to display.")
    else:
        print("Collected integers:")

        for index, number in enumerate(numbers):
            ordinal = index + 1
            print(f"Index {index}: Integer:{number}, Ordinal: {ordinal}")

    print("Program ending.")


main()