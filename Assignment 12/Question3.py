import Arithmatic

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    Ans = Arithmatic.Addition(No1,No2)
    print("Addition is : ",Ans)

    Ans = Arithmatic.Subtraction(No1,No2)
    print("Subtraction is : ",Ans)

    Ans = Arithmatic.Multiplication(No1,No2)
    print("Multiplication is : ",Ans)

    Ans = Arithmatic.Division(No1,No2)
    print("Division is : ",Ans)

if __name__ == "__main__":
    main()