def Summation(No):
    Sum = 0
    for i in range(1,No+1,1):
        Sum = Sum + i
    return Sum

def main():
    No = int(input("Enter a number : "))

    Ans = Summation(No)
    print("Summation is : ",Ans)

if __name__ == "__main__":
    main()