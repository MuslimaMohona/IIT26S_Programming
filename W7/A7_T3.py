WEEKDAYS = (
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
)


def readFile(PFilename: str, PRows: list[str]) -> None:
    print(f'Reading file "{PFilename}".')

    PRows.clear()

    try:
        with open(PFilename, "r") as file:
            next(file, None)  # Skip header row

            for line in file:
                row = line.rstrip("\n")

                if row.strip() != "":
                    PRows.append(row)

    except FileNotFoundError:
        print("File not found.")


def analyseTimestamps(PRows: list[str],
                      PResults: list[str]) -> None:

    print("Analysing timestamps.")

    PResults.clear()

    weekdayTimestampAmount = [0, 0, 0, 0, 0, 0, 0]

    for row in PRows:
        for i in range(len(WEEKDAYS)):
            if row.startswith(WEEKDAYS[i]):
                weekdayTimestampAmount[i] += 1

    for i in range(len(WEEKDAYS)):
        PResults.append(
            f"- {WEEKDAYS[i]}: {weekdayTimestampAmount[i]} stamps"
        )


def displayResults(PResults: list[str]) -> None:
    print("Displaying results.")
    print("### Timestamp analysis ###")

    for result in PResults:
        print(result)


def main() -> None:
    print("Program starting.")

    rows = []
    results = []

    filename = input("Insert filename: ")

    readFile(filename, rows)

    if rows:
        analyseTimestamps(rows, results)
        displayResults(results)

    print("Program ending.")


main()
