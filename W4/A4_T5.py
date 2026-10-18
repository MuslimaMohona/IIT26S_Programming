print("Program starting.\n")
Starting_point=int(input("Insert starting point: "))
Stopping_point=int(input("Insert stopping point: "))
Inspection_point=int(input("Insert inspection point: "))
if Starting_point >= Stopping_point:
    print("\nStarting point value must be less than the stopping point value.")
if Inspection_point < Starting_point or Inspection_point > Stopping_point:
    print("\nInspection value must be within the range of the start and stop.")
if not (Starting_point >= Stopping_point) and not (Inspection_point < Starting_point or Inspection_point > Stopping_point):
    print("\nFirst loop - inspection with break:")
    for i in range(Starting_point, Stopping_point):
        if i == Inspection_point:
            break
        if not (i == Inspection_point):
             print(" ", end="")
        print(i, end=" ")
    print("\n\nSecond loop - inspection with continue:")
    for i in range(Starting_point, Stopping_point):
        if i == Inspection_point:
            continue
        print(i, end=" ")
print("\n\nProgram ending.")