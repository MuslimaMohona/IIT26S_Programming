def readFile(Filename: str) -> str:
    Filehandler = open(Filename, "r", encoding="UTF-8")
    content = ""
    Row = Filehandler.readline()
    while Row != "":
        content += Row
        Row = Filehandler.readline()
    Filehandler.close()
    return content

def writeFile(Filename: str, content: str) -> None:
    Filehandler = open(Filename, "w", encoding="UTF-8")
    Filehandler.write(content)
    Filehandler.close()
    return None

def main():
    print("Program starting.")
    print("This program can copy a file.")
    source_filename = input("Insert source filename: ")
    destination_filename = input("Insert destination filename: ")
    print(f"Reading file '{source_filename}' content.")
    fileContent = readFile(source_filename)
    print("File content ready in memory.")
    print(f"Writing content into file '{destination_filename}'.")
    writeFile(destination_filename, fileContent)
    print("Copying operation complete.")
    print("\nProgram ending.")
    return None
main()