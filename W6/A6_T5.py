SEP = ";"

def readValues(fn: str) -> str:
    vals = ""
    with open(fn) as f:
        next(f)                      # header skip (check dataset!)
        for line in f:
            if line.strip():
                vals += line.strip() + SEP
    return vals.rstrip(SEP)

def analyseNumbers(vals: str) -> str:
    nums = [int(v) for v in vals.split(SEP)]
    return "{};{};{};{:.2f}".format(len(nums), sum(nums), max(nums), sum(nums)/len(nums))

def main():
    print("Program starting.")
    fn = input("Insert filename: ")
    print("#### Number analysis -- START ####")
    print(f'File "{fn}" results:')
    print("Count;Sum;Greatest;Average")
    print(analyseNumbers(readValues(fn)))
    print("\n#### Number analysis -- END ####")
    print("Program ending.")

main()