import Number

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))
    No3 = int(input("Enter third number : "))

    Ans = Number.Maximum(No1,No2,No3)
    print("Largest number is : ",Ans)

if __name__ == "__main__":
    main()