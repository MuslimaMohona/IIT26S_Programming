SEP = ";"

def readNames(fn: str) -> str:
    names = ""
    with open(fn) as f:
        for line in f:
            line = line.strip()
            if line:                      # empty row skip
                names += line + SEP
    return names.rstrip(SEP)

def analyse(names: str) -> str:
    lst = names.split(SEP)
    lens = [len(n) for n in lst]
    return "{};{};{};{:.2f}".format(len(lst), min(lens), max(lens), sum(lens)/len(lens))

def main():
    print("Program starting.")
    print("This program analyses a list of names from a file.")
    fn = input("Insert filename to read: ")
    print(f'Reading names from "{fn}".')
    print("Analysing names...")
    c, s, l, a = analyse(readNames(fn)).split(SEP)
    print("Analysis complete!")
    print("#### REPORT BEGIN ####")
    print(f"Name count - {c}")
    print(f"Shortest name - {s} chars")
    print(f"Longest name - {l} chars")
    print(f"Average name - {a} chars")
    print("#### REPORT END ####")
    print("Program ending.")

main()