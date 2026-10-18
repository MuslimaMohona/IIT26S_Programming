print("Program starting.\n")
Word_count=0
Character_count=0
while True:
    Word=input("Insert word (empty stops): ")
    if Word == "": 
       break
    Character_count += len(Word)
    Word_count += 1
print("\nYou inserted:")
print(f"- {Word_count} words")
print(f"- {Character_count} characters")
print("\n\nProgram ending.")
