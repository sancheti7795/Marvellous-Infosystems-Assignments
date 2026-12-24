def Square(No):
    Result = No * No
    return Result

def main():
    No = int(input("Enter number : "))

    Ans = Square(No)
    print("Square is : ",Ans)

if __name__ == "__main__":
    main()