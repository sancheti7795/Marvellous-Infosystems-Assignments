def ChkDivisible(No):
    return ((No % 3 == 0) and (No % 5 == 0))

def main():
    No = int(input("Enter number : "))

    Ans = ChkDivisible(No)

    if(Ans):
        print("Divisible by 3 & 5")
    else:
        print("Not Divisible by 3 & 5")

if __name__ == "__main__":
    main()