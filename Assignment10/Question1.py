def Multiplication(No):
    Result = []
    for i in range(1,11):
        Result.append(No * i)
    return Result

def main():
    No = int(input("Enter number : "))

    Ans = Multiplication(No)

    for i in Ans:
        print(i,end=" ")

if __name__ == "__main__":
    main()