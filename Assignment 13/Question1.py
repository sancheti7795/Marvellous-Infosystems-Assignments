import Area

def main():
    Length = float(input("Enter length : "))
    Width = float(input("Enter width : "))

    Ans = Area.CalculateRectangleArea(Length,Width)
    print("Area of Rectangle is : ",Ans)

if __name__ == "__main__":
    main()