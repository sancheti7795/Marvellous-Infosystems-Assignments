def Cube(No):
    Result = No * No * No
    return Result

def main():
    No = int(input("Enter number : "))
    Ans =  Cube(No)
    print("Cube is : ",Ans)

if __name__ == "__main__":
    main()