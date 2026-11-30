import os

LOWER_ALPHABETS = "abcdefghijklmnopqrstuvwxyz"
UPPER_ALPHABETS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
PROGRESS_FILE = "player_progress.txt"
PLACE_NAMES = [
    "home",
    "Galba's palace",
    "Otho's palace",
    "Vitellius' palace",
    "Vespasian's palace",
]


def shiftCharacters(Character: str, Alphabet: str, Shift: int) -> str:
    if Character in Alphabet:
        Index = Alphabet.index(Character)
        ShiftedIndex = (Index + Shift) % len(Alphabet)
        return Alphabet[ShiftedIndex]
    return Character


def rot13(Content: str) -> str:
    NewContent = ""
    Shift = 13
    for Character in Content:
        if Character in LOWER_ALPHABETS:
            NewContent += shiftCharacters(Character, LOWER_ALPHABETS, Shift)
        elif Character in UPPER_ALPHABETS:
            NewContent += shiftCharacters(Character, UPPER_ALPHABETS, Shift)
        else:
            NewContent += Character
    return NewContent


def readFile(Filename: str) -> list:
    Lines = []
    with open(Filename, "r", encoding="utf-8") as Filehandler:
        Row = Filehandler.readline()
        while Row != "":
            Lines.append(Row.rstrip("\n"))
            Row = Filehandler.readline()
    return Lines


def writeFile(Filename: str, Content: str, Mode: str) -> None:
    with open(Filename, Mode, encoding="utf-8") as Filehandler:
        Filehandler.write(Content)
    return None


def initProgressFile() -> None:
    if not os.path.exists(PROGRESS_FILE):
        Content = "current_location;next_location;passphrase\n0;1;qvfpvcyvar\n"
        writeFile(PROGRESS_FILE, Content, "w")
    return None


def readLastProgress() -> list:
    Lines = readFile(PROGRESS_FILE)
    LastRow = ""
    for Line in Lines[1:]:
        if Line != "":
            LastRow = Line
    return LastRow.split(";")


def travel() -> None:
    Progress = readLastProgress()
    if len(Progress) < 3 or Progress[1] == "":
        print("The journey is complete. No more palaces to visit.")
        return None

    CurrentId = int(Progress[0])
    NextId = int(Progress[1])
    CipheredPass = Progress[2]
    PlainPass = rot13(CipheredPass)

    print("Travel starting.")
    print(f"Currently at {PLACE_NAMES[CurrentId]}.")
    print(f"Travelling to {PLACE_NAMES[NextId]}...")
    print(f"...Arriving to the {PLACE_NAMES[NextId]}.")
    print("Passing the guard at the entrance.")
    print(f'"{PlainPass.capitalize()}!"')
    print("Looking for the message in the palace...")

    try:
        Lines = readFile(f"{NextId}_{CipheredPass}.gkg")
    except FileNotFoundError:
        print("Message file not found. Travel aborted.")
        return None

    print("Ah, there it is! Seems cryptic.")
    writeFile(PROGRESS_FILE, Lines[0] + "\n", "a")
    print("[Game] Progress autosaved!")

    print("Deciphering Emperor's message...")
    PlainMessage = rot13("\n".join(Lines[1:]))
    writeFile(f"{NextId}-{PlainPass}.txt", PlainMessage, "w")
    print("Looks like I've got now the plain version copy of the Emperor's message.")
    print("Time to leave...")
    print("Travel ending.")
    return None


def main() -> None:
    initProgressFile()
    travel()
    return None


main()