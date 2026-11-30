LOWER_ALPHABETS = "abcdefghijklmnopqrstuvwxyz"
UPPER_ALPHABETS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def askRows() -> str:
    rows=[] #initialize empty list to store the rows
    while True:
        row=input("Insert row(empty stops):")
        if row=="":
            break
        rows.append(row)
    
    return '\n'.join(rows)


def shiftCharacters(Character: str, Alphabet: str, shift: int) -> str:
    if Character in Alphabet:
        Index = Alphabet.index(Character)
        shifted_index = (Index + shift) % len(Alphabet)
        return Alphabet[shifted_index]
    return Character


def rot13(Content: str)-> str:
    NewContent=""
    Shift=13
    for character in Content:
        if character in LOWER_ALPHABETS:
            NewContent+= shiftCharacters(character, LOWER_ALPHABETS, Shift)
        elif character in UPPER_ALPHABETS:
            NewContent+= shiftCharacters(character, UPPER_ALPHABETS, Shift)
        else:
            NewContent+=character
    return NewContent

def WriteFile(Filename,Content) -> None:
    with open(Filename, 'w', encoding='utf-8') as file:
        file.write(Content)
        file.close()

def main()-> None:
    print("Program starting.")
    print()
    print("Collecting plain text rows for ciphering.")
    Rows = askRows()
    CipheredText = rot13(Rows)
    print()
    print("#### Ciphered text ####")
    
    print(CipheredText)
    print()
    print("#### Ciphered text ####")
    Filename = input("Insert filename to save :")
    if Filename=="":
        print("File name not defined.")
        print("Aborting save operation.")
    else:
        WriteFile(Filename, CipheredText)
        print("Ciphered text saved!")

    
    print("Program ending.")
    
    return None
main()