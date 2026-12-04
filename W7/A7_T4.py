from dataclasses import dataclass


# Constants
DELIMITER = ";"


# Create timestamp data structure
@dataclass
class TIMESTAMP:
    weekday: str = ""
    hour: int = 0
    consumption: float = 0.0
    price: float = 0.0


def readFile(PFilename: str, PTimestamps: list[TIMESTAMP]) -> None:
    print(f'Reading file "{PFilename}".')

    PTimestamps.clear()

    try:
        with open(PFilename, "r") as file:

            # Skip header row
            next(file, None)

            # Read file line by line
            for line in file:

                # Remove newline
                Row = line.rstrip("\n")

                # Skip empty lines
                if Row.strip() == "":
                    continue

                # Split row into columns
                Columns = Row.split(DELIMITER)

                if len(Columns) != 4:
                    print("Invalid row:", Row)
                    continue

                try:
                    # Create timestamp object
                    Timestamp = TIMESTAMP()

                    # Collect data
                    Timestamp.weekday = Columns[0].strip()
                    Timestamp.hour = int(Columns[1].strip())
                    Timestamp.consumption = float(Columns[2].strip())
                    Timestamp.price = float(Columns[3].strip())

                    # Add timestamp to list
                    PTimestamps.append(Timestamp)

                except ValueError:
                    print("Invalid data:", Row)

    except FileNotFoundError:
        print("File not found.")


def analyseTimestamps(PTimestamps: list[TIMESTAMP]) -> None:
    print("Electricity usages:")

    for Timestamp in PTimestamps:

        # Calculate total price
        Total = Timestamp.consumption * Timestamp.price

        print(
            f"-- {Timestamp.weekday} "
            f"{Timestamp.hour:02d}:00, "
            f"price {Timestamp.price:.2f} €, "
            f"consumption {Timestamp.consumption:.2f} kWh, "
            f"total {Total:.2f} €"
        )


def main() -> None:
    print("Program starting.")

    # Initialise timestamp list
    Timestamps = []

    # Ask filename
    Filename = input("Insert filename: ")

    # Read file
    readFile(Filename, Timestamps)

    # Analyse and display
    if Timestamps:
        analyseTimestamps(Timestamps)
    else:
        print("No timestamps to display.")

    print("Program ending.")

main()