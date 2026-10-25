def askDimension(PPrompt:str)->int:
    Feed=float(input(f"Insert {PPrompt}: "))
    return Feed
def calcRectangleArea(Pwidth:float, Pheight:float)->float:
    Area= Pwidth * Pheight
    return Area
def main():
    print("Program starting.")
    Width=askDimension("width")
    Height=askDimension("height")
    Area=calcRectangleArea(Width, Height)
    print(f"Area of rectangle: {Area}²")
    print("Program ending.")
    return None
main()