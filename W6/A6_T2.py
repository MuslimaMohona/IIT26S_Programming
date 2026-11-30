def writeFile(filename: str, content: str) -> None:
    filehandler = open(filename, "w", encoding="utf-8")
    filehandler.write(content)
    filehandler.close()
    return None
def main() -> None:
    print("Program starting.")
    
    FirstName = input("Insert first name: ")
    LastName = input("Insert last name: ")
    Content= "{}\n{}\n".format(FirstName, LastName)
    Filename = input("Insert filename: ")
    writeFile(Filename, Content)
    
    print("Program ending.")
    return None
main()
    