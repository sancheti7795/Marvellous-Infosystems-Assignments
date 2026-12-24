def DisplayEven(No):
    Result = []

    for i in range(1,No+1,1):
        if(i % 2 == 0):
            Result.append(i)

    return Result

def main():
    No = int(input("Enter a number : "))

    Ans = DisplayEven(No)

    for i in Ans:
        print(i,end=" ")

if __name__ == "__main__":
    main()