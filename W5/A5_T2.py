def frameWord(Pword):
    length = len(Pword)
    print("*" * (length + 4))
    print("* " + Pword + " *")
    print("*" * (length + 4))
    return None
def main():
    print("Program starting.")
    word = input("Insert word: ")
    print()
    frameWord(word)
    print("Program ending.")
    return None
main()